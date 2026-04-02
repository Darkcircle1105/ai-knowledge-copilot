from pathlib import Path
from pypdf import PdfReader


def load_txt_file(file_path: str) -> str:
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def load_pdf_file(file_path: str) -> str:
    reader = PdfReader(file_path)
    text_parts = []

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text_parts.append(page_text)

    return "\n".join(text_parts)


def load_file_content(file_path: str) -> str:
    suffix = Path(file_path).suffix.lower()

    if suffix == ".txt":
        return load_txt_file(file_path)
    elif suffix == ".pdf":
        return load_pdf_file(file_path)
    else:
        raise ValueError(f"Unsupported file type: {suffix}")