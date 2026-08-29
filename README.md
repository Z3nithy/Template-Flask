# Flask Base Template

Template base para desenvolvimento de aplicações web com **Flask**, utilizando uma arquitetura modular, organizada e preparada para crescimento.

O projeto utiliza autenticação com **Flask-Login**, banco de dados com **Flask-SQLAlchemy**, controle de migrations com **Flask-Migrate**, formulários com **Flask-WTF**, variáveis de ambiente com **python-dotenv** e suporte a CORS com **Flask-CORS**.

A estrutura foi pensada para separar responsabilidades entre rotas, modelos, formulários e regras de negócio.

---

## 📋 Tecnologias

## 🛠️ Tecnologias

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask">
  <img src="https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white" alt="SQLAlchemy">
  <img src="https://img.shields.io/badge/Flask--Login-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask Login">
  <img src="https://img.shields.io/badge/Flask--WTF-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask WTF">
  <img src="https://img.shields.io/badge/Flask--Migrate-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask Migrate">
  <img src="https://img.shields.io/badge/Flask--CORS-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask CORS">
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite">
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL">
  <img src="https://img.shields.io/badge/Jinja-B41717?style=for-the-badge&logo=jinja&logoColor=white" alt="Jinja">
  <img src="https://img.shields.io/badge/python--dotenv-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="python-dotenv">
</p>


---

# 📁 Estrutura do projeto

```text
meu_projeto/
│
├── app/
│   │
│   ├── __init__.py
│   ├── config.py
│   ├── extensions.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   └── usuario.py
│   │
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   └── auth.py
│   │
│   ├── forms/
│   │   ├── __init__.py
│   │   └── auth.py
│   │
│   ├── services/
│   │   └── __init__.py
│   │
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   │
│   │   └── auth/
│   │       ├── login.html
│   │       └── register.html
│   │
│   └── static/
│       ├── css/
│       │   └── style.css
│       │
│       └── js/
│           └── main.js
│
├── migrations/
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
├── run.py
└── README.md
```

---

# 🏗️ Arquitetura

O projeto utiliza uma arquitetura baseada em separação de responsabilidades.

O fluxo principal é:

```text
Usuário
   │
   ▼
Route / Blueprint
   │
   ├── Form
   │
   ├── Flask-Login
   │
   ▼
Service
   │
   ▼
Model
   │
   ▼
Database
```

Cada camada possui uma responsabilidade diferente.

---

# 🚏 Routes

As `routes` são responsáveis por receber as requisições HTTP e devolver respostas.

Exemplo:

```python
@main_bp.route("/")
def index():
    return render_template("index.html")
```

As rotas devem cuidar principalmente de:

* Receber requisições
* Validar informações básicas
* Chamar Forms
* Verificar autenticação
* Chamar Services
* Retornar páginas
* Redirecionar usuários
* Retornar respostas HTTP

As rotas não devem concentrar todas as regras do sistema.

---

# 🧠 Services

A pasta `services` contém as **regras de negócio** da aplicação.

Regra de negócio é aquilo que determina o que o sistema pode ou não pode fazer.

Por exemplo:

```text
Uma venda faturada não pode ser cancelada.
```

Essa regra não pertence necessariamente à rota.

Ela pode ficar em:

```text
services/venda_service.py
```

Exemplo:

```python
def cancelar_venda(venda):

    if venda.status == "FATURADA":
        raise ValueError(
            "Não é possível cancelar uma venda faturada."
        )

    venda.status = "CANCELADA"

    db.session.commit()
```

A rota apenas chama o serviço:

```python
cancelar_venda(venda)
```

Isso evita duplicação de código e facilita a manutenção.

---

# 🗃️ Models

Os `models` representam as tabelas do banco de dados.

Exemplo:

```python
class Usuario(UserMixin, db.Model):

    __tablename__ = "usuarios"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    nome = db.Column(
        db.String(100),
        nullable=False
    )

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    senha_hash = db.Column(
        db.String(255),
        nullable=False
    )

    ativo = db.Column(
        db.Boolean,
        default=True
    )
```

O SQLAlchemy transforma esse model em uma tabela no banco.

---

# 📝 Forms

Os formulários ficam dentro de:

```text
app/forms/
```

O projeto utiliza Flask-WTF.

Exemplo:

```python
class LoginForm(FlaskForm):

    email = StringField(
        "Email",
        validators=[
            DataRequired(),
            Email()
        ]
    )

    senha = PasswordField(
        "Senha",
        validators=[
            DataRequired()
        ]
    )

    submit = SubmitField("Entrar")
```

O Flask-WTF permite:

* Validação
* CSRF Protection
* Campos reutilizáveis
* Mensagens de erro
* Integração com Jinja

---

# 🔐 Autenticação

A autenticação utiliza **Flask-Login**.

O usuário realiza login e o Flask-Login mantém a sessão autenticada.

Para proteger uma rota:

```python
from flask_login import login_required


@main_bp.route("/dashboard")
@login_required
def dashboard():

    return render_template(
        "dashboard.html"
    )
```

Um usuário que não estiver autenticado será direcionado para a página de login.

---

# 👤 Usuário atual

Depois do login, podemos acessar o usuário através de:

```python
from flask_login import current_user
```

Exemplo:

```python
if current_user.is_authenticated:

    print(current_user.nome)
```

No template Jinja:

```html
{% if current_user.is_authenticated %}

    <p>
        Olá, {{ current_user.nome }}
    </p>

{% endif %}
```

---

# 🔑 Senhas

As senhas não devem ser armazenadas diretamente no banco.

O projeto utiliza hash de senha.

Exemplo:

```python
from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)
```

Para criar o hash:

```python
def definir_senha(self, senha):

    self.senha_hash = generate_password_hash(
        senha
    )
```

Para verificar:

```python
def verificar_senha(self, senha):

    return check_password_hash(
        self.senha_hash,
        senha
    )
```

No banco será armazenado o hash e não a senha original.

---

# 🛡️ CSRF

O Flask-WTF fornece proteção contra ataques CSRF.

Nos formulários HTML devemos utilizar:

```html
<form method="POST">

    {{ form.hidden_tag() }}

    ...

</form>
```

O:

```text
form.hidden_tag()
```

inclui o token CSRF necessário para validar o formulário.

---

# 🌐 CORS

O projeto também possui Flask-CORS.

A extensão é inicializada em:

```python
cors.init_app(app)
```

Isso permite configurar o acesso da aplicação por outros domínios ou aplicações frontend.

Por exemplo:

```text
Flask
  │
  │ HTTP
  ▼
Frontend
React / Vue / Angular
```

Em desenvolvimento pode ser configurado de forma mais aberta.

Em produção, recomenda-se definir explicitamente quais origens podem acessar a aplicação.

---

# ⚙️ Extensions

As extensões ficam centralizadas em:

```text
app/extensions.py
```

Exemplo:

```python
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_wtf import CSRFProtect
from flask_cors import CORS


db = SQLAlchemy()

migrate = Migrate()

login_manager = LoginManager()

csrf = CSRFProtect()

cors = CORS()
```

Depois elas são inicializadas pela Application Factory.

Essa abordagem ajuda a evitar importações circulares.

---

# 🏭 Application Factory

O projeto utiliza o padrão **Application Factory**.

A aplicação é criada através de:

```python
def create_app(config_class=Config):

    app = Flask(__name__)

    app.config.from_object(
        config_class
    )

    db.init_app(app)

    migrate.init_app(
        app,
        db
    )

    login_manager.init_app(
        app
    )

    csrf.init_app(
        app
    )

    cors.init_app(
        app
    )

    return app
```

Isso permite criar diferentes configurações para:

```text
Development
Testing
Production
```

Também facilita a criação de testes automatizados.

---

# ⚙️ Configuração

As configurações ficam em:

```text
app/config.py
```

Exemplo:

```python
import os

from dotenv import load_dotenv


load_dotenv()


class Config:

    SECRET_KEY = os.getenv(
        "SECRET_KEY"
    )

    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    WTF_CSRF_ENABLED = True
```

---

# 🔐 Variáveis de ambiente

As informações sensíveis ficam no `.env`.

Exemplo:

```env
SECRET_KEY=minha-chave-secreta

DATABASE_URL=sqlite:///app.db
```

Para PostgreSQL:

```env
DATABASE_URL=postgresql://usuario:senha@localhost:5432/meubanco
```

O arquivo `.env` não deve ser enviado para o Git.

Por isso ele deve estar no `.gitignore`.

---

# 📄 `.env.example`

O projeto pode disponibilizar um arquivo:

```text
.env.example
```

Exemplo:

```env
SECRET_KEY=

DATABASE_URL=
```

O desenvolvedor copia:

```bash
cp .env.example .env
```

E preenche os valores.

---

# 🗄️ Banco de dados

O acesso ao banco é realizado através do Flask-SQLAlchemy.

A extensão:

```python
db = SQLAlchemy()
```

é inicializada pela aplicação.

Os models utilizam:

```python
class Usuario(db.Model):
    ...
```

Para realizar consultas:

```python
usuarios = db.session.execute(
    db.select(Usuario)
).scalars().all()
```

Para buscar um registro:

```python
usuario = db.session.get(
    Usuario,
    usuario_id
)
```

---

# 🔄 Migrations

O projeto utiliza Flask-Migrate para controlar alterações no banco.

Inicializar migrations:

```bash
flask --app run.py db init
```

Criar uma migration:

```bash
flask --app run.py db migrate -m "criar tabela usuarios"
```

Aplicar a migration:

```bash
flask --app run.py db upgrade
```

Quando um model for alterado:

```bash
flask --app run.py db migrate -m "alterar usuario"
```

Depois:

```bash
flask --app run.py db upgrade
```

---

# 🔁 Fluxo das migrations

O fluxo normal é:

```text
Alterar Model
     │
     ▼
flask db migrate
     │
     ▼
Migration criada
     │
     ▼
flask db upgrade
     │
     ▼
Banco atualizado
```

As migrations devem ser versionadas no Git.

A pasta:

```text
migrations/
```

não deve ser apagada a cada alteração do banco.

---

# 🧩 Blueprints

O projeto utiliza Blueprints para dividir as funcionalidades.

Exemplo:

```text
routes/
├── main.py
├── auth.py
├── usuarios.py
├── clientes.py
├── produtos.py
└── vendas.py
```

Cada Blueprint representa uma área da aplicação.

Exemplo:

```python
auth_bp = Blueprint(
    "auth",
    __name__,
    url_prefix="/auth"
)
```

As rotas ficam:

```text
/auth/login
/auth/logout
/auth/register
```

Isso evita criar um único arquivo gigante com todas as rotas.

---

# 🖥️ Templates

Os templates utilizam Jinja2.

O arquivo:

```text
templates/base.html
```

serve como template principal.

Outras páginas podem utilizar:

```html
{% extends "base.html" %}
```

E definir:

```html
{% block content %}

    <h1>
        Página inicial
    </h1>

{% endblock %}
```

Isso permite reutilizar:

* Header
* Menu
* Footer
* CSS
* Scripts
* Mensagens

---

# 🎨 Static

Arquivos estáticos ficam em:

```text
app/static/
```

Estrutura:

```text
static/
├── css/
│   └── style.css
│
└── js/
    └── main.js
```

Para carregar CSS:

```html
<link
    rel="stylesheet"
    href="{{ url_for(
        'static',
        filename='css/style.css'
    ) }}"
>
```

---

# 🧱 Separação de responsabilidades

Uma das principais ideias do projeto é evitar colocar tudo em um único arquivo.

### Route

Responsável pela comunicação HTTP.

```text
Request
Response
Redirect
Session
```

### Form

Responsável pela validação dos dados do formulário.

```text
Email
Senha
Nome
Campos obrigatórios
```

### Service

Responsável pelas regras de negócio.

```text
Pode cancelar?
Pode excluir?
Tem estoque?
Usuário tem permissão?
```

### Model

Responsável pela representação dos dados.

```text
Usuario
Produto
Cliente
Venda
```

### Database

Responsável pelo armazenamento persistente.

---

# 📊 Exemplo de fluxo completo

Imagine o cadastro de um produto.

O usuário envia:

```text
POST /produtos/novo
```

O fluxo será:

```text
                 POST /produtos/novo
                         │
                         ▼
                    Blueprint
                         │
                         ▼
                    ProdutoForm
                         │
                    valida dados
                         │
                         ▼
                  ProdutoService
                         │
                  aplica regras
                         │
                         ▼
                    Produto
                         │
                         ▼
                     SQLAlchemy
                         │
                         ▼
                     Database
```

A rota não precisa conhecer todos os detalhes internos.

---

# 💼 Exemplo de regra de negócio

Imagine uma saída de estoque.

A regra pode ser:

```text
Quantidade deve ser maior que zero.

Produto deve existir.

Produto precisa possuir estoque suficiente.

Usuário precisa ter permissão.

Depois da saída, o estoque deve ser atualizado.
```

Isso pertence à camada de negócio:

```text
services/estoque_service.py
```

Exemplo:

```python
def registrar_saida(
    produto,
    quantidade
):

    if quantidade <= 0:

        raise ValueError(
            "Quantidade inválida."
        )

    if produto.estoque < quantidade:

        raise ValueError(
            "Estoque insuficiente."
        )

    produto.estoque -= quantidade

    db.session.commit()
```

---

# 📦 Organização recomendada para crescimento

Conforme o sistema crescer:

```text
app/
│
├── models/
│   ├── usuario.py
│   ├── cliente.py
│   ├── produto.py
│   ├── venda.py
│   └── estoque.py
│
├── routes/
│   ├── auth.py
│   ├── usuarios.py
│   ├── clientes.py
│   ├── produtos.py
│   ├── vendas.py
│   └── estoque.py
│
├── forms/
│   ├── auth.py
│   ├── usuario.py
│   ├── cliente.py
│   └── produto.py
│
└── services/
    ├── auth_service.py
    ├── venda_service.py
    ├── estoque_service.py
    └── financeiro_service.py
```

Não é necessário criar todos esses arquivos inicialmente.

Eles podem ser adicionados conforme o sistema crescer.

---

# 🚀 Instalação

## 1. Criar ambiente virtual

Windows:

```bash
python -m venv .venv
```

Linux/macOS:

```bash
python3 -m venv .venv
```

---

## 2. Ativar ambiente virtual

Windows CMD:

```bash
.venv\Scripts\activate
```

PowerShell:

```bash
.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source .venv/bin/activate
```

---

## 3. Instalar dependências

```bash
pip install -r requirements.txt
```

Ou:

```bash
pip install Flask Flask-SQLAlchemy Flask-Migrate Flask-Login Flask-WTF Flask-CORS python-dotenv
```

---

# 🗃️ Configurar banco

Crie o arquivo:

```text
.env
```

Exemplo:

```env
SECRET_KEY=uma-chave-secreta

DATABASE_URL=sqlite:///app.db
```

---

# 🔄 Criar banco

Inicializar migrations:

```bash
flask --app run.py db init
```

Criar migration:

```bash
flask --app run.py db migrate -m "initial"
```

Aplicar:

```bash
flask --app run.py db upgrade
```

---

# ▶️ Executar projeto

Com o ambiente virtual ativado:

```bash
python run.py
```

Ou utilizando Flask:

```bash
flask --app run.py run --debug
```

A aplicação estará disponível localmente no endereço padrão do Flask.

---

# 🧪 Testes

O projeto pode posteriormente receber uma estrutura de testes:

```text
tests/
├── __init__.py
├── conftest.py
├── test_auth.py
├── test_usuarios.py
├── test_produtos.py
└── test_vendas.py
```

A Application Factory facilita a criação de uma aplicação específica para testes.

---

# 🔒 Segurança

Algumas regras importantes:

* Nunca armazenar senhas em texto puro.
* Nunca versionar `.env`.
* Utilizar `SECRET_KEY` forte em produção.
* Utilizar HTTPS em produção.
* Configurar CORS de forma restritiva em produção.
* Utilizar CSRF nos formulários.
* Validar dados recebidos pelo usuário.
* Verificar permissões antes de operações sensíveis.
* Não expor informações internas nos erros.
* Utilizar um banco apropriado para produção.

---

# 🌱 Evolução do projeto

Este projeto começa simples propositalmente.

A ideia não é criar dezenas de abstrações antes de existir necessidade.

A evolução recomendada é:

```text
Template Base
     │
     ▼
Autenticação
     │
     ▼
Usuários
     │
     ▼
Primeiro módulo
     │
     ▼
Services quando necessário
     │
     ▼
Novos Blueprints
     │
     ▼
Testes
     │
     ▼
Banco de produção
     │
     ▼
Deploy
```

Dessa maneira, o projeto permanece simples no início e pode crescer sem precisar ser completamente reestruturado.

---

# 📌 Princípios do projeto

### 1. Simplicidade

Não criar complexidade sem necessidade.

### 2. Separação de responsabilidades

Cada parte do sistema deve possuir uma responsabilidade clara.

### 3. Reutilização

Evitar duplicação de regras e código.

### 4. Segurança

Senhas, sessões, CSRF e configurações sensíveis devem ser tratados corretamente.

### 5. Evolução incremental

Novas camadas e abstrações devem aparecer conforme o projeto precisar delas.

---

# 📚 Resumo

Este template fornece uma base para aplicações Flask com:

```text
                Flask
                  │
       ┌──────────┼──────────┐
       │          │          │
       ▼          ▼          ▼
   Blueprints   Forms     Flask-Login
       │          │          │
       └──────────┼──────────┘
                  │
                  ▼
               Services
                  │
                  ▼
              SQLAlchemy
                  │
                  ▼
               Database
                  │
                  ▼
             Flask-Migrate
```

A estrutura foi projetada para ser **simples no começo, mas organizada o suficiente para crescer**.

---

# 📄 Licença

Este projeto pode ser utilizado e adaptado livremente para fins de estudo e desenvolvimento de aplicações.
