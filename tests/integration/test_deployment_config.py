"""Do the extension, gateway and backend settings point at each other?

Each setting lives in a different file. If one changes and the others do
not, the extension silently cannot reach the backend. These checks read
the real files, so they need no running server.

Path: extension -> nginx gateway (localhost:8080) -> backend container (port 8000)
"""

import json
import os
import re
from urllib.parse import urlparse

import httpx
import pytest

from conftest import BACKEND_DIR, EXTENSION_DIR, REPO, read

COMPOSE = read(REPO / "docker-compose.yaml")
NGINX = read(REPO / "deployment" / "nginx.conf")
DOCKERFILE = read(BACKEND_DIR / "Dockerfile")
MANIFEST = json.loads(read(EXTENSION_DIR / "manifest.json"))


def test_extension_is_allowed_to_call_the_backend_url(simplify_url):
    # Chrome blocks the request unless the URL matches host_permissions.
    origin = "{0.scheme}://{0.netloc}/".format(urlparse(simplify_url))
    allowed = [p.rstrip("*") for p in MANIFEST["host_permissions"]]
    assert origin in allowed, f"{simplify_url} is not covered by {MANIFEST['host_permissions']}"


def test_extension_port_is_the_gateway_port(simplify_url):
    port = urlparse(simplify_url).port
    assert re.search(rf'"{port}:80"', COMPOSE), f"docker-compose does not publish port {port}"


def test_gateway_forwards_to_the_backend_port():
    match = re.search(r"proxy_pass\s+http://backend:(\d+);", NGINX)
    assert match, "nginx.conf does not proxy to the backend service"
    backend_port = match.group(1)
    assert f"--port\", \"{backend_port}\"" in DOCKERFILE
    assert f"EXPOSE {backend_port}" in DOCKERFILE
    assert f'"{backend_port}"' in COMPOSE


def test_health_check_uses_the_backend_health_endpoint():
    assert "/health" in COMPOSE


def test_gateway_accepts_the_largest_page_the_extension_sends(max_page_chars):
    match = re.search(r"client_max_body_size\s+(\d+)m;", NGINX)
    assert match, "nginx.conf has no client_max_body_size"
    limit_bytes = int(match.group(1)) * 1024 * 1024
    # Worst case: every character takes 4 bytes in UTF-8, plus JSON escaping.
    assert max_page_chars * 4 * 2 < limit_bytes


def test_gateway_waits_longer_than_the_model_timeout():
    # If nginx gives up first, the user gets a gateway error instead of the
    # backend's own clear timeout message.
    gemini_ms = int(re.search(r"_GEMINI_HTTP_TIMEOUT_MS\s*=\s*(\d+)", read(BACKEND_DIR / "llm" / "gemini.py")).group(1))
    nginx_s = int(re.search(r"proxy_read_timeout\s+(\d+)s;", NGINX).group(1))
    assert nginx_s * 1000 > gemini_ms


def test_env_file_is_not_committed():
    gitignore = read(REPO / ".gitignore")
    assert re.search(r"^\.env$", gitignore, re.MULTILINE)


# ---------- optional: the full stack in Docker ----------

needs_docker = pytest.mark.skipif(
    os.getenv("RUN_DOCKER_TESTS") != "1",
    reason="Set RUN_DOCKER_TESTS=1 after 'docker compose up' to run",
)


@pytest.mark.docker
@needs_docker
def test_full_stack_through_the_gateway(simplify_url):
    base = simplify_url.rsplit("/simplify", 1)[0]
    assert httpx.get(f"{base}/health", timeout=5).status_code == 200
    response = httpx.post(simplify_url, json={"text": "<p>hello</p>", "level": 2, "provider": "mock"}, timeout=30)
    assert response.status_code == 200
    assert response.json() == {"simplified": "<p>hello</p>"}
