from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from openai_service import resumir_noticias
import os

app = FastAPI()

# Permite o frontend (aberto no navegador) chamar o backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve os arquivos do frontend em /static
frontend_path = os.path.join(os.path.dirname(__file__), "..", "frontend")
app.mount("/static", StaticFiles(directory=frontend_path), name="static")


class ResumoRequest(BaseModel):
    noticias: str


@app.get("/")
def home():
    # Abre o index.html ao acessar http://localhost:8000
    return FileResponse(os.path.join(frontend_path, "index.html"))


@app.post("/resumir")
def resumir(request: ResumoRequest):
    print("\n=== REQUISIÇÃO RECEBIDA ===")
    print(request.noticias[:100], "...")

    resposta = resumir_noticias(request.noticias)

    return {"resumo": resposta}
