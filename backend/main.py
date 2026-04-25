from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import pdf_to_word, word_to_pdf

app = FastAPI()

# CORS sozlamalari
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routerlarni ulash
app.include_router(pdf_to_word.router, prefix="/convert", tags=["PDF"])
app.include_router(word_to_pdf.router, prefix="/convert", tags=["Word"])

@app.get("/")
async def root():
    return {"message": "Converter API ishlamoqda!"}