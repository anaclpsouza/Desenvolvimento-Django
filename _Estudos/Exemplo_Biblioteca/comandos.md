# Comandos e Referência Rápida — Prova de Django

Guia direto de todos os comandos de terminal, banco de dados, Django e Git úteis durante a prova.

---

## 1. Pacotes (`pip`)

| Comando | Descrição |
| --- | --- |
| `pip install django` | Instala o Django. |
| `python -m pip install --upgrade "Django>=5.2,<6.0"` | Instala/atualiza para o Django 5.2 LTS (compatível com Python 3.14 no Django Admin). |
| `pip install mysqlclient` | Instala o driver para conectar o Django ao MySQL. |
| `pip install django-bootstrap-v5` | Instala a biblioteca `bootstrap5` (usada no `INSTALLED_APPS` e nos templates). |
| `pip list` | Lista todos os pacotes instalados (útil para conferir versões). |
| `pip freeze > requirements.txt` | Salva as dependências instaladas em `requirements.txt`. |
| `pip install -r requirements.txt` | Instala todas as dependências listadas em `requirements.txt`. |

---

## 2. Projeto e Aplicações Django

*(Executar na pasta onde está o `manage.py`, exceto o `startproject`.)*

| Comando | Descrição |
| --- | --- |
| `django-admin startproject nome_projeto` | Cria um novo projeto Django. |
| `django-admin startproject nome_projeto .` | Cria o projeto Django direto na pasta atual (sem pasta duplicada). |
| `python manage.py startapp nome_app` | Cria uma nova aplicação dentro do projeto (lembrar de adicionar em `INSTALLED_APPS`). |
| `python manage.py runserver` | Inicia o servidor de desenvolvimento em `http://127.0.0.1:8000/`. |
| `python manage.py runserver 8080` | Inicia o servidor em outra porta (ex.: `8080`), caso a `8000` esteja ocupada. |
| `python manage.py check` | Verifica erros de sintaxe, `admin.py`, `models.py`, `settings.py` e rotas sem subir o servidor. |
| `python manage.py shell` | Abre o shell interativo do Python já carregado com o projeto Django (útil para testar ORM). |

---

## 3. Banco de Dados e Migrations

### No Django (`manage.py`)

| Comando | Descrição |
| --- | --- |
| `python manage.py makemigrations` | Gera os arquivos de migração a partir das alterações em `models.py`. |
| `python manage.py makemigrations biblioteca` | Gera migrações apenas para a aplicação especificada. |
| `python manage.py migrate` | Aplica todas as migrações no banco de dados (cria tabelas do app, `auth_user`, `auth_group`, `auth_permission`, etc.). |
| `python manage.py showmigrations` | Mostra quais migrações já foram aplicadas (`[X]`) e quais estão pendentes (`[ ]`). |
| `python manage.py sqlmigrate biblioteca 0001` | Exibe o SQL que uma migração específica executa. |
| `python manage.py flush` | Apaga todos os **dados** das tabelas mantendo a estrutura (útil para resetar testes). |

### No MySQL (Workbench ou terminal `mysql -u root -p`)

| Comando | Descrição |
| --- | --- |
| `CREATE DATABASE biblioteca_prova;` | Cria o schema/banco de dados exigido no `settings.py`. |
| `DROP DATABASE biblioteca_prova;` | Apaga o banco de dados inteiro (útil se precisar recomeçar do zero). |
| `SHOW DATABASES;` | Lista os bancos de dados existentes no MySQL. |
| `USE biblioteca_prova;` | Seleciona o banco para rodar consultas. |
| `SHOW TABLES;` | Lista as tabelas criadas após o `migrate`. |
| `SELECT * FROM auth_permission;` | Consulta os `codename` exatos das permissões (ex.: `view_livro`, `add_emprestimo`). |

---

## 4. Usuários, Superusuário e Django Admin

| Comando | Descrição |
| --- | --- |
| `python manage.py createsuperuser` | Cria o usuário administrador (`admin`) para acessar `/admin`. |
| `python manage.py changepassword admin` | Altera a senha de um usuário existente pelo terminal. |

### Checklist rápido no `/admin` (`http://127.0.0.1:8000/admin`)
1. **Grupos**: criar grupos e atribuir permissões por modelo (`Can add`, `Can change`, `Can delete`, `Can view`).
2. **Usuários**: criar usuários de teste, preencher **Nome** (`first_name`) e **Sobrenome** (`last_name`), vincular ao **Grupo** correspondente.
3. **Acesso ao `/admin`**: marcar **Membro da equipe** (`is_staff`) para usuários do grupo Administrador.
4. **Modelos ligados a `User`** (ex.: `Leitor`): lembrar de cadastrar o registro de `Leitor` apontando para o `User` criado.

### Padrão de nomes de permissão (`@permission_required`)
- Formato: `"<nome_app>.<acao>_<nome_modelo_minusculo>"`
- Ações CRUD do Django:
  - `add` (criar) — ex.: `'biblioteca.add_emprestimo'`
  - `view` (visualizar) — ex.: `'biblioteca.view_livro'`
  - `change` (editar) — ex.: `'biblioteca.change_livro'`
  - `delete` (excluir) — ex.: `'biblioteca.delete_livro'`

---

## 5. Snippets Rápidos (Código mais cobrado)

### `settings.py` (Rotas de Login/Logout e Idioma)
```python
LANGUAGE_CODE = 'pt-br'
TIME_ZONE = 'America/Sao_Paulo'

LOGIN_URL = 'biblioteca:login'
LOGIN_REDIRECT_URL = 'biblioteca:home'
LOGOUT_REDIRECT_URL = 'biblioteca:home'
```

### `urls.py` (Login e Logout nativos do Django)
```python
from django.contrib.auth.views import LoginView, LogoutView

path('login/', LoginView.as_view(template_name='biblioteca/login.html'), name='login'),
path('logout/', LogoutView.as_view(), name='logout'),
```

### `views.py` (Controle de acesso + ORM básico)
```python
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required

@login_required
@permission_required('biblioteca.view_livro', raise_exception=True)
def minha_view(request):
    ...
```

| ORM | Descrição |
| --- | --- |
| `Modelo.objects.all()` | Retorna todos os registros. |
| `Modelo.objects.filter(campo=valor)` | Filtra registros por condição. |
| `Modelo.objects.get(id=valor)` | Busca um único registro (gera erro se não existir). |
| `get_object_or_404(Modelo, id=valor)` | Busca um registro ou retorna erro 404. |
| `Modelo.objects.create(campo=valor)` | Cria e já salva um registro no banco. |
| `obj.campo = novo_valor; obj.save()` | Atualiza e salva um registro existente. |
| `obj.delete()` | Remove um registro do banco. |

### `admin.py` (Atributos de `ModelAdmin`)

| Atributo | Descrição |
| --- | --- |
| `@admin.register(Modelo)` | Registra o modelo usando a classe `ModelAdmin` logo abaixo. |
| `list_display = ['campo1', 'relacao__campo']` | Colunas exibidas na listagem (`__` funciona em Django 5.0+). |
| `list_display_links = ['campo1']` | Qual(is) coluna(s) viram link para abrir o registro. |
| `list_filter = ['campo1', 'relacao__campo']` | Filtros laterais na listagem. |
| `list_editable = ['campo2']` | Permite editar o campo direto na tabela (não pode estar em `list_display_links`). |
| `search_fields = ['campo1', 'relacao__campo']` | Habilita barra de pesquisa pelos campos informados. |
| `search_help_text = 'Texto de ajuda'` | Texto exibido abaixo da barra de pesquisa. |
| `readonly_fields = ['campo1', 'campo2']` | Torna campos somente leitura no formulário. |
| `ordering = ['-data']` | Ordenação da listagem (`-` = decrescente). |
| `fields = [('campo1', 'campo2'), 'campo3']` | Ordem dos campos no formulário (`()` coloca na mesma linha). |
| `raw_id_fields = ['fk_ou_m2m']` | Substitui `<select>` por busca com lupa por ID. |

### Templates (Tags essenciais)

| Tag | Descrição |
| --- | --- |
| `{% extends 'base.html' %}` | Herda o layout do template base. |
| `{% block conteudo %}...{% endblock %}` | Define/preenche um bloco do template base. |
| `{% load bootstrap5 %}` | Carrega as tags do `django-bootstrap-v5`. |
| `{% bootstrap_css %}` / `{% bootstrap_javascript %}` | Inclui CSS e JS do Bootstrap 5 no `base.html`. |
| `{% bootstrap_form form %}` | Renderiza um Django Form estilizado com Bootstrap 5. |
| `{% csrf_token %}` | Token obrigatório dentro de todo `<form method="post">`. |
| `{% url 'biblioteca:home' %}` | Gera a URL a partir do `app_name` e `name` da rota. |
| `{% if user.is_authenticated %}` | Verifica se há usuário logado no template. |
| `{{ user.first_name }} {{ user.last_name }}` | Exibe nome e sobrenome do usuário logado. |

---

## 6. Comandos Git (para consultar esta prova como cola)

*(Executar dentro da pasta `gerenciador_biblioteca`.)*

| Comando | Descrição |
| --- | --- |
| `git log --oneline --graph --decorate --all` | Mostra a árvore de branches e commits de cada tópico. |
| `git diff main..develop` | Mostra **todas** as alterações feitas em relação ao código inicial. |
| `git show e0cb4bb` | Mostra apenas as alterações de **Views** (`feat/views`). |
| `git show 2208f3d` | Mostra apenas as alterações de **Templates** (`feat/templates`). |
| `git show 41fbaa9` | Mostra apenas as alterações de **Django Admin** (`feat/django-admin`). |
| `git show ed320c6` | Mostra apenas as alterações de **Controle de Usuários** (`feat/controle-usuarios`). |
| `git checkout main` / `git checkout develop` | Alterna entre o código inicial (`main`) e a prova resolvida (`develop`). |
| `git status` | Verifica arquivos modificados e em qual branch você está. |
