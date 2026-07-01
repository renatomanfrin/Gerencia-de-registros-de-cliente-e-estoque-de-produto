"""
Definições de modelos e constantes do sistema.
"""

# Campos do registro de cliente
CAMPOS = ["id", "nome", "telefone", "data", "servico", "descricao", "valor", "forma_pagamento", "produtos_usados"]

# Formas de pagamento aceitas
FORMAS_PAGAMENTO = ["Pix", "Cartão", "Dinheiro", "Link de Pagamento"]

# Nomes dos campos para exibição
NOMES_CAMPOS = {
    "id": "ID",
    "nome": "Cliente",
    "telefone": "Telefone",
    "data": "Data",
    "servico": "Serviço",
    "descricao": "Descrição",
    "valor": "Valor (R$)",
    "forma_pagamento": "Forma de Pagamento",
    "produtos_usados": "Produtos Usados"
}

# Campos e nomes para produtos/estoque
PRODUTO_CAMPOS = ["id", "nome", "preco", "quantidade"]

NOMES_PRODUTO = {
    "id": "ID",
    "nome": "Produto",
    "preco": "Preço (R$)",
    "quantidade": "Quantidade em Estoque"
}
