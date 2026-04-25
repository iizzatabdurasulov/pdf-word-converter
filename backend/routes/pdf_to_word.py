from fastapi import APIRouter, UploadFile, File
from fastapi.responses import FileResponse
from pdf2docx import Converter
from pathlib import Path
import shutil

router = APIRouter()
upload_dir = Path("temp_files")

@router.post("/pdf-to-word")
async def pdf_to_word(file: UploadFile = File(...)):
    pdf_path = upload_dir / (file.filename or "doc.pdf")
    docx_path = pdf_path.with_suffix(".docx")

    with open(pdf_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    cv = Converter(str(pdf_path))
    cv.convert(str(docx_path))
    cv.close()

    return FileResponse(path=docx_path, filename=docx_path.name)