"""Starts the real backend server for the integration tests.

The server runs as a separate process on a free port, exactly as it does
in Docker, but with the mock provider. No API key is used and no tokens
are spent: the keys are set to empty strings, and load_dotenv() does not
override variables that already exist.
"""

import os
import re
import socket
import subprocess
import sys
import time
from pathlib import Path

import httpx
import pytest

REPO = Path(__file__).resolve().parents[2]
BACKEND_DIR = REPO / "src" / "backend"
EXTENSION_DIR = REPO / "src" / "frontend" / "ChromeExtension"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


@pytest.fixture(scope="session")
def backend_url():
    port = free_port()
    env = {**os.environ, "LLM_PROVIDER": "mock", "GEMINI_API_KEY": "", "OPENAI_API_KEY": ""}
    process = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "main:app", "--host", "127.0.0.1", "--port", str(port)],
        cwd=BACKEND_DIR,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    url = f"http://127.0.0.1:{port}"

    deadline = time.time() + 30
    while time.time() < deadline:
        if process.poll() is not None:
            output = process.stdout.read().decode(errors="replace")
            pytest.fail(f"Backend server exited during start-up:\n{output}")
        try:
            if httpx.get(f"{url}/health", timeout=1).status_code == 200:
                break
        except httpx.HTTPError:
            time.sleep(0.2)
    else:
        process.kill()
        pytest.fail("Backend server did not start within 30 seconds")

    yield url

    process.terminate()
    try:
        process.wait(timeout=10)
    except subprocess.TimeoutExpired:
        process.kill()


@pytest.fixture(scope="session")
def background_js() -> str:
    return read(EXTENSION_DIR / "background.js")


@pytest.fixture(scope="session")
def extension_body_keys(background_js) -> list[str]:
    """The field names background.js puts in the request body."""
    match = re.search(r"body:\s*JSON\.stringify\(\{([^}]*)\}\)", background_js)
    assert match, "Could not find the request body in background.js"
    return [part.split(":")[0].strip() for part in match.group(1).split(",") if part.strip()]


@pytest.fixture(scope="session")
def simplify_url(background_js) -> str:
    match = re.search(r'const SIMPLIFY_URL\s*=\s*"([^"]+)"', background_js)
    assert match, "Could not find SIMPLIFY_URL in background.js"
    return match.group(1)


@pytest.fixture(scope="session")
def max_page_chars(background_js) -> int:
    match = re.search(r"const MAX_PAGE_CHARS\s*=\s*([\d_]+)", background_js)
    assert match, "Could not find MAX_PAGE_CHARS in background.js"
    return int(match.group(1).replace("_", ""))
