# routes/word_to_pdf.py

import subprocess
import shutil
from pathlib import Path
from fastapi import APIRouter, UploadFile, File
from fastapi.responses import FileResponse

router = APIRouter()
upload_dir = Path("temp_files")

# LibreOffice'ning Windowsdagi to'liq yo'li
LIBREOFFICE_PATH = r"C:\Program Files\LibreOffice\program\soffice.exe"

@router.post("/word-to-pdf")
async def word_to_pdf(file: UploadFile = File(...)):
    docx_path = upload_dir / (file.filename or "doc.docx")
    
    with open(docx_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        # "libreoffice" o'rniga LIBREOFFICE_PATH ni ishlatamiz
        subprocess.run([
            LIBREOFFICE_PATH, 
            "--headless", 
            "--convert-to", "pdf", 
            str(docx_path), 
            "--outdir", str(upload_dir)
        ], check=True)

        pdf_path = docx_path.with_suffix(".pdf")
        
        if pdf_path.exists():
            return FileResponse(path=pdf_path, filename=pdf_path.name)
        else:
            return {"error": "PDF fayl yaratilmadi"}
            
    except Exception as e:
        return {"error": f"Konvertatsiya xatosi: {str(e)}"}