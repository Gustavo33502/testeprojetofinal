from pydantic import BaseModel, Field, RootModel
from typing import List
from datetime import datetime

# Valida cada item que vem dentro do carrinho de compras
class ItemVendaCreate(BaseModel):
    codigo_barras: str = Field(..., description="Código de barras do produto bipado")
    quantidade: int = Field(..., gt=0, description="A quantidade deve ser maior que zero")

# Valida o payload principal da venda enviado pelo Flask
class VendaCreate(BaseModel):
    forma_pagamento: str = Field(..., description="Meio de pagamento: Dinheiro, Pix ou Cartão")
    total: float = Field(..., ge=0.0, description="O total da venda não pode ser negativo")
    itens: List[ItemVendaCreate] = Field(..., min_items=1, description="A venda deve conter pelo menos um item")

# Estrutura do item que a API devolve (inclui IDs criados pelo MySQL)
class ItemVendaResponse(BaseModel):
    id: int
    produto_id: int
    quantidade: int
    preco_unitario: float
    subtotal: float

    class Config:
        from_attributes = True

# Estrutura da resposta completa da venda para o Flask
class VendaResponse(BaseModel):
    id: int
    caixa_id: int
    forma_pagamento: str
    total: float
    data_venda: datetime
    itens: List[ItemVendaResponse]

    class Config:
        from_attributes = True