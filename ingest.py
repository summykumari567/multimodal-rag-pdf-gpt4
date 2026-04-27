from pdf2image import convert_from_path
import openai
from utils import img_to_b64

openai.api_key = "YOUR_API_KEY"

def describe_page(img):
    b64 = img_to_b64(img)

    response = openai.chat.completions.create(
        model="gpt-4o",
        messages=[{
            "role": "user",
            "content": [
                {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{b64}"}},
                {"type": "text", "text": "Extract and describe all text, charts, and tables."}
            ]
        }]
    )

    return response.choices[0].message.content


def ingest_pdf(pdf_path, vector_store):
    pages = convert_from_path(pdf_path)

    for i, page in enumerate(pages):
        description = describe_page(page)

        doc = {
            "page": i,
            "content": description
        }

        vector_store.add(doc)