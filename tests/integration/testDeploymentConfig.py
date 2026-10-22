import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def _read(relative):
    return (ROOT / relative).read_text(encoding="utf-8")


# INT-10. The extension URL, gateway port, backend port, health check, body limit, read timeout, and .gitignore agree.
def test_int_10_ports_limit_and_timeout():
    background = _read("src/frontend/ChromeExtension/background.js")
    manifest = json.loads(_read("src/frontend/ChromeExtension/manifest.json"))
    compose = _read("docker-compose.yaml")
    nginx = _read("deployment/nginx.conf")
    dockerfile = _read("src/backend/Dockerfile")
    gitignore = _read(".gitignore")
    gemini = _read("src/backend/llm/gemini.py")

    url = re.search(r'SIMPLIFY_URL = "([^"]+)"', background).group(1)
    assert url == "http://localhost:8080/simplify"
    assert "http://localhost:8080/*" in manifest["host_permissions"]
    assert '"8080:80"' in compose

    assert "proxy_pass http://backend:8000" in nginx
    assert "EXPOSE 8000" in dockerfile
    assert '"--port", "8000"' in dockerfile
    assert "http://127.0.0.1:8000/health" in compose

    size = re.search(r"client_max_body_size\s+(\d+)([kKmM])?", nginx)
    number = int(size.group(1))
    unit = (size.group(2) or "").lower()
    limit = number * {"k": 1024, "m": 1024 * 1024}.get(unit, 1)
    assert limit >= 250000

    read_timeout = int(re.search(r"proxy_read_timeout\s+(\d+)s", nginx).group(1))
    model_timeout_ms = int(
        re.search(r"_GEMINI_HTTP_TIMEOUT_MS\s*=\s*(\d+)", gemini).group(1)
    )
    assert read_timeout > model_timeout_ms / 1000

    assert any(line.strip() == ".env" for line in gitignore.splitlines())
