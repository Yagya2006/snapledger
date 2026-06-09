import pytesseract
from PIL import Image, ImageFilter, ImageEnhance
import io

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def preprocess_image(image_bytes: bytes) -> Image.Image:
    image = Image.open(io.BytesIO(image_bytes))
    image = image.convert("L")
    enhancer = ImageEnhance.Contrast(image)
    image = enhancer.enhance(2.0)
    return image

def extract_text(image_bytes: bytes) -> str:
    image = preprocess_image(image_bytes)
    text = pytesseract.image_to_string(image)
    return text.strip()