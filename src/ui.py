"""
Interface com o usuário - Menu principal.
"""

from src.auth import Autenticacao


class Menu:
    """Gerencia o menu interativo do sistema."""
    
    def __init__(self, crud):
        self.crud = crud
    
    def exibir_menu(self):
        """Exibe o menu principal e executa a operação escolhida."""
        while True:
            print("=" * 50)
            print("   SISTEMA DE REGISTRO - SALÃO DE CABELO")
            print("=" * 50)
            print("1 - Criar novo registro (cliente + serviço)")
            print("2 - Listar todos os registros")
            print("3 - Buscar registros por cliente")
            print("4 - Atualizar um registro")
            print("5 - Deletar um registro")
            print("6 - Relatório de pagamentos por forma")
            print("7 - Gerenciar estoque de produtos")
            print("0 - Sair")
            escolha = input("\nEscolha uma opção: ").strip()
            
            if escolha == "1":
                self.crud.criar_registro()
            elif escolha == "2":
                self.crud.listar_registros()
            elif escolha == "3":
                self.crud.buscar_por_cliente()
            elif escolha == "4":
                self.crud.atualizar_registro()
            elif escolha == "5":
                self.crud.deletar_registro()
            elif escolha == "6":
                if Autenticacao.validar_acesso():
                    self.crud.relatorio_pagamento()
                else:
                    print("\n⚠️ Relatório financeiro não liberado.\n")
            elif escolha == "7":
                self.menu_estoque()
            elif escolha == "0":
                print("Saindo... 👋")
                break
            else:
                print("\nOpção inválida. Tente novamente.\n")

    def menu_estoque(self):
        """Submenu para gerenciar produtos/estoque."""
        if not hasattr(self.crud, 'product_db') or not self.crud.product_db:
            print("\n❌ Módulo de estoque não configurado.\n")
            return
        while True:
            print("\n" + "=" * 40)
            print("   GERENCIAR ESTOQUE - PRODUTOS")
            print("=" * 40)
            print("1 - Listar produtos")
            print("2 - Adicionar produto")
            print("3 - Atualizar produto")
            print("4 - Deletar produto")
            print("5 - Registrar compra (aumentar estoque)")
            print("0 - Voltar")
            opc = input("Escolha uma opção: ").strip()
            if opc == "1":
                self.crud.listar_produtos()
            elif opc == "2":
                self.crud.criar_produto()
            elif opc == "3":
                self.crud.atualizar_produto()
            elif opc == "4":
                self.crud.deletar_produto()
            elif opc == "5":
                self.crud.comprar_produto()
            elif opc == "0":
                break
            else:
                print("Opção inválida.")
