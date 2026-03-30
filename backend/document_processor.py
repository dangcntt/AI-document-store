import fitz # PyMuPDF
import pandas as pd
import io

def extract_text_from_pdf(file_bytes: bytes) -> str:
    text = ""
    with fitz.open(stream=file_bytes, filetype="pdf") as doc:
        for page in doc:
            text += page.get_text() + "\n"
    return text

def extract_text_from_excel(file_bytes: bytes) -> str:
    df = pd.read_excel(io.BytesIO(file_bytes), engine="openpyxl")
    # Biến CSV thành String thuần cho Gemini dễ đọc
    return df.to_csv(index=False)
