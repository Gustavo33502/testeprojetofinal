from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

# Valida os dados para abrir o caixa
class CaixaAbrir(BaseModel):
    saldo_inicial: float = Field(..., ge=0.0, description="O fundo de caixa inicial não pode ser negativo")

# Valida os dados para fechar o caixa
class CaixaFechar(BaseModel):
    saldo_final_dinheiro: float = Field(..., ge=0.0)
    saldo_final_cartao: float = Field(..., ge=0.0)
    saldo_final_pix: float = Field(..., ge=0.0)

# Valida lançamentos manuais de entrada ou retirada de dinheiro
class MovimentacaoCaixaCreate(BaseModel):
    tipo: str = Field(..., description="Deve ser SANGRIA ou SUPRIMENTO")
    valor: float = Field(..., gt=0.0, description="O valor movimentado deve ser maior que zero")
    descricao: Optional[str] = Field(None, max_length=255, description="Motivo da movimentação")

# Resposta padrão de um caixa operando
class CaixaResponse(BaseModel):
    id: int
    operador_id: int
    status: str
    saldo_inicial: float
    data_abertura: datetime
    data_fechamento: Optional[datetime] = None

    class Config:
        from_attributes = True