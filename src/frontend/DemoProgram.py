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

# client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

# def llmRequest(html):
#     response = client.models.generate_content(
#         model="gemini-3.5-flash",
#         contents=f"given the attached html convert it to an aphasia friendly form using these rules, your response should be only html"
#                  f"Use short words, short sentences (aim for ~5 words per sentence), and short paragraphs.\
#                     Express only one idea per sentence — avoid complex or compound sentence structures.\
#                     Write in plain, direct language that gets straight to the point.\
#                     Prefer common, high-frequency words over rare or technical ones.\
#                     Choose concrete, highly imageable words — ones that easily bring a clear mental picture — over abstract ones.\
#                     Avoid metaphors, idioms, and other abstract/figurative language.\
#                     Do not use jargon or acronyms.\
#                     Spell out whole words; avoid slang and abbreviations.\
#                     If an unfamiliar term is unavoidable, define it in a short glossary placed at the start of the content.\
#                     Avoid pronouns where the referent isn't obvious — name the actor explicitly (e.g., \"The council has funding\" instead of \"We have funding\")."
#                  f"feel free to add images and icons wherever reasonable, focus more on modifying the html rather than creating something entirely new, {html}",
#     )
#     print(response.usage_metadata) # prompt_token_count, candidates_token_count, total_token_count
#     return response.text


# def getHtml(url):
#     response = requests.get(url)
#     return response.text


# def extract(url):
#     html = getHtml(url)

#     response = llmRequest(html)
#     # print(response)

#     testHtml(response)

# def testHtml(html):
#     with open("output.html", "w", encoding="utf-8") as file:
#         file.write(html)

#     path = os.path.abspath("output.html")
#     webbrowser.open(f"file://{path}")


# extract("https://man7.org/linux/man-pages/man3/printf.3.html")
# # path = os.path.abspath("output.html")
# # webbrowser.open(f"file://{path}")
