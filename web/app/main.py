import os
from flask import Flask, redirect, url_for
from app.routes.pdv import pdv_bp

app = Flask(
    __name__,
    template_folder='templates',
    static_folder='static'
)

# Configurações básicas
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'senai_alagoas_chave_secreta_123')

# Registo de rotas (Blueprints)
app.register_blueprint(pdv_bp)

# Rota raiz do site redireciona direto para o teu PDV por enquanto
@app.route('/')
def index():
    return redirect(url_for('pdv.terminal_pdv'))

if __name__ == '__main__':
    # Roda o Flask na porta 5000 com o modo de depuração ativo
    app.run(debug=True, host='127.0.0.1', port=5000)