from fastapi import UploadFile
import PyPDF2
import docx2txt
from io import BytesIO

FILE_SIZE_LIMIT = 5 * 1024 * 1024  # 5 MB

def validate_file(file: UploadFile):   # here .docs file is also allowed to be uploaded and the file size limit is 5 MB
    if not file:
        raise ValueError("No file provided")
    if file.content_type != "application/pdf" and file.content_type != "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        raise ValueError("Only PDF and DOCX files are allowed")
    if file.size > FILE_SIZE_LIMIT:
        raise ValueError("File size exceeds the limit of 5 MB")
    

    
def extract_text_from_pdf(file: UploadFile) -> str:
    """
    Extracts text from a PDF file.

    Args:
        file (UploadFile): The uploaded PDF file.
    """
    # Implement the logic to extract text from the PDF file
    # You can use libraries like PyPDF2 or pdfminer.six for this purpose
    # For example, using PyPDF2:
    # write condition if the file is not a PDF and also make the condition for docs file extraction
    if file.content_type == "application/pdf":
        pdf_reader = PyPDF2.PdfReader(file.file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text()
        return text
    else:
        # extract the docs file text using docx2txt library
        return docx2txt.process(file.file)