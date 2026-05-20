import os
import requests
from bs4 import BeautifulSoup

models = {
    "ViT": "https://huggingface.co/docs/transformers/model_doc/vit",
    "CLIP": "https://huggingface.co/docs/transformers/model_doc/clip",
    "DETR": "https://huggingface.co/docs/transformers/model_doc/detr",
    "Bit":  "https://huggingface.co/docs/transformers/model_doc/bit",
    "Swin": "https://huggingface.co/docs/transformers/model_doc/swin"
}

headers = {
    "User-Agent": "Mozilla/5.0"
}

main_folder = "Vision Models"
os.makedirs(main_folder, exist_ok=True)

for model_name, url in models.items():

    print("Processing:", model_name)

    # Create folder
    model_folder = os.path.join(main_folder, model_name)
    os.makedirs(model_folder, exist_ok=True)

    # Request page
    response = requests.get(url, headers=headers)

    # Parse page
    soup = BeautifulSoup(response.text, "html.parser")

    # Extract useful text
    content = ""

    tags = soup.find_all(["h1", "h2", "h3", "p", "li"])

    for tag in tags:
        text = tag.get_text(strip=True)

        if text:
            content += text + "\n\n"

    # Save into txt file
    file_path = os.path.join(model_folder, "data.txt")

    with open(file_path, "w", encoding="utf-8") as file:
        file.write(content)

    print("Saved:", file_path)

print("Task Completed Successfully")