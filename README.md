\# Desafila Django, Tela de Triagem



Implementação individual da tela de Triagem de Sintomas do Projeto Integrador Desafila, desenvolvida com Django.



\## Sobre o projeto



O Desafila é um Projeto Integrador voltado à área da saúde. Esta implementação contempla a tela de triagem de sintomas, permitindo registrar informações de pré-triagem por meio de uma interface integrada ao banco de dados.



\## Tela desenvolvida



\*\*Nome:\*\* Tela de Triagem de Sintomas.



\*\*Funcionalidade:\*\* permitir que o usuário selecione uma categoria de sintomas, responda às perguntas correspondentes e registre informações complementares.



\## Funcionalidades implementadas



\- Seleção de uma categoria de sintomas por pré-triagem.

\- Exibição das perguntas relacionadas à categoria selecionada.

\- Registro das respostas.

\- Campo de intensidade dos sintomas, de 0 a 10.

\- Campo para informar a duração dos sintomas em dias.

\- Campo de relato livre, com limite de 500 caracteres.

\- Armazenamento dos dados no banco de dados.

\- Registro da pré-triagem com o status `Pre\_triagem\_registrada`.



O sistema disponibiliza 10 categorias de sintomas e 39 perguntas cadastradas.



Nesta etapa, a aplicação registra as informações fornecidas, sem realizar diagnóstico ou classificação clínica automática.



\## Tecnologias utilizadas



\- Python 3.13

\- Django 6.1.4

\- SQLite

\- HTML

\- CSS



\## Integração com o banco de dados



A aplicação utiliza SQLite para armazenar as informações da triagem.



Foram implementados os seguintes modelos:



\- \*\*Categoria:\*\* armazena as categorias de sintomas.

\- \*\*Pergunta:\*\* armazena as perguntas relacionadas às categorias.

\- \*\*Triagem:\*\* armazena os registros de pré-triagem e os campos complementares.

\- \*\*Resposta:\*\* armazena as respostas fornecidas para cada pergunta.



As operações de gravação são realizadas por meio das views do Django, utilizando os modelos da aplicação.



\## Evidências de funcionamento



\### Tela 1



!\[Tela 1](<screenshots/tela 1.png>)



\### Tela 2



!\[Tela 2](<screenshots/tela 2.png>)



\### Tela 3



!\[Tela 3](<screenshots/tela 3.png>)



\## Estrutura do projeto



```text

desafila-django/

├── config/

│   ├── settings.py

│   ├── urls.py

│   ├── asgi.py

│   └── wsgi.py

│

├── triagem/

│   ├── migrations/

│   ├── static/

│   ├── templates/

│   ├── admin.py

│   ├── models.py

│   ├── urls.py

│   ├── views.py

│   └── tests.py

│

├── screenshots/

│   ├── tela 1.png

│   ├── tela 2.png

│   └── tela 3.png

│

├── manage.py

├── requirements.txt

└── .gitignore

```



\## Como executar o projeto



\### 1. Clonar o repositório



```bash

git clone https://github.com/luissbezerra/desafila-django-triagem.git

```



\### 2. Acessar a pasta



```bash

cd desafila-django-triagem

```



\### 3. Criar o ambiente virtual



```bash

python -m venv venv

```



\### 4. Ativar o ambiente virtual no Windows PowerShell



```powershell

.\\venv\\Scripts\\Activate.ps1

```



\### 5. Instalar as dependências



```bash

python -m pip install -r requirements.txt

```



\### 6. Aplicar as migrações



```bash

python manage.py migrate

```



As migrações criam as tabelas e cadastram os dados iniciais definidos no projeto.



\### 7. Iniciar o servidor



```bash

python manage.py runserver

```



\### 8. Acessar a aplicação



Abra o navegador no endereço:



http://127.0.0.1:8000/



\## Repositório



https://github.com/luissbezerra/desafila-django-triagem



\## Atividade acadêmica



AVA2, Implementação Django com o Projeto Integrador.

