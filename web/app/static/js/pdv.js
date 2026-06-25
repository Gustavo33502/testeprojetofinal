// Estado global do carrinho no navegador
let carrinho = [];

const inputBusca = document.getElementById('busca-produto');
const listaItens = document.getElementById('lista-itens');
const carrinhoVazio = document.getElementById('carrinho-vazio');

// Captura os atalhos de teclado (F2 e F10)
document.addEventListener('keydown', function(e) {
    if (e.key === 'F2') {
        e.preventDefault();
        inputBusca.focus();
    }
    if (e.key === 'F10') {
        e.preventDefault();
        // Dispara o clique no botão ou abre modal se preferir, aqui chama direto a função padrão
        if (carrinho.length > 0) fecharVenda('Dinheiro');
    }
});

// Evento ao pressionar ENTER no campo de busca/código de barras
inputBusca.addEventListener('keypress', async function(e) {
    if (e.key === 'Enter') {
        const codigo = inputBusca.value.trim();
        if (!codigo) return;

        inputBusca.disabled = true; // Bloqueia temporariamente para evitar cliques duplos do leitor

        try {
            // Consome a rota do Flask que criamos no passo anterior
            const response = await fetch(`/pdv/buscar-produto/${codigo}`);
            
            if (response.ok) {
                const produto = await response.json();
                adicionarAoCarrinho(codigo, produto);
            } else {
                alert("Produto não cadastrado ou não encontrado!");
            }
        } catch (error) {
            alert("Erro ao conectar com o servidor local.");
        } finally {
            inputBusca.value = '';
            inputBusca.disabled = false;
            inputBusca.focus();
        }
    }
});

function adicionarAoCarrinho(codigo, produto) {
    if (carrinhoVazio) carrinhoVazio.style.display = 'none';

    // Se o produto já estiver no carrinho, apenas incrementa a quantidade
    const itemExistente = carrinho.find(item => item.codigo === codigo);
    
    if (itemExistente) {
        itemExistente.qtd++;
        itemExistente.subtotal = itemExistente.qtd * itemExistente.preco;
    } else {
        carrinho.push({
            item: carrinho.length + 1,
            codigo: codigo,
            nome: produto.nome, // Espera 'nome' vindo da API
            qtd: 1,
            preco: produto.preco_venda, // Espera 'preco_venda' vindo da API
            subtotal: produto.preco_venda
        });
    }

    atualizarInterface(carrinho[carrinho.length - 1]);
}

function atualizarInterface(ultimoItem) {
    listaItens.innerHTML = '';
    let totalGeral = 0;

    carrinho.forEach(i => {
        totalGeral += i.subtotal;
        const row = document.createElement('tr');
        row.className = "hover:bg-slate-50 transition-colors";
        row.innerHTML = `
            <td class="p-4 text-center text-slate-400 font-mono text-sm">${i.item}</td>
            <td class="p-4 font-mono text-sm text-slate-500">${i.codigo}</td>
            <td class="p-4 text-slate-900 font-semibold">${i.nome}</td>
            <td class="p-4 text-center font-mono">${i.qtd}</td>
            <td class="p-4 text-right font-mono text-slate-500">R$ ${i.preco.toFixed(2)}</td>
            <td class="p-4 text-right font-mono font-bold text-slate-900">R$ ${i.subtotal.toFixed(2)}</td>
        `;
        listaItens.appendChild(row);
    });

    if (ultimoItem) {
        document.getElementById('ultimo-item-nome').innerText = ultimoItem.nome;
        document.getElementById('ultimo-item-detalhe').innerText = `Qtd: ${ultimoItem.qtd} x R$ ${ultimoItem.preco.toFixed(2)}`;
    }

    document.getElementById('resumo-subtotal').innerText = `R$ ${totalGeral.toFixed(2)}`;
    document.getElementById('total-geral').innerText = `R$ ${totalGeral.toFixed(2)}`;
}

async function fecharVenda(metodoPagamento) {
    if (carrinho.length === 0) {
        alert("Nenhum produto no carrinho!");
        return;
    }

    const totalVenda = carrinho.reduce((acc, i) => acc + i.subtotal, 0);

    // Monta o payload exatamente como o back-end vai precisar
    const payload = {
        forma_pagamento: metodoPagamento,
        total: totalVenda,
        itens: carrinho.map(i => ({
            codigo_barras: i.codigo,
            quantidade: i.qtd
        }))
    };

    try {
        const response = await fetch('/pdv/finalizar-venda', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        });

        if (response.ok) {
            alert(`Venda realizada com sucesso via ${metodoPagamento}!`);
            limparPDV();
        } else {
            const erroData = await response.json();
            alert(`Erro ao finalizar: ${erroData.erro}`);
        }
    } catch (error) {
        alert("Erro crítico de comunicação.");
    }
}

function limparPDV() {
    carrinho = [];
    document.getElementById('ultimo-item-nome').innerText = "-";
    document.getElementById('ultimo-item-detalhe').innerText = "Qtd: 0 x R$ 0,00";
    document.getElementById('resumo-subtotal').innerText = "R$ 0,00";
    document.getElementById('total-geral').innerText = "R$ 0,00";
    listaItens.innerHTML = `<tr id="carrinho-vazio"><td colspan="6" class="p-12 text-center text-slate-400 italic">Nenhum item bipado. Comece digitando um produto acima.</td></tr>`;
    inputBusca.focus();
}