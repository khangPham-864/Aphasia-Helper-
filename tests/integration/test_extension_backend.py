"""Extension -> backend, over real HTTP.

The backend runs as a real server (see conftest.py). Requests are built
from what background.js actually sends, so if either side changes the
shape of the request or response, these tests fail.
"""

import re

import httpx
import pytest

from contracts.simplification import SimplifyRequest, SimplifyResponse


# ---------- the contract between the two sides ----------

def test_every_field_the_extension_sends_is_accepted_by_the_backend(extension_body_keys):
    # The backend uses extra="forbid", so one extra field breaks every request.
    backend_fields = set(SimplifyRequest.model_fields)
    assert set(extension_body_keys) <= backend_fields, (
        f"Extension sends {extension_body_keys}, backend accepts {sorted(backend_fields)}"
    )


def test_every_required_backend_field_is_sent_by_the_extension(extension_body_keys):
    required = {name for name, field in SimplifyRequest.model_fields.items() if field.is_required()}
    assert required <= set(extension_body_keys)


def test_the_field_the_extension_reads_is_in_the_backend_response(background_js):
    read_fields = set(re.findall(r"data\.(\w+)", background_js))
    assert read_fields, "Could not find which response fields background.js reads"
    assert read_fields <= set(SimplifyResponse.model_fields)


def test_extension_levels_match_backend_levels(background_js):
    # background.js clampLevel() accepts 1, 2 and 3; the backend must accept the same.
    assert "n === 1 || n === 2 || n === 3" in background_js
    for level in (1, 2, 3):
        SimplifyRequest(text="<p>x</p>", level=level)


# ---------- real requests ----------

def extension_request(text, level=2, provider="mock"):
    """Build the body the same way background.js does."""
    return {"text": text, "level": level, "provider": provider}


def test_server_is_healthy(backend_url):
    response = httpx.get(f"{backend_url}/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "mode": "stateless"}


@pytest.mark.parametrize("level", [1, 2, 3])
def test_extension_request_gets_a_page_back(backend_url, extension_body_keys, level):
    body = extension_request("<h1>Riverfire</h1><p>Saturday 5 September, 7pm.</p>", level)
    assert list(body) == extension_body_keys  # same fields as the real extension

    response = httpx.post(f"{backend_url}/simplify", json=body)
    assert response.status_code == 200
    assert response.headers["content-type"].startswith("application/json")
    # The mock provider returns the page unchanged.
    assert response.json() == {"simplified": body["text"]}


def test_largest_allowed_page_survives_the_round_trip(backend_url, max_page_chars):
    # A page just under the extension's size limit, with non-English text,
    # must arrive and come back without being cut or garbled.
    chunk = "<p>Grüße — 日本語 — café ✓</p>"
    page = (chunk * (max_page_chars // len(chunk)))[: max_page_chars - 1]
    response = httpx.post(f"{backend_url}/simplify", json=extension_request(page), timeout=30)
    assert response.status_code == 200
    assert response.json()["simplified"] == page.strip()


@pytest.mark.parametrize(
    "body",
    [
        {"text": "", "level": 2, "provider": "mock"},
        {"text": "<p>x</p>", "level": 4, "provider": "mock"},
        {"text": "<p>x</p>", "level": 2, "provider": "mock", "url": "https://example.com"},
    ],
)
def test_bad_requests_get_an_error_status_not_200(backend_url, body):
    # background.js treats any non-200 status as a failure and shows an error.
    response = httpx.post(f"{backend_url}/simplify", json=body)
    assert response.status_code == 422
    assert "detail" in response.json()


def test_unknown_provider_gets_400(backend_url):
    response = httpx.post(f"{backend_url}/simplify", json=extension_request("<p>x</p>", provider="nope"))
    assert response.status_code == 400


def test_cors_preflight_from_the_extension(backend_url):
    response = httpx.options(
        f"{backend_url}/simplify",
        headers={
            "Origin": "chrome-extension://abcdefghijklmnop",
            "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "Content-Type",
        },
    )
    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "*"
    assert "POST" in response.headers["access-control-allow-methods"]


def test_server_keeps_no_state_between_requests(backend_url):
    first = httpx.post(f"{backend_url}/simplify", json=extension_request("<p>first page</p>")).json()
    second = httpx.post(f"{backend_url}/simplify", json=extension_request("<p>second page</p>")).json()
    assert first["simplified"] == "<p>first page</p>"
    assert second["simplified"] == "<p>second page</p>"
