# Prompt Manager

Aplicação web para organizar, categorizar e reutilizar prompts.

## Stack

- Python / Flask
- Flask-SQLAlchemy + SQLite
- Bootstrap 5 (CDN)

## Setup

```bash
# Criar e ativar virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux/Mac

# Instalar dependências
pip install -r requirements.txt

# Copiar variáveis de ambiente
cp .env.example .env

# Rodar a aplicação
python run.py
```

Acesse `http://localhost:5000`.

## Funcionalidades

- Criar, editar, visualizar e excluir prompts
- Categorizar prompts
- Adicionar tags
- Buscar por título, conteúdo ou tags
- Filtrar por categoria
