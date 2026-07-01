"""
Sistema CRUD - Registro de Clientes de Salão de Cabelo
Arquivo principal de execução.

Campos registrados:
- id          : identificador único do registro
- nome        : nome do cliente
- telefone    : telefone do cliente (opcional)
- data        : data do serviço (formato dd/mm/aaaa)
- servico     : nome do serviço (ex: Corte, Coloração, Escova)
- descricao   : descrição detalhada do serviço realizado
- valor       : valor gasto (em R$)
"""

from config import CAMINHO_DB, CAMINHO_PRODUTOS
from src.database import Database, ProductDatabase
from src.crud import CRUD
from src.ui import Menu


def main():
    """Função principal."""
    db = Database(CAMINHO_DB)
    product_db = ProductDatabase(CAMINHO_PRODUTOS)
    crud = CRUD(db, product_db=product_db)
    menu = Menu(crud)
    menu.exibir_menu()


if __name__ == "__main__":
    main()
