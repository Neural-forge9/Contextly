from pypdf import PdfReader

def extract_text_from_pdf(file_path:str) -> str:
    """Reads a PDF and returns all its text as one big string."""
    reader = PdfReader(file_path)
    full_text = ""
    for page in reader.pages:
        full_text += page.extract_text() + "\n"
    return full_text

def chunk_text(text:str, chunk_size:int=1000, overlap:int=100) -> list[str]:
    """Splits text into overlapping chunks of roughly `chunk_size` characters."""
    if overlap >= chunk_size:
        raise ValueError("overlap must be smaller than chunk_size")
    
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start = end - overlap
    return chunks