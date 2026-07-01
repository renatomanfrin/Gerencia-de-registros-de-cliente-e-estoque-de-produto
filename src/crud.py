"""
Operações CRUD (Create, Read, Update, Delete).
"""

from datetime import datetime
import json
from src.models import FORMAS_PAGAMENTO, NOMES_PRODUTO


class CRUD:
    """Gerencia operações CRUD no banco de dados."""
    
    def __init__(self, database, product_db=None):
        self.db = database
        self.product_db = product_db
    
    def proximo_id(self, registros):
        """Calcula o próximo ID disponível."""
        if not registros:
            return 1
        return max(int(r["id"]) for r in registros) + 1
    
    # ---------------------- CREATE ----------------------
    def criar_registro(self):
        """Cria um novo registro de cliente."""
        registros = self.db.ler_todos()
        
        nome = input("Nome do cliente: ").strip()
        telefone = input("Telefone (opcional): ").strip()
        data = input("Data do serviço (dd/mm/aaaa) [Enter = hoje]: ").strip()
        if not data:
            data = datetime.now().strftime("%d/%m/%Y")
        servico = input("Serviço realizado (ex: Corte, Coloração): ").strip()
        descricao = input("Descrição do serviço: ").strip()
        
        while True:
            valor_str = input("Valor gasto (R$): ").strip().replace(",", ".")
            try:
                valor = float(valor_str)
                break
            except ValueError:
                print("Valor inválido. Digite apenas números (ex: 50.00).")
        
        # Solicita forma de pagamento
        print("\nFormas de pagamento disponíveis:")
        for i, forma in enumerate(FORMAS_PAGAMENTO, 1):
            print(f"{i} - {forma}")
        
        while True:
            opcao = input("Escolha a forma de pagamento: ").strip()
            if opcao.isdigit() and 1 <= int(opcao) <= len(FORMAS_PAGAMENTO):
                forma_pagamento = FORMAS_PAGAMENTO[int(opcao) - 1]
                break
            else:
                print(f"Opção inválida. Digite um número de 1 a {len(FORMAS_PAGAMENTO)}.")
        
        novo_registro = {
            "id": str(self.proximo_id(registros)),
            "nome": nome,
            "telefone": telefone,
            "data": data,
            "servico": servico,
            "descricao": descricao,
            "valor": f"{valor:.2f}",
            "forma_pagamento": forma_pagamento,
        }
        # Pergunta sobre produtos usados no serviço e decrementa estoque se aplicável
        if self.product_db:
            produtos = self.product_db.ler_todos()
            usados = []
            resp = input("\nDeseja informar produtos usados neste serviço? (s/n): ").strip().lower()
            if resp == "s":
                if not produtos:
                    print("\nNenhum produto cadastrado. Cadastre produtos no estoque primeiro.\n")
                else:
                    # mostrar lista resumida
                    print("\nProdutos disponíveis:")
                    for p in produtos:
                        print(f"{p['id']} - {p['nome']} (Qtd: {p.get('quantidade','0')})")
                    while True:
                        pid = input("Digite o ID do produto usado (ou Enter para terminar): ").strip()
                        if not pid:
                            break
                        encontrado = None
                        for p in produtos:
                            if p["id"] == pid:
                                encontrado = p
                                break
                        if not encontrado:
                            print("ID não encontrado. Tente novamente.")
                            continue
                        q_str = input(f"Quantidade usada de {encontrado['nome']}: ").strip()
                        try:
                            q = int(q_str)
                        except ValueError:
                            print("Quantidade inválida.")
                            continue
                        atual = int(encontrado.get("quantidade", "0")) if encontrado.get("quantidade") else 0
                        if q > atual:
                            print(f"Estoque insuficiente (tem {atual}). Digite uma quantidade menor ou cadastre compra.")
                            continue
                        # decrementar
                        encontrado["quantidade"] = str(atual - q)
                        usados.append({"id": encontrado["id"], "nome": encontrado["nome"], "quantidade": str(q)})
                    if usados:
                        # grava alterações no arquivo de produtos
                        self.product_db.salvar_todos(produtos)
                        # serializa a lista de produtos usados para armazenar no CSV
                        novo_registro["produtos_usados"] = json.dumps(usados, ensure_ascii=False)

        registros.append(novo_registro)
        self.db.salvar_todos(registros)
        print(f"\n✅ Registro criado com sucesso! (ID {novo_registro['id']})\n")

    # ---------------------- PRODUTOS / ESTOQUE ----------------------
    def exibir_produto(self, p):
        print("-" * 50)
        for key, label in NOMES_PRODUTO.items():
            print(f"{label:.<20}: {p.get(key, '')}")

    def listar_produtos(self):
        if not self.product_db:
            print("\n❌ Banco de produtos não configurado.\n")
            return
        produtos = self.product_db.ler_todos()
        if not produtos:
            print("\nNenhum produto cadastrado.\n")
            return
        print(f"\n=== PRODUTOS ({len(produtos)}) ===")
        for p in produtos:
            self.exibir_produto(p)
        print()

    def criar_produto(self):
        if not self.product_db:
            print("\n❌ Banco de produtos não configurado.\n")
            return
        produtos = self.product_db.ler_todos()
        nome = input("Nome do produto: ").strip()
        while True:
            preco_str = input("Preço unitário (R$): ").strip().replace(",", ".")
            try:
                preco = float(preco_str)
                break
            except ValueError:
                print("Preço inválido.")
        while True:
            qtd_str = input("Quantidade inicial: ").strip()
            if qtd_str.isdigit():
                qtd = int(qtd_str)
                break
            else:
                print("Quantidade inválida. Digite um número inteiro.")
        novo = {
            "id": str(self.proximo_id(produtos)),
            "nome": nome,
            "preco": f"{preco:.2f}",
            "quantidade": str(qtd)
        }
        produtos.append(novo)
        self.product_db.salvar_todos(produtos)
        print(f"\n✅ Produto criado (ID {novo['id']}).\n")

    def atualizar_produto(self):
        if not self.product_db:
            print("\n❌ Banco de produtos não configurado.\n")
            return
        produtos = self.product_db.ler_todos()
        pid = input("Digite o ID do produto a atualizar: ").strip()
        for p in produtos:
            if p["id"] == pid:
                print("\nProduto atual:")
                self.exibir_produto(p)
                novo_nome = input(f"Nome [{p['nome']}]: ").strip()
                novo_preco = input(f"Preço [{p.get('preco','')}]: ").strip().replace(",", ".")
                nova_qtd = input(f"Quantidade [{p.get('quantidade','0')}]: ").strip()
                if novo_nome:
                    p['nome'] = novo_nome
                if novo_preco:
                    try:
                        p['preco'] = f"{float(novo_preco):.2f}"
                    except ValueError:
                        print("Preço inválido, mantendo o anterior.")
                if nova_qtd:
                    if nova_qtd.isdigit():
                        p['quantidade'] = nova_qtd
                    else:
                        print("Quantidade inválida, mantendo a anterior.")
                self.product_db.salvar_todos(produtos)
                print("\n✅ Produto atualizado.\n")
                return
        print("\n❌ Produto não encontrado.\n")

    def deletar_produto(self):
        if not self.product_db:
            print("\n❌ Banco de produtos não configurado.\n")
            return
        produtos = self.product_db.ler_todos()
        pid = input("Digite o ID do produto a deletar: ").strip()
        for p in produtos:
            if p['id'] == pid:
                self.exibir_produto(p)
                conf = input("Confirma exclusão? (s/n): ").strip().lower()
                if conf == 's':
                    produtos.remove(p)
                    self.product_db.salvar_todos(produtos)
                    print("\n🗑️ Produto deletado.\n")
                else:
                    print("\nExclusão cancelada.\n")
                return
        print("\n❌ Produto não encontrado.\n")

    def comprar_produto(self):
        """Registra compra (aumenta estoque)."""
        if not self.product_db:
            print("\n❌ Banco de produtos não configurado.\n")
            return
        produtos = self.product_db.ler_todos()
        if not produtos:
            print("\nNenhum produto cadastrado.\n")
            return
        print("\nProdutos:")
        for p in produtos:
            print(f"{p['id']} - {p['nome']} (Qtd: {p.get('quantidade','0')})")
        pid = input("Digite o ID do produto que comprou: ").strip()
        for p in produtos:
            if p['id'] == pid:
                qtd_str = input("Quantidade comprada: ").strip()
                if not qtd_str.isdigit():
                    print("Quantidade inválida.")
                    return
                adicionada = int(qtd_str)
                atual = int(p.get('quantidade','0')) if p.get('quantidade') else 0
                p['quantidade'] = str(atual + adicionada)
                self.product_db.salvar_todos(produtos)
                print("\n✅ Estoque atualizado.\n")
                return
        print("\n❌ Produto não encontrado.\n")
    
    # ---------------------- READ ----------------------
    def exibir_registro(self, r):
        """Exibe um registro formatado."""
        print("-" * 50)
        print(f"ID........: {r['id']}")
        print(f"Cliente...: {r['nome']}")
        print(f"Telefone..: {r['telefone']}")
        print(f"Data......: {r['data']}")
        print(f"Serviço...: {r['servico']}")
        print(f"Descrição.: {r['descricao']}")
        print(f"Valor.....: R$ {r['valor']}")
        print(f"Pagamento.: {r.get('forma_pagamento', 'Não informado')}")
        # Exibe produtos usados, se houver
        pu = r.get('produtos_usados')
        if pu:
            try:
                usados = json.loads(pu)
            except Exception:
                usados = None
            if usados:
                print("Produtos usados:")
                for u in usados:
                    print(f" - {u.get('nome','?')} x{u.get('quantidade','?')}")
    
    def listar_registros(self):
        """Lista todos os registros com total."""
        registros = self.db.ler_todos()
        if not registros:
            print("\nNenhum registro encontrado.\n")
            return
        
        print(f"\n=== TODOS OS REGISTROS ({len(registros)}) ===")
        total = 0.0
        for r in registros:
            self.exibir_registro(r)
            total += float(r["valor"])
        print("-" * 50)
        print(f"TOTAL GERAL: R$ {total:.2f}\n")
    
    def buscar_por_cliente(self):
        """Busca registros por nome do cliente."""
        nome_busca = input("Digite o nome (ou parte) do cliente: ").strip().lower()
        registros = self.db.ler_todos()
        encontrados = [r for r in registros if nome_busca in r["nome"].lower()]
        
        if not encontrados:
            print("\nNenhum registro encontrado para esse cliente.\n")
            return
        
        print(f"\n=== REGISTROS DE '{nome_busca}' ({len(encontrados)}) ===")
        total = 0.0
        for r in encontrados:
            self.exibir_registro(r)
            total += float(r["valor"])
        print("-" * 50)
        print(f"TOTAL GASTO POR ESSE CLIENTE: R$ {total:.2f}\n")
    
    # ---------------------- UPDATE ----------------------
    def atualizar_registro(self):
        """Atualiza um registro existente."""
        registros = self.db.ler_todos()
        id_busca = input("Digite o ID do registro que deseja atualizar: ").strip()
        
        for r in registros:
            if r["id"] == id_busca:
                print("\nRegistro atual:")
                self.exibir_registro(r)
                print("\nDigite os novos valores (deixe vazio para manter o atual):\n")
                
                novo_nome = input(f"Nome [{r['nome']}]: ").strip()
                novo_telefone = input(f"Telefone [{r['telefone']}]: ").strip()
                nova_data = input(f"Data [{r['data']}]: ").strip()
                novo_servico = input(f"Serviço [{r['servico']}]: ").strip()
                nova_descricao = input(f"Descrição [{r['descricao']}]: ").strip()
                novo_valor = input(f"Valor [{r['valor']}]: ").strip().replace(",", ".")
                
                print(f"\nForma de pagamento atual: {r.get('forma_pagamento', 'Não informado')}")
                print("Deixe vazio para manter a atual, ou escolha uma nova:")
                print("1 - Pix\n2 - Cartão\n3 - Dinheiro\n4 - Link de Pagamento")
                nova_forma = input("Forma de pagamento: ").strip()
                
                if novo_nome:
                    r["nome"] = novo_nome
                if novo_telefone:
                    r["telefone"] = novo_telefone
                if nova_data:
                    r["data"] = nova_data
                if novo_servico:
                    r["servico"] = novo_servico
                if nova_descricao:
                    r["descricao"] = nova_descricao
                if novo_valor:
                    try:
                        r["valor"] = f"{float(novo_valor):.2f}"
                    except ValueError:
                        print("Valor inválido, mantendo o valor anterior.")
                if nova_forma.isdigit() and 1 <= int(nova_forma) <= len(FORMAS_PAGAMENTO):
                    r["forma_pagamento"] = FORMAS_PAGAMENTO[int(nova_forma) - 1]
                # Permite atualizar produtos usados, se desejar
                if self.product_db:
                    pu = r.get('produtos_usados')
                    atuais = []
                    if pu:
                        try:
                            atuais = json.loads(pu)
                        except Exception:
                            atuais = []
                    if atuais:
                        print("\nProdutos usados atualmente:")
                        for u in atuais:
                            print(f" - {u.get('nome','?')} x{u.get('quantidade','?')}")
                    editar = input("\nDeseja editar os produtos usados neste registro? (s/n): ").strip().lower()
                    if editar == 's':
                        produtos = self.product_db.ler_todos()
                        # Restaurar o estoque antes de alterar (repor quantidades anteriores)
                        for u in atuais:
                            for p in produtos:
                                if p.get('id') == u.get('id'):
                                    try:
                                        atual_q = int(p.get('quantidade','0') or 0)
                                        repor = int(u.get('quantidade','0') or 0)
                                        p['quantidade'] = str(atual_q + repor)
                                    except Exception:
                                        pass
                                    break

                        novos = []
                        if not produtos:
                            print("\nNenhum produto cadastrado. Cadastre produtos no estoque primeiro.\n")
                        else:
                            print("\nProdutos disponíveis:")
                            for p in produtos:
                                print(f"{p['id']} - {p['nome']} (Qtd: {p.get('quantidade','0')})")
                            while True:
                                pid = input("Digite o ID do produto usado (ou Enter para terminar): ").strip()
                                if not pid:
                                    break
                                encontrado = None
                                for p in produtos:
                                    if p["id"] == pid:
                                        encontrado = p
                                        break
                                if not encontrado:
                                    print("ID não encontrado. Tente novamente.")
                                    continue
                                q_str = input(f"Quantidade usada de {encontrado['nome']}: ").strip()
                                try:
                                    q = int(q_str)
                                except ValueError:
                                    print("Quantidade inválida.")
                                    continue
                                atual = int(encontrado.get("quantidade", "0")) if encontrado.get("quantidade") else 0
                                if q > atual:
                                    print(f"Estoque insuficiente (tem {atual}). Digite uma quantidade menor ou cadastre compra.")
                                    continue
                                # decrementar
                                encontrado["quantidade"] = str(atual - q)
                                novos.append({"id": encontrado["id"], "nome": encontrado["nome"], "quantidade": str(q)})

                        # Salva alterações no estoque e no registro
                        try:
                            self.product_db.salvar_todos(produtos)
                        except Exception:
                            pass
                        if novos:
                            r['produtos_usados'] = json.dumps(novos, ensure_ascii=False)
                        else:
                            r['produtos_usados'] = ''
                
                self.db.salvar_todos(registros)
                print("\n✅ Registro atualizado com sucesso!\n")
                return
        
        print("\n❌ Nenhum registro encontrado com esse ID.\n")
    
    # ---------------------- RELATÓRIOS ----------------------
    def relatorio_pagamento(self):
        """Gera relatório de totais por forma de pagamento."""
        registros = self.db.ler_todos()
        
        if not registros:
            print("\nNenhum registro encontrado.\n")
            return
        
        # Agrupa totais por forma de pagamento
        totais = {}
        for r in registros:
            forma = r.get('forma_pagamento', 'Não informado')
            valor = float(r['valor'])
            if forma not in totais:
                totais[forma] = 0.0
            totais[forma] += valor
        
        # Exibe relatório
        print("\n" + "=" * 60)
        print("   RELATÓRIO DE PAGAMENTOS POR FORMA")
        print("=" * 60)
        
        total_geral = 0.0
        for forma in FORMAS_PAGAMENTO:
            if forma in totais:
                valor = totais[forma]
                total_geral += valor
                percentual = (valor / sum(totais.values())) * 100
                print(f"\n{forma:.<30} R$ {valor:>10.2f}  ({percentual:>5.1f}%)")
        
        # Se houver registros sem forma de pagamento definida
        if 'Não informado' in totais:
            valor = totais['Não informado']
            total_geral += valor
            percentual = (valor / sum(totais.values())) * 100
            print(f"\n{'Não informado':.<30} R$ {valor:>10.2f}  ({percentual:>5.1f}%)")
        
        print("\n" + "=" * 60)
        print(f"{'TOTAL GERAL':.<30} R$ {total_geral:>10.2f}")
        print("=" * 60 + "\n")
    
    # ---------------------- DELETE ----------------------
    def deletar_registro(self):
        """Deleta um registro existente."""
        registros = self.db.ler_todos()
        id_busca = input("Digite o ID do registro que deseja deletar: ").strip()
        
        for r in registros:
            if r["id"] == id_busca:
                self.exibir_registro(r)
                confirmacao = input("\nConfirma a exclusão? (s/n): ").strip().lower()
                if confirmacao == "s":
                    registros.remove(r)
                    self.db.salvar_todos(registros)
                    print("\n🗑️  Registro deletado com sucesso!\n")
                else:
                    print("\nExclusão cancelada.\n")
                return
        
        print("\n❌ Nenhum registro encontrado com esse ID.\n")
