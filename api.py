import google.generativeai as genai
from PIL import Image
from config import GEMINI_API_KEY, MODEL_NAME

# Configure API
genai.configure(api_key=GEMINI_API_KEY)
vision_model = genai.GenerativeModel(MODEL_NAME)

def generate_vision_prompt(filepath):
    """Processes the image and fetches the prompt description from Gemini."""
    # 1. Open the image using PIL
    img = Image.open(filepath)

    # Convert to RGB if it has transparency to avoid color issues
    if img.mode in ("RGB", "P"):
        img = img.convert("RGB")

    # 2. Ask Gemini to describe the image
    prompt_instruction = "Describe this image in extreme detail, focusing on subjects, lighting, environment, and style, as if writing an AI image generation prompt. Keep it to one paragraph."

    response = vision_model.generate_content([prompt_instruction, img])

    # 3. Parse and return the output
    return response.text.strip()