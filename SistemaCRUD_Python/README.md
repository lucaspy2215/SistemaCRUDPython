# Sistema CRUD — Python

Conversão do projeto Java [SistemaCRUD](https://github.com/lucaspy2215/SistemaCRUD) para Python.

## Estrutura do Projeto

```
SistemaCRUD_Python/
├── main.py                          # Ponto de entrada (equivalente ao Main.java)
├── requirements.txt
├── schema.sql                       # Script para criar o banco de dados
└── agenda/
    ├── model/
    │   └── contato.py               # Modelo Contato (equivalente a Contato.java)
    ├── dao/
    │   └── contato_dao.py           # CRUD (equivalente a ContatoDAO.java)
    └── factory/
        └── connection_factory.py    # Conexão MySQL (equivalente a ConnectionFactory.java)
```

## Equivalência Java → Python

| Java                       | Python                         |
|----------------------------|--------------------------------|
| `Contato.java`             | `agenda/model/contato.py`      |
| `ContatoDAO.java`          | `agenda/dao/contato_dao.py`    |
| `ConnectionFactory.java`   | `agenda/factory/connection_factory.py` |
| `Main.java`                | `main.py`                      |
| `mysql-connector-j`        | `mysql-connector-python`       |
| `PreparedStatement`        | `cursor.execute(sql, params)`  |
| Getters/Setters            | `@property` / `@x.setter`     |

## Como usar

### 1. Instalar dependências
```bash
pip install -r requirements.txt
```

### 2. Criar o banco de dados
```bash
mysql -u root -p < schema.sql
```

### 3. Configurar a conexão
Edite `agenda/factory/connection_factory.py` e ajuste:
```python
USERNAME = "root"
PASSWORD = "sua_senha"
HOST     = "localhost"
PORT     = 3306
DATABASE = "agenda"
```

### 4. Executar
```bash
python main.py
```

## Operações CRUD

```python
from agenda.dao.contato_dao import ContatoDAO
from agenda.model.contato import Contato
from datetime import date

dao = ContatoDAO()

# CREATE
dao.save(Contato(nome="Lucas", idade=24, data_cadastro=date.today()))

# READ
for c in dao.get_contatos():
    print(c.nome)

# UPDATE
dao.update(Contato(id=1, nome="Lucas Rocha", idade=25, data_cadastro=date.today()))

# DELETE
dao.delete_by_id(1)
```
