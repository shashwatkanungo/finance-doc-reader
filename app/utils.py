import io
from typing import Tuple
import pdfplumber
import docx

def extract_text_from_pdf_bytes(pdf_bytes: bytes) -> str:
    text = []
    with pdfplumber.open(io.BytesIO(pdf_bytes)) as pdf:
        for page in pdf.pages:
            p = page.extract_text()
            if p:
                text.append(p)
    return "\n".join(text)

def extract_text_from_docx_bytes(docx_bytes: bytes) -> str:
    with io.BytesIO(docx_bytes) as bio:
        doc = docx.Document(bio)
        paragraphs = [p.text for p in doc.paragraphs if p.text]
    return "\n".join(paragraphs)

def normalize_whitespace(s: str) -> str:
    return " ".join(s.split())
