# Python Beginner — Controle Financeiro

Sistema de controle financeiro via linha de comando (CLI), desenvolvido em Python
com o objetivo de praticar conceitos de programação e arquitetura em camadas.

## Funcionalidades

- Adicionar transações (entradas e saídas)
- Listar transações cadastradas
- Atualizar transações existentes
- Deletar transações (movendo-as para uma lixeira)
- Recuperar transações deletadas
- Calcular e exibir o saldo atual

## Estrutura do projeto

```
.
├── adapters/
│   └── console/            # Interface de linha de comando (menu e ações)
│       ├── adicionar_transacao.py
│       ├── atualizar_transacao.py
│       ├── calcular_saldo.py
│       ├── controle_transacoes.py
│       ├── deletar_transacao.py
│       ├── formatacao.py
│       ├── listar_transacao.py
│       ├── opcoes.py
│       └── validacoes.py
├── domain/                 # Regras de negócio e entidade de domínio
│   ├── transacao_entidade.py
│   └── validacoes.py
├── tests/                  # Testes automatizados (pytest)
├── main.py                 # Ponto de entrada da aplicação
├── pytest.ini              # Configuração do pytest
└── requirements-dev.txt    # Dependências de desenvolvimento
```

## Requisitos

- Python 3.10 ou superior (o projeto utiliza `match`/`case`)

## Instalação

```bash
git clone https://github.com/Gui-Kol/python-beginner.git
cd python-beginner
```

Opcionalmente, crie um ambiente virtual:

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/macOS
source .venv/bin/activate
```

Instale as dependências de desenvolvimento:

```bash
pip install -r requirements-dev.txt
```

## Como executar

```bash
python main.py
```

O menu interativo será exibido:

```
1. Adicionar transação
2. Listar transações
3. Atualizar transação
4. Deletar transação
5. Ver saldo atual
6. Recuperar transação deletada
0. Sair
```

## Regras de negócio

- A data deve estar no formato `dd/mm/aaaa`.
- O valor deve ser um número maior que zero.
- O tipo deve ser `Entrada` ou `Saida`.
- Os dados são armazenados apenas em memória, ou seja, são perdidos ao encerrar o programa.

## Testes

```bash
pytest
```

A configuração em `pytest.ini` já define o diretório de testes (`tests/`) e o
caminho de importação do projeto.

## Tecnologias

- Python 3
- pytest
