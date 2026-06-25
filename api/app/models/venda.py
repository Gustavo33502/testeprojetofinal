from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from api.app.core.database import Base

class Venda(Base):
    __tablename__ = "vendas"

    id = Column(Integer, primary_key=True, index=True)
    caixa_id = Column(Integer, ForeignKey("caixas.id"), nullable=False)
    forma_pagamento = Column(String(50), nullable=False)  # Dinheiro, Pix, Cartão
    total = Column(Float, nullable=False)
    data_venda = Column(DateTime, default=datetime.utcnow)

    # Relacionamento 1:N (Uma venda tem muitos itens)
    itens = relationship("ItemVenda", back_populates="venda", cascade="all, delete-orphan")


class ItemVenda(Base):
    __tablename__ = "itens_venda"

    id = Column(Integer, primary_key=True, index=True)
    venda_id = Column(Integer, ForeignKey("vendas.id"), nullable=False)
    produto_id = Column(Integer, ForeignKey("produtos.id"), nullable=False) # Chave estrangeira para o estoque
    quantidade = Column(Integer, nullable=False)
    preco_unitario = Column(Float, nullable=False)
    subtotal = Column(Float, nullable=False)

    venda = relationship("Venda", back_populates="itens")
    # O modelo 'Produto' será criado pelo seu colega do backoffice
    produto = relationship("Produto")