import os
import requests
import json
from dotenv import load_dotenv
from io import BytesIO
from PIL import Image, ImageTk
import tkinter as tk

load_dotenv()

NEBIUS_API_KEY = os.getenv("NEBIUS_API_KEY")
if not NEBIUS_API_KEY:
    raise RuntimeError("Please set NEBIUS_API_KEY env variable")

BASE_URL = "https://api.studio.nebius.ai/v1/images/generations"

def generate_image(prompt: str,
                   model: str = "black-forest-labs/flux-schnell",
                   width: int = 512,
                   height: int = 512,
                   num_inference_steps: int = 30,
                   negative_prompt: str = None,
                   seed: int = None,
                   response_format: str = "url"):
    headers = {
        "Authorization": f"Bearer {NEBIUS_API_KEY}",
        "Content-Type": "application/json"
    }
    extra = {
        "width": width,
        "height": height,
        "num_inference_steps": num_inference_steps
    }
    if negative_prompt:
        extra["negative_prompt"] = negative_prompt
    if seed is not None:
        extra["seed"] = seed

    body = {
        "model": model,
        "prompt": prompt,
        "response_format": response_format,
        "extra_body": extra
    }

    resp = requests.post(BASE_URL, headers=headers, json=body)
    resp.raise_for_status()
    return resp.json()

def main():
    prompt = input("Enter your image prompt: ")
    neg = input("Enter negative prompt (optional): ").strip()
    neg = neg if neg else None

    try:
        result = generate_image(
            prompt=prompt,
            width=512,
            height=512,
            num_inference_steps=30,
            negative_prompt=neg,
            seed=42,
            response_format="url"
        )
        url = result["data"][0]["url"]
        print("Image URL:", url)

        # अब image डाउनलोड करके UI पर show करेंगे
        img_data = requests.get(url).content
        img = Image.open(BytesIO(img_data))

        root = tk.Tk()
        root.title("Generated Image")
        tk_img = ImageTk.PhotoImage(img)
        label = tk.Label(root, image=tk_img)
        label.pack()
        root.mainloop()

    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
