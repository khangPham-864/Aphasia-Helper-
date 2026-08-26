# import os
# from google import genai
# import webbrowser

import json
from http.server import BaseHTTPRequestHandler, HTTPServer

import requests

GATEWAY_URL = "http://localhost:8080"
CLIENT_PORT = 8765  # extension talks here; backend stays on 8080


def transform_blocks(blocks, domain=None):
    payload = {
        "url_domain": domain,
        "blocks": blocks
    }

    response = requests.post(
        f"{GATEWAY_URL}/api/v1/transform",
        json=payload,
        timeout=60
    )

    response.raise_for_status()
    return response.json()


class Handler(BaseHTTPRequestHandler):
    def _send_json(self, status_code, payload):
        encoded = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(encoded)))
        self.end_headers()
        self.wfile.write(encoded)

    def do_POST(self):
        if self.path != "/transform":
            self.send_error(404)
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
            body = json.loads(self.rfile.read(length))
            result = transform_blocks(
                blocks=body["blocks"],
                domain=body.get("url_domain"),
            )
            self._send_json(200, result)
        except requests.HTTPError as exc:
            status_code = exc.response.status_code if exc.response is not None else 502
            self._send_json(status_code, {"detail": "DemoProgram could not transform"})
        except requests.Timeout:
            self._send_json(504, {"detail": "The transformation provider timed out."})
        except requests.ConnectionError:
            self._send_json(502, {"detail": "The transformation provider could not be reached."})
        except (KeyError, TypeError, json.JSONDecodeError, ValueError):
            self._send_json(400, {"detail": "Invalid transform request."})
        except Exception:
            self._send_json(500, {"detail": "An unexpected error occurred."})

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.end_headers()


if __name__ == "__main__":
    print(f"Frontend API client on http://localhost:{CLIENT_PORT}/transform")
    HTTPServer(("127.0.0.1", CLIENT_PORT), Handler).serve_forever()
