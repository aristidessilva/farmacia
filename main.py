"""
main.py
Ponto de entrada da API REST da Farmácia.
Execute com:  uvicorn main:app --reload
Docs em:      http://localhost:8000/docs
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import produtos, clientes, funcionarios, vendas, estoque

app = FastAPI(
    title="API Farmácia",
    description="Sistema backend de farmácia para fins de estudo — Python + MySQL + FastAPI",
    version="1.0.0",
)

# CORS (necessário se futuramente adicionar front-end)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registra os routers
app.include_router(produtos)
app.include_router(clientes)
app.include_router(funcionarios)
app.include_router(vendas)
app.include_router(estoque)


@app.get("/", tags=["Root"])
def root():
    return {
        "mensagem": "API Farmácia funcionando!",
        "docs": "/docs",
        "redoc": "/redoc",
    }


@app.get("/health", tags=["Root"])
def health():
    from db.connection import testar_conexao
    try:
        testar_conexao()
        return {"status": "ok", "banco": "conectado"}
    except Exception as e:
        return {"status": "erro", "detalhe": str(e)}
