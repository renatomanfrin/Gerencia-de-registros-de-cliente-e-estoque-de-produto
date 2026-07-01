"""
Módulo de autenticação para acesso ao relatório de pagamentos.
"""

from secrets import USUARIO_ADMIN, SENHA_ADMIN


class Autenticacao:
    """Gerencia autenticação do sistema."""
    
    # Credenciais importadas de secrets.py
    USUARIO_ADMIN = USUARIO_ADMIN
    SENHA_ADMIN = SENHA_ADMIN 
    
    acesso_financeiro = False
    
    @staticmethod
    def validar_acesso():
        """Valida as credenciais do usuário para acessar o relatório."""
        if Autenticacao.acesso_financeiro:
            return True
        
        print("\n" + "=" * 50)
        print("   ACESSO RESTRITO - RELATÓRIO DE PAGAMENTOS")
        print("=" * 50)
        usuario = input("Usuário: ").strip()
        senha = input("Senha: ").strip()
        
        if usuario == "" and senha == "":
            print("\n❌ Credenciais não reconhecidas. Retornando ao modo normal.\n")
            return False
        
        if usuario == Autenticacao.USUARIO_ADMIN and senha == Autenticacao.SENHA_ADMIN:
            Autenticacao.acesso_financeiro = True
            print("\n✅ Acesso financeiro habilitado!\n")
            return True
        
        print("\n❌ Credenciais não reconhecidas. Retornando ao modo normal.\n")
        return False
