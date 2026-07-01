# Sistema de Gerenciamento - Salão de Cabelo

Sistema CRUD para registro e gerenciamento de clientes, serviços e estoque de produtos.

## 📁 Estrutura do Projeto

```
Gerencia/
├── main.py                  # Arquivo principal de execução
├── config.py                # Configurações do sistema (caminhos, encoding, debug)
├── README.md                # Este arquivo
├── secrets.py               # Credenciais locais (NÃO versionar)
│
├── src/                     # Código-fonte modularizado
│   ├── auth.py              # Autenticação para relatórios financeiros
│   ├── models.py            # Definições de modelos e constantes
│   ├── database.py          # Gerenciamento dos CSVs (clientes e produtos)
│   ├── crud.py              # Operações CRUD e controle de estoque
│   └── ui.py                # Interface com o usuário (Menu)
│
├── database/                # Dados do sistema
│   ├── clientes.csv         # Registros de serviços/atendimentos
│   └── produtos.csv         # Estoque de produtos
│
└── logs/                    # Logs de execução (futuro)
```

## 🚀 Como Usar

### Executar o programa:

```bash
python main.py
```

Observação: as credenciais de administrador utilizadas para liberar relatórios estão em `secrets.py`. Não versione esse arquivo em repositórios públicos.

## 📋 Funcionalidades

- **Criar**: Adicionar novo registro de cliente e serviço
- **Listar**: Visualizar todos os registros com total geral
- **Buscar**: Pesquisar registros por nome do cliente
- **Atualizar**: Modificar dados de um registro existente
- **Deletar**: Remover um registro com confirmação
- **Estoque/Produtos**: Cadastrar produtos, ajustar estoque e registrar compras
- **Relatórios**: Relatório de pagamentos por forma (acesso restrito)

## 📝 Campos do Registro

| Campo | Descrição | Obrigatório |
|-------|-----------|------------|
| ID | Identificador único | Automático |
| Nome | Nome do cliente | ✅ |
| Telefone | Telefone do cliente | ❌ |
| Data | Data do serviço (dd/mm/aaaa) | ✅ |
| Serviço | Tipo de serviço | ✅ |
| Descrição | Detalhes do serviço | ✅ |
| Valor | Valor gasto (R$) | ✅ |
| Forma de Pagamento | Pix/Cartão/Dinheiro/Link | ✅ (recomendado) |
| Produtos Usados | Lista serializada de produtos consumidos | ❌ |

> Nota: `produtos_usados` é armazenado como JSON no CSV quando aplicável.

## 🔧 Requisitos

- Python 3.7+
- Nenhuma dependência externa (apenas biblioteca padrão)

## 📚 Módulos Principais

- `src/models.py`: Campos e rótulos (`CAMPOS`, `PRODUTO_CAMPOS`, `FORMAS_PAGAMENTO`)
- `src/database.py`: `Database` para `clientes.csv` e `ProductDatabase` para `produtos.csv`
- `src/crud.py`: `CRUD` com criação/edição/remoção de registros e gestão de estoque
- `src/ui.py`: `Menu` com navegação e submenu de estoque
- `src/auth.py`: `Autenticacao` para liberar acesso a relatórios (usa `secrets.py`)
- `config.py`: caminhos e configurações (ex.: `CAMINHO_DB`, `CAMINHO_PRODUTOS`)

## 🎯 Benefícios da Estrutura

✅ **Modularização**: Código separado por responsabilidade  
✅ **Manutenibilidade**: Mais fácil encontrar e corrigir bugs  
✅ **Escalabilidade**: Preparado para futuras expansões  
✅ **Testabilidade**: Cada módulo pode ser testado isoladamente  

## 🌟 Possíveis Melhorias Futuras

- Migrar para banco relacional (SQLite/PostgreSQL)
- Interface gráfica (Tkinter/PyQt)
- Logs de operações e backup automático
- Testes automatizados e CI

---
**Desenvolvido por Renato M. B.**
