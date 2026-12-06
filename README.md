# Desafila Django | Tela de Triagem

Implementação individual da tela de Triagem de Sintomas do Projeto Integrador Desafila, utilizando Django e SQLite.

## 1. Sobre o projeto

O Desafila é um Projeto Integrador voltado à área da saúde. Esta implementação desenvolve a tela de triagem de sintomas, permitindo registrar informações de pré-triagem por meio de uma interface integrada ao banco de dados.

## 2. Tela desenvolvida

**Nome:** Tela de Triagem de Sintomas.

**Funcionalidade:** permitir que o usuário selecione uma categoria de sintomas, responda às perguntas correspondentes e informe dados complementares.

### Funcionalidades

- Seleção de uma categoria de sintomas por atendimento.
- Exibição das perguntas correspondentes à categoria selecionada.
- Registro das respostas no banco de dados.
- Campo de intensidade dos sintomas, de 0 a 10.
- Campo de duração dos sintomas em dias.
- Campo de relato livre, limitado a 500 caracteres.
- Registro da pré-triagem com o status `Pre_triagem_registrada`.

A aplicação possui 10 categorias de sintomas e 39 perguntas cadastradas.

Nesta etapa, o sistema registra as informações fornecidas, sem realizar diagnóstico ou classificação clínica automática.

## 3. Tecnologias utilizadas

- Python 3.13
- Django 6.1.4
- SQLite
- HTML
- CSS

## 4. Integração com o banco de dados

A aplicação utiliza SQLite para armazenar as informações da triagem.

Foram implementados quatro modelos:

- **Categoria:** armazena as categorias de sintomas.
- **Pergunta:** armazena as perguntas relacionadas às categorias.
- **Triagem:** armazena os registros de pré-triagem e os campos complementares.
- **Resposta:** armazena as respostas fornecidas pelo usuário.

As informações são processadas pelas views do Django e persistidas por meio dos modelos da aplicação.

## 5. Evidências de funcionamento

### 5.1 Categorias de sintomas

![Categorias de sintomas](screenshots/01-categorias.png)

### 5.2 Perguntas e preenchimento

![Perguntas e preenchimento](screenshots/02-perguntas.png)

### 5.3 Registro da pré-triagem

![Registro da pré-triagem](screenshots/03-registro.png)

## 6. Estrutura do projeto

```text
desafila-django/
├── config/
├── triagem/
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── admin.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── screenshots/
│   ├── 01-categorias.png
│   ├── 02-perguntas.png
│   └── 03-registro.png
├── manage.py
├── requirements.txt
└── .gitignore
```

## 7. Como executar o projeto

### Pré-requisitos

- Python instalado.
- Git instalado.

### Instalação

**1. Clonar o repositório**

```bash
git clone https://github.com/luissbezerra/desafila-django-triagem.git
```

**2. Acessar a pasta**

```bash
cd desafila-django-triagem
```

**3. Criar o ambiente virtual**

```bash
python -m venv venv
```

**4. Ativar o ambiente virtual no Windows PowerShell**

```powershell
.\venv\Scripts\Activate.ps1
```

**5. Instalar as dependências**

```bash
python -m pip install -r requirements.txt
```

**6. Aplicar as migrações**

```bash
python manage.py migrate
```

**7. Iniciar o servidor**

```bash
python manage.py runserver
```

**8. Acessar a aplicação**

http://127.0.0.1:8000/

## 8. Repositório

[GitHub | Desafila Django,