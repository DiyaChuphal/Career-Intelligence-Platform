import pdfplumber
import re
import pytesseract
from PIL import Image

# ---- Windows: point pytesseract to the installed Tesseract executable ----
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def extract_text_from_pdf(uploaded_file):
    """Extract all text from an uploaded PDF file."""
    text = ""
    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text


def extract_text_from_image(uploaded_file):
    """Extract text from an uploaded image (JPG/PNG) resume using OCR."""
    image = Image.open(uploaded_file)
    text = pytesseract.image_to_string(image)
    return text


def extract_text_from_file(uploaded_file):
    """Route to the correct extractor based on file type."""
    filename = uploaded_file.name.lower()
    if filename.endswith(".pdf"):
        return extract_text_from_pdf(uploaded_file)
    elif filename.endswith((".png", ".jpg", ".jpeg")):
        return extract_text_from_image(uploaded_file)
    else:
        return ""


def extract_email(text):
    """Find the first email address in the text."""
    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    match = re.search(pattern, text)
    return match.group(0) if match else None


def extract_phone(text):
    """Find the first phone number in the text."""
    pattern = r'(\+?\d{1,3}[-.\s]?)?\(?\d{3,5}\)?[-.\s]?\d{3,4}[-.\s]?\d{3,4}'
    match = re.search(pattern, text)
    return match.group(0).strip() if match else None