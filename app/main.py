import uvicorn
from fastapi import FastAPI
from .api import router as api_router

app = FastAPI(title="Finance Document Reader - NER PoC")
app.include_router(api_router, prefix="/api")

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
