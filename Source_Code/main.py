from pathlib import Path
from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from ai_generate import ask_memory

BASE_DIR = Path(__file__).resolve().parent
FRONTEND = BASE_DIR / "frontend"

app = FastAPI(title="MemoryOS - AI Memory Reconstruction", version="1.0")

app.mount("/static", StaticFiles(directory=str(FRONTEND)), name="static")

@app.get("/")
def home():
    return FileResponse(FRONTEND / "index.html")

@app.get("/memory/ask")
def ask_about_memory(question: str):
    try:
        result = ask_memory(question)
        if isinstance(result, dict):
            return {"question": question, **result}
        return {"question": question, "answer": result}
    except Exception as e:
        raise HTTPException(status_code=503, detail=str(e))

@app.get("/health")
def health():
    return {"status": "online", "service": "MemoryOS"}

@app.post("/memory/import")
async def import_memory(file: UploadFile = File(...), source: str = Form(...)):
    # This endpoint is intentionally a safe frontend integration point.
    # Connect it to your existing data_import.py parser/SQLite insert logic.
    content = await file.read()
    if not content:
        raise HTTPException(status_code=400, detail="Empty file")
    return {
        "message": f"{file.filename} received from {source}. Connect your existing importer to save parsed records.",
        "source": source,
        "filename": file.filename
    }
