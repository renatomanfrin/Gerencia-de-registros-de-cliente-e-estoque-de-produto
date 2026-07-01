"""
Módulo de gerenciamento do banco de dados (CSV).
"""

import csv
import os
from src.models import CAMPOS, PRODUTO_CAMPOS


class Database:
    """Gerencia leitura e escrita no arquivo CSV."""
    
    def __init__(self, arquivo_csv):
        self.arquivo_csv = arquivo_csv
        self.inicializar_arquivo()
    
    def inicializar_arquivo(self):
        """Cria o CSV com o cabeçalho se ele ainda não existir."""
        if not os.path.exists(self.arquivo_csv):
            with open(self.arquivo_csv, mode="w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=CAMPOS)
                writer.writeheader()
    
    def ler_todos(self):
        """Lê todos os registros e retorna como lista de dicionários."""
        with open(self.arquivo_csv, mode="r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            return list(reader)
    
    def salvar_todos(self, registros):
        """Sobrescreve o CSV inteiro com a lista de registros."""
        with open(self.arquivo_csv, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=CAMPOS)
            writer.writeheader()
            writer.writerows(registros)


class ProductDatabase:
    """Gerencia arquivo CSV de produtos/estoque com campos próprios."""

    def __init__(self, arquivo_csv):
        self.arquivo_csv = arquivo_csv
        self.inicializar_arquivo()

    def inicializar_arquivo(self):
        if not os.path.exists(self.arquivo_csv):
            with open(self.arquivo_csv, mode="w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=PRODUTO_CAMPOS)
                writer.writeheader()

    def ler_todos(self):
        with open(self.arquivo_csv, mode="r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            return list(reader)

    def salvar_todos(self, registros):
        with open(self.arquivo_csv, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=PRODUTO_CAMPOS)
            writer.writeheader()
            writer.writerows(registros)
