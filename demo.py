import requests
import base64
from PIL import Image
import io

API_KEY = "sk-sSjBmvuo0KnvSsoBhiTtI2PFwAkHih5G98mvM9Wf3TRVyLY3"  
API_URL = "https://api.stability.ai/v1/generation/stable-diffusion-xl-1024-v1-0/text-to-image"

prompt = "Create a picture of my cat eating a nano-banana in a  fancy restaurant under the Gemini constellation"
   

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
}

payload = {
    "text_prompts": [{"text": prompt}],
    "height": 1024,
    "width": 1024,
    "samples": 1,
}

response = requests.post(API_URL, headers=headers, json=payload)

if response.status_code != 200:
    print("Error:", response.status_code, response.text)
else:
    data = response.json()
    b64 = data["artifacts"][0]["base64"]
    img = Image.open(io.BytesIO(base64.b64decode(b64)))
    img.save("result.png")
    print("Image saved as result.png")
