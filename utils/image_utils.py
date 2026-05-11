import requests
from urllib.parse import quote

def generate_image(prompt):

    encoded_prompt = quote(prompt)

    url = f"https://image.pollinations.ai/prompt/{encoded_prompt}"

    response = requests.get(url)

    if response.status_code != 200:
        raise Exception(
            f"Image generation failed: {response.text}"
        )

    return response.content