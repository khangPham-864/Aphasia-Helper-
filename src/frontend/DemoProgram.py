# import os
# from google import genai
# import webbrowser

import requests

GATEWAY_URL = "http://localhost:8080"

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
