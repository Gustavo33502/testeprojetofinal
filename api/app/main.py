from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="SENAI Alagoas - API ERP/PDV",
    description="Back-end robusto para gestão de vendas e stock",
    version="1.0.0"
)

# Permite que o Flask e o Navegador acedam à API sem problemas de CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rota de teste temporária para o teu PDV parar de usar dados falsos no HTML
@app.get("/produtos/{codigo_barras}")
def buscar_produto_teste(codigo_barras: str):
    # Simula o comportamento do MySQL enquanto a tabela não está pronta
    banco_temporario = {
        "789100010": {"nome": "Coca-Cola Lata 350ml", "preco_venda": 4.50},
        "789200020": {"nome": "Salgadinho Doritos 140g", "preco_venda": 9.90},
        "1": {"nome": "Pão de Forma Tradicional", "preco_venda": 7.49}
    }
    
    if codigo_barras in banco_temporario:
        return banco_temporario[codigo_barras]
    
    raise HTTPException(status_code=404, detail="Produto não encontrado no banco")

@app.get("/")
def rota_inicial():
    return {"status": "API Online", "documentacao": "/docs"}