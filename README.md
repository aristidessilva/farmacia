# 💊 Sistema de Farmácia — Backend (estudo)

Backend completo de farmácia usando **Python + MySQL + FastAPI**.

---

## 📁 Estrutura do projeto

```
farmacia/
├── db/
│   ├── __init__.py
│   ├── connection.py        # Conexão com MySQL
│   └── schema.sql           # Criação das tabelas + seed
├── models/
│   ├── __init__.py
│   └── schemas.py           # Modelos Pydantic (validação)
├── repositories/
│   ├── __init__.py
│   ├── produto_repo.py      # CRUD de produtos (SQL puro)
│   ├── cliente_repo.py      # CRUD de clientes
│   ├── venda_repo.py        # CRUD de vendas
│   └── funcionario_repo.py  # CRUD de funcionários
├── services/
│   ├── __init__.py
│   ├── produto_service.py   # Regras de negócio — produtos
│   ├── venda_service.py     # Regras de negócio — vendas
│   └── funcionario_service.py
├── api/
│   ├── __init__.py
│   └── routes.py            # Endpoints REST (FastAPI)
├── main.py                  # Ponto de entrada
├── requirements.txt
└── .env.example
```

---

## 🚀 Como rodar

### 1. Clone e entre na pasta
```bash
cd farmacia
```

### 2. Crie o ambiente virtual
```bash
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows
```

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

### 4. Configure o banco
```bash
cp .env.example .env
# Edite o .env com seu usuário e senha do MySQL
```

### 5. Crie as tabelas no MySQL
```bash
mysql -u root -p < db/schema.sql
```

### 6. Suba a API
```bash
uvicorn main:app --reload
```

Acesse a documentação interativa: **http://localhost:8000/docs**

---

## 🗄️ Banco de dados — Tabelas

| Tabela        | Descrição                                   |
|---------------|---------------------------------------------|
| `categoria`   | Categorias de produto (Analgésico, etc.)    |
| `fornecedor`  | Fornecedores / distribuidoras               |
| `produto`     | Produtos com preço, estoque, validade       |
| `cliente`     | Cadastro de clientes                        |
| `funcionario` | Funcionários com cargo e login              |
| `venda`       | Cabeçalho da venda                          |
| `item_venda`  | Itens de cada venda                         |
| `compra`      | Reposição de estoque                        |
| `item_compra` | Itens de cada compra                        |

---

## 🔌 Endpoints principais

### Produtos
| Método | Rota                   | Descrição                      |
|--------|------------------------|--------------------------------|
| GET    | `/produtos/`           | Lista todos os produtos        |
| GET    | `/produtos/{id}`       | Busca produto por ID           |
| GET    | `/produtos/buscar?nome=` | Busca por nome               |
| POST   | `/produtos/`           | Cria produto                   |
| PATCH  | `/produtos/{id}`       | Atualiza campos do produto     |
| DELETE | `/produtos/{id}`       | Desativa produto               |

### Vendas
| Método | Rota                        | Descrição                    |
|--------|-----------------------------|------------------------------|
| POST   | `/vendas/`                  | Cria venda (valida estoque)  |
| GET    | `/vendas/{id}`              | Busca venda com itens        |
| DELETE | `/vendas/{id}/cancelar`     | Cancela e reverte estoque    |
| GET    | `/vendas/relatorio?data_inicio=&data_fim=` | Relatório |

### Estoque
| Método | Rota               | Descrição                             |
|--------|--------------------|---------------------------------------|
| GET    | `/estoque/alertas` | Produtos com estoque abaixo do mínimo |

---

## 💡 Conceitos abordados

- **Arquitetura em camadas**: `routes → services → repositories → db`
- **Validação com Pydantic**: tipos, CPF, CNPJ, preços
- **SQL puro**: sem ORM, escrita manual das queries
- **Regras de negócio**: controle de estoque, desconto, cancelamento
- **Variáveis de ambiente**: `.env` com `python-dotenv`
- **Hash de senha**: SHA-256 (use bcrypt em produção)
- **Documentação automática**: Swagger UI via FastAPI
