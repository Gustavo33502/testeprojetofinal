from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from api.app.core.database import Base  # Conexão que seu grupo configurará

class Caixa(Base):
    __tablename__ = "caixas"

    id = Column(Integer, primary_key=True, index=True)
    operador_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    status = Column(String(20), default="ABERTO")  # ABERTO, FECHADO
    saldo_inicial = Column(Float, nullable=False)   # Fundo de caixa
    saldo_final_dinheiro = Column(Float, default=0.0)
    saldo_final_cartao = Column(Float, default=0.0)
    saldo_final_pix = Column(Float, default=0.0)
    data_abertura = Column(DateTime, default=datetime.utcnow)
    data_fechamento = Column(DateTime, nullable=True)

    # Relacionamentos
    movimentacoes = relationship("MovimentacaoCaixa", back_populates="caixa")

    class MovimentacaoCaixa(Base):
    __tablename__ = "movimentacoes_caixa"

    id = Column(Integer, primary_key=True, index=True)
    caixa_id = Column(Integer, ForeignKey("caixas.id"), nullable=False)
    tipo = Column(String(20), nullable=False)  # SUPRIMENTO, SANGRIA, VENDA
    valor = Column(Float, nullable=False)
    descricao = Column(String(255), nullable=True)
    data_hora = Column(DateTime, default=datetime.utcnow)

    caixa = relationship("Caixa", back_populates="movimentacoes")