import os
from flask import Blueprint, render_template, request, jsonify
import requests  # Certifique-se de adicionar requests no seu web/requirements.txt
from flask import Blueprint, render_template

pdv_bp = Blueprint('pdv', __name__)

@pdv_bp.route('/pdv')
def terminal_pdv():
    return render_template('pdv/terminal.html')
    
pdv_bp = Blueprint('pdv', __name__)

# A URL da API vem de variáveis de ambiente (Boa prática exigida no requisito mínimo)
API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

@pdv_bp.route('/pdv')
def terminal_pdv():
    """Renderiza a tela principal do Frente de Caixa"""
    return render_template('pdv/terminal.html')

@pdv_bp.route('/pdv/buscar-produto/<string:codigo>')
def buscar_produto(codigo):
    """Busca o produto na API FastAPI e devolve para o JavaScript"""
    try:
        # O Flask consome a API FastAPI usando HTTP
        resposta = requests.get(f"{API_URL}/produtos/{codigo}", timeout=5)
        
        if resposta.status_code == 200:
            return jsonify(resposta.json()), 200
        return jsonify({"erro": "Produto não encontrado"}), 404
        
    except requests.exceptions.RequestException:
        return jsonify({"erro": "Não foi possível conectar ao servidor back-end"}), 500

@pdv_bp.route('/pdv/finalizar-venda', methods=['POST'])
def finalizar_venda():
    """Envia os dados do carrinho de compras para salvar na API FastAPI"""
    dados_venda = request.get_json()
    
    try:
        # Envia o payload da venda para o endpoint correspondente na API
        resposta = requests.post(f"{API_URL}/vendas", json=dados_venda, timeout=5)
        
        if resposta.status_code in [200, 201]:
            return jsonify(resposta.json()), 200
        return jsonify({"erro": "Erro ao processar venda no back-end"}), resposta.status_code
        
    except requests.exceptions.RequestException:
        return jsonify({"erro": "Erro de comunicação com o servidor back-end"}), 500