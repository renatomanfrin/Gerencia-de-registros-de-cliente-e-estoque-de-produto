"""
Sistema CRUD - Registro de Clientes de Salão de Cabelo
Armazena os dados em um arquivo CSV (clientes.csv)

Campos registrados:
- id          : identificador único do registro
- nome        : nome do cliente
- telefone    : telefone do cliente (opcional)
- data        : data do serviço (formato dd/mm/aaaa)
- servico     : nome do serviço (ex: Corte, Coloração, Escova)
- descricao   : descrição detalhada do serviço realizado
- valor       : valor gasto (em R$)
"""

import csv
import os
from datetime import datetime

ARQUIVO_CSV = "clientes.csv"
CAMPOS = ["id", "nome", "telefone", "data", "servico", "descricao", "valor"]


def inicializar_arquivo():
    """Cria o CSV com o cabeçalho se ele ainda não existir."""
    if not os.path.exists(ARQUIVO_CSV):
        with open(ARQUIVO_CSV, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=CAMPOS)
            writer.writeheader()


def ler_todos_registros():
    """Lê todos os registros do CSV e retorna como lista de dicionários."""
    inicializar_arquivo()
    with open(ARQUIVO_CSV, mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader)


def salvar_todos_registros(registros):
    """Sobrescreve o CSV inteiro com a lista de registros fornecida."""
    with open(ARQUIVO_CSV, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CAMPOS)
        writer.writeheader()
        writer.writerows(registros)


def proximo_id(registros):
    """Calcula o próximo ID disponível."""
    if not registros:
        return 1
    return max(int(r["id"]) for r in registros) + 1


# ---------------------- CREATE ----------------------
def criar_registro():
    registros = ler_todos_registros()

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

    novo_registro = {
        "id": str(proximo_id(registros)),
        "nome": nome,
        "telefone": telefone,
        "data": data,
        "servico": servico,
        "descricao": descricao,
        "valor": f"{valor:.2f}",
    }

    registros.append(novo_registro)
    salvar_todos_registros(registros)
    print(f"\n✅ Registro criado com sucesso! (ID {novo_registro['id']})\n")


# ---------------------- READ ----------------------
def exibir_registro(r):
    print("-" * 50)
    print(f"ID........: {r['id']}")
    print(f"Cliente...: {r['nome']}")
    print(f"Telefone..: {r['telefone']}")
    print(f"Data......: {r['data']}")
    print(f"Serviço...: {r['servico']}")
    print(f"Descrição.: {r['descricao']}")
    print(f"Valor.....: R$ {r['valor']}")


def listar_registros():
    registros = ler_todos_registros()
    if not registros:
        print("\nNenhum registro encontrado.\n")
        return

    print(f"\n=== TODOS OS REGISTROS ({len(registros)}) ===")
    total = 0.0
    for r in registros:
        exibir_registro(r)
        total += float(r["valor"])
    print("-" * 50)
    print(f"TOTAL GERAL: R$ {total:.2f}\n")


def buscar_por_cliente():
    nome_busca = input("Digite o nome (ou parte) do cliente: ").strip().lower()
    registros = ler_todos_registros()
    encontrados = [r for r in registros if nome_busca in r["nome"].lower()]

    if not encontrados:
        print("\nNenhum registro encontrado para esse cliente.\n")
        return

    print(f"\n=== REGISTROS DE '{nome_busca}' ({len(encontrados)}) ===")
    total = 0.0
    for r in encontrados:
        exibir_registro(r)
        total += float(r["valor"])
    print("-" * 50)
    print(f"TOTAL GASTO POR ESSE CLIENTE: R$ {total:.2f}\n")


# ---------------------- UPDATE ----------------------
def atualizar_registro():
    registros = ler_todos_registros()
    id_busca = input("Digite o ID do registro que deseja atualizar: ").strip()

    for r in registros:
        if r["id"] == id_busca:
            print("\nRegistro atual:")
            exibir_registro(r)
            print("\nDigite os novos valores (deixe vazio para manter o atual):\n")

            novo_nome = input(f"Nome [{r['nome']}]: ").strip()
            novo_telefone = input(f"Telefone [{r['telefone']}]: ").strip()
            nova_data = input(f"Data [{r['data']}]: ").strip()
            novo_servico = input(f"Serviço [{r['servico']}]: ").strip()
            nova_descricao = input(f"Descrição [{r['descricao']}]: ").strip()
            novo_valor = input(f"Valor [{r['valor']}]: ").strip().replace(",", ".")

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

            salvar_todos_registros(registros)
            print("\n✅ Registro atualizado com sucesso!\n")
            return

    print("\n❌ Nenhum registro encontrado com esse ID.\n")


# ---------------------- DELETE ----------------------
def deletar_registro():
    registros = ler_todos_registros()
    id_busca = input("Digite o ID do registro que deseja deletar: ").strip()

    for r in registros:
        if r["id"] == id_busca:
            exibir_registro(r)
            confirmacao = input("\nConfirma a exclusão? (s/n): ").strip().lower()
            if confirmacao == "s":
                registros.remove(r)
                salvar_todos_registros(registros)
                print("\n🗑️  Registro deletado com sucesso!\n")
            else:
                print("\nExclusão cancelada.\n")
            return

    print("\n❌ Nenhum registro encontrado com esse ID.\n")


# ---------------------- MENU ----------------------
def menu():
    inicializar_arquivo()
    while True:
        print("=" * 50)
        print("   SISTEMA DE REGISTRO - SALÃO DE CABELO")
        print("=" * 50)
        print("1 - Criar novo registro (cliente + serviço)")
        print("2 - Listar todos os registros")
        print("3 - Buscar registros por cliente")
        print("4 - Atualizar um registro")
        print("5 - Deletar um registro")
        print("0 - Sair")
        escolha = input("\nEscolha uma opção: ").strip()

        if escolha == "1":
            criar_registro()
        elif escolha == "2":
            listar_registros()
        elif escolha == "3":
            buscar_por_cliente()
        elif escolha == "4":
            atualizar_registro()
        elif escolha == "5":
            deletar_registro()
        elif escolha == "0":
            print("Saindo... 👋")
            break
        else:
            print("\nOpção inválida. Tente novamente.\n")


if __name__ == "__main__":
    menu()