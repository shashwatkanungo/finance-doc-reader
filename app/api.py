from fastapi import APIRouter, UploadFile, File, HTTPException
from .processor import process_file_upload

router = APIRouter()

@router.post("/extract/ner")
async def extract_ner(file: UploadFile = File(...), mode: str = "hybrid"):
    content = await file.read()
    try:
        result = process_file_upload(content, file.filename, mode=mode)
        return {"status": "ok", "file": file.filename, "result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
