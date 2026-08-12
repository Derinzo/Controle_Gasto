# Controle de Gastos Pessoais

Aplicação web simples para registrar receitas e gastos do dia a dia, categorizar transações e acompanhar o saldo em tempo real — desenvolvida como projeto de portfólio para transição de carreira para a área de desenvolvimento de software.

## Funcionalidades

- Cadastro de transações (receitas e gastos) com descrição, valor e categoria
- Listagem de todas as transações registradas
- Cálculo automático do saldo (receitas − gastos)
- Contador do total de transações registradas
- Exclusão de transações

## Tecnologias utilizadas

- **Python** — linguagem principal do projeto
- **SQLite** — banco de dados relacional, usado para armazenar categorias e transações
- **Flask** — micro-framework web, responsável pelas rotas e pela interface
- **Jinja2** — motor de templates usado para renderizar o HTML com dados dinâmicos

## Estrutura do projeto

```
controle-gastos/
├── app.py              # Rotas Flask e ligação entre o banco e a interface web
├── database.py         # Funções de acesso ao banco de dados (criação de tabelas, CRUD)
├── templates/
│   └── index.html      # Template principal da aplicação
└── gastos.db            # Banco de dados SQLite (gerado automaticamente)
```

## Como executar o projeto localmente

1. Clone o repositório:
   ```
   git clone <url-do-repositorio>
   cd controle-gastos
   ```

2. Instale o Flask:
   ```
   pip install flask
   ```

3. Execute a aplicação:
   ```
   python app.py
   ```

4. Acesse no navegador:
   ```
   http://localhost:5000
   ```

O banco de dados (`gastos.db`) e as tabelas são criados automaticamente na primeira execução.

## O que aprendi construindo este projeto

- Modelagem de banco de dados relacional (tabelas, chaves primárias e estrangeiras)
- Consultas SQL (`SELECT`, `INSERT`, `DELETE`, `SUM`, `COUNT`, `JOIN`)
- Integração entre Python e SQLite usando a biblioteca `sqlite3`
- Criação de uma aplicação web com Flask (rotas, formulários, templates Jinja2)
- Fluxo básico de requisições HTTP (GET e POST)

## Próximos passos

- Estilização com CSS
- Deploy em ambiente de produção
- Filtro de transações por categoria e por período
