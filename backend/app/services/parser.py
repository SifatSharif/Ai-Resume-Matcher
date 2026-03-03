from typing import Tuple
import io

import pdfplumber
from docx import Document

SUPPORTED = {".pdf", ".docx"}

def parse_resume(file_bytes: bytes, filename: str) -> Tuple[str, str]:
    lower = filename.lower()
    if lower.endswith(".pdf"):
        text = _parse_pdf(file_bytes)
        return text, "pdf"
    if lower.endswith(".docx"):
        text = _parse_docx(file_bytes)
        return text, "docx"
    raise ValueError("Unsupported file type. Use PDF or DOCX.")

def _parse_pdf(file_bytes: bytes) -> str:
    out = []
    with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
        for page in pdf.pages:
            out.append(page.extract_text() or "")
    return "\n".join(out).strip()

def _parse_docx(file_bytes: bytes) -> str:
    doc = Document(io.BytesIO(file_bytes))
    return "\n".join([p.text for p in doc.paragraphs]).strip()