# Passo a Passo Completo — Construindo a Aplicação Django do Zero (Prova 3)

Guia detalhado para construir a aplicação **Gerenciador de Oficinas e Eventos** do zero, seguindo exatamente o padrão ensinado nas aulas.

---

### Passo 1 — Criar o banco de dados no MySQL

Antes de rodar as migrations do Django, o schema precisa existir no MySQL. Abra o **MySQL Workbench** (ou terminal do MySQL) e execute:

```sql
CREATE DATABASE oficinas_prova;
```

*(Certifique-se de que o usuário `usuario_django` com senha `django#IF` tem permissão nesse banco.)*

---

### Passo 2 — Criar o projeto e a aplicação Django

Se o PC ainda não tiver os pacotes instalados, rode uma única vez no terminal:

```bash
# Instalar/atualizar Django para a versão 5.2 LTS (evita erro no Django Admin com Python 3.14)
python -m pip install --upgrade "Django>=5.2,<6.0"
pip install django-bootstrap-v5
pip install mysqlclient
```

Agora crie a pasta do projeto, inicialize o Django com a pasta de configuração `config` e crie a aplicação `oficinas`:

```bash
mkdir gerenciador_oficinas
django-admin startproject config gerenciador_oficinas
cd gerenciador_oficinas
python manage.py startapp oficinas
```

A estrutura inicial ficará assim:
```text
gerenciador_oficinas/
├── config/
│   ├── settings.py
│   └── urls.py
├── oficinas/
│   ├── migrations/
│   ├── admin.py
│   ├── models.py
│   └── views.py
└── manage.py
```

---

### Passo 3 — Configurar o `config/settings.py`

Abra `config/settings.py` e faça **4 ajustes obrigatórios**:

#### 3.1. Registrar o Bootstrap 5 e a aplicação em `INSTALLED_APPS`
```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'bootstrap5',
    'oficinas',
]
```

#### 3.2. Configurar a conexão com o MySQL em `DATABASES`
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'oficinas_prova',
        'USER': 'usuario_django',
        'PASSWORD': 'django#IF',
        'HOST': '127.0.0.1',
        'PORT': '3306',
    }
}
```

#### 3.3. Idioma e fuso horário (deixa datas, números e o `/admin/` em português)
```python
LANGUAGE_CODE = 'pt-br'
TIME_ZONE = 'America/Sao_Paulo'
USE_I18N = True
USE_TZ = True
```

#### 3.4. Rotas de autenticação (no final do `settings.py`)
Define para onde o Django manda o usuário quando precisa fazer login, depois que faz login e depois que faz logout:

```python
LOGIN_URL = 'oficinas:login'
LOGIN_REDIRECT_URL = 'oficinas:home'
LOGOUT_REDIRECT_URL = 'oficinas:home'
```

---

### Passo 4 — Criar os Modelos de Dados (`oficinas/models.py`)

Aqui definimos as tabelas do banco e os relacionamentos **1:1 (`OneToOneField`)**, **1:N (`ForeignKey`)** e **N:N (`ManyToManyField`)**:

- `Instrutor`: dados básicos do instrutor.
- `Oficina`: tem `ManyToManyField` com `Instrutor` e um `BooleanField(default=True)` indicando se está disponível para inscrição.
- `Participante`: ligado **1:1** ao modelo nativo `User` do Django (`django.contrib.auth.models.User`), permitindo que cada usuário logado tenha dados extras (`curso`, `telefone`).
- `Inscricao`: liga `Oficina` (1:N) e `Participante` (1:N), gravando automaticamente `data_inscricao` com `auto_now_add=True`.

```python
from django.db import models
from django.contrib.auth.models import User


class Instrutor(models.Model):
    nome = models.CharField(max_length=200)
    biografia = models.TextField(blank=True, null=True)

    class Meta:
        verbose_name = 'Instrutor'
        verbose_name_plural = 'Instrutores'

    def __str__(self):
        return self.nome


class Oficina(models.Model):
    titulo = models.CharField(max_length=200)
    ano_edicao = models.PositiveIntegerField()
    instrutores = models.ManyToManyField(Instrutor)
    disponivel = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Oficina'
        verbose_name_plural = 'Oficinas'

    def __str__(self):
        return self.titulo


class Participante(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    curso = models.CharField(max_length=255, blank=True, null=True)
    telefone = models.CharField(max_length=20, blank=True, null=True)

    class Meta:
        verbose_name = 'Participante'
        verbose_name_plural = 'Participantes'

    def __str__(self):
        return self.usuario.username


class Inscricao(models.Model):
    oficina = models.ForeignKey(Oficina, on_delete=models.CASCADE)
    participante = models.ForeignKey(Participante, on_delete=models.CASCADE)
    data_inscricao = models.DateField(auto_now_add=True)
    data_conclusao = models.DateField(blank=True, null=True)

    class Meta:
        verbose_name = 'Inscrição'
        verbose_name_plural = 'Inscrições'

    def __str__(self):
        return f'{self.oficina.titulo} - {self.participante.usuario.username}'
```

---

### Passo 5 — Gerar e aplicar as Migrations

No terminal, dentro da pasta onde está o `manage.py`:

```bash
python manage.py check
python manage.py makemigrations
python manage.py migrate
```

- `check`: valida se não há erro de sintaxe ou configuração.
- `makemigrations`: cria o arquivo `oficinas/migrations/0001_initial.py` com as instruções das tabelas.
- `migrate`: cria no MySQL as tabelas da sua app **e** as tabelas nativas do Django (`auth_user`, `auth_group`, `auth_permission`, etc.).

---

### Passo 6 — Configurar e personalizar o Django Admin (`oficinas/admin.py`)

Usamos `@admin.register(Modelo)` para personalizar cada tela do painel administrativo:

- `list_display`: colunas exibidas na tabela.
- `list_display_links`: qual coluna vira link para abrir o registro.
- `list_filter`: filtro lateral (aceita campos relacionados com `__`, ex.: `'participante__usuario__first_name'`).
- `list_editable`: permite editar o campo direto na listagem *(nunca pode estar em `list_display_links`)*.
- `search_fields` + `search_help_text`: barra de busca e texto de ajuda.
- `readonly_fields`: campos que aparecem no formulário apenas para leitura.
- `ordering`: ordenação padrão (`'-campo'` = decrescente).
- `@admin.display`: forma segura de exibir campos de modelos relacionados no `list_display` (funciona tanto no Django 4.2 quanto no 5.x/6.x).

```python
from django.contrib import admin
from .models import Instrutor, Oficina, Participante, Inscricao


@admin.register(Instrutor)
class InstrutorAdmin(admin.ModelAdmin):
    list_display = ['nome', 'biografia']
    list_display_links = ['nome']
    search_fields = ['nome']
    search_help_text = 'Digite o nome do instrutor para pesquisar.'


@admin.register(Oficina)
class OficinaAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'ano_edicao', 'disponivel']
    list_display_links = ['titulo']
    list_filter = ['disponivel']
    list_editable = ['disponivel']


@admin.register(Participante)
class ParticipanteAdmin(admin.ModelAdmin):
    list_display = ['id', 'primeiro_nome', 'ultimo_nome']
    list_display_links = ['primeiro_nome']

    @admin.display(description='Primeiro nome', ordering='usuario__first_name')
    def primeiro_nome(self, obj):
        return obj.usuario.first_name

    @admin.display(description='Último nome', ordering='usuario__last_name')
    def ultimo_nome(self, obj):
        return obj.usuario.last_name


@admin.register(Inscricao)
class InscricaoAdmin(admin.ModelAdmin):
    list_display = ['oficina', 'primeiro_nome_participante', 'data_inscricao']
    list_display_links = ['oficina']
    list_filter = ['participante__usuario__first_name']
    search_fields = ['oficina__titulo']
    readonly_fields = ['data_inscricao', 'data_conclusao']
    ordering = ['-data_inscricao']

    @admin.display(description='Participante', ordering='participante__usuario__first_name')
    def primeiro_nome_participante(self, obj):
        return obj.participante.usuario.first_name
```

---

### Passo 7 — Configurar as Rotas (`config/urls.py` e `oficinas/urls.py`)

#### 7.1. `config/urls.py` (rotas principais do projeto)
Incluímos as rotas da aplicação `oficinas` na raiz `''`:

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('oficinas.urls')),
]
```

#### 7.2. `oficinas/urls.py` (crie este arquivo manualmente)
Definimos `app_name = 'oficinas'` (para usar `{% url 'oficinas:nome' %}` nos templates) e usamos as views nativas `LoginView` e `LogoutView`:

```python
from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from . import views

app_name = 'oficinas'

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', LoginView.as_view(template_name='oficinas/login.html'), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('oficinas_disponiveis/', views.oficinas_disponiveis, name='oficinas_disponiveis'),
    path('registrar_inscricao/', views.registrar_inscricao, name='registrar_inscricao'),
]
```

---

### Passo 8 — Implementar as Views e o Controle de Acesso (`oficinas/views.py`)

Regras de acesso:
1. **`home`**: pública (qualquer pessoa acessa sem login).
2. **`oficinas_disponiveis`**: exige login (`@login_required`) e permissão de visualizar `Oficina` (`'oficinas.view_oficina'`). Filtra apenas `disponivel=True`.
3. **`registrar_inscricao`**: exige login e permissão de adicionar `Inscricao` (`'oficinas.add_inscricao'`). No `POST`, cria a inscrição, marca `oficina.disponivel = False`, salva e redireciona para `home`.

> **Importante:** o parâmetro `raise_exception=True` em `@permission_required` é o que faz o Django retornar **HTTP 403** (carregando o `403.html`) quando o usuário já está logado mas não tem permissão. O padrão do nome da permissão é sempre `<nome_app>.<acao>_<modelo_minusculo>` (`view`, `add`, `change`, `delete`).

```python
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, permission_required
from .models import Oficina, Inscricao, Participante


def home(request):
    return render(request, 'oficinas/home.html')


@login_required
@permission_required('oficinas.view_oficina', raise_exception=True)
def oficinas_disponiveis(request):
    oficinas = Oficina.objects.filter(disponivel=True)
    return render(request, 'oficinas/oficinas_disponiveis.html', {'oficinas': oficinas})


@login_required
@permission_required('oficinas.add_inscricao', raise_exception=True)
def registrar_inscricao(request):
    if request.method == 'POST':
        oficina = Oficina.objects.get(id=request.POST['oficina'])
        participante = Participante.objects.get(id=request.POST['participante'])

        Inscricao.objects.create(
            oficina=oficina,
            participante=participante,
        )

        oficina.disponivel = False
        oficina.save()

        return redirect('oficinas:home')

    oficinas = Oficina.objects.filter(disponivel=True)
    participantes = Participante.objects.all()
    return render(request, 'oficinas/inscricao.html', {
        'oficinas': oficinas,
        'participantes': participantes,
    })
```

---

### Passo 9 — Criar os Templates (`oficinas/templates/`)

Crie esta estrutura dentro de `oficinas/`:

```text
oficinas/templates/
├── base.html
├── 403.html
└── oficinas/
    ├── home.html
    ├── login.html
    ├── oficinas_disponiveis.html
    └── inscricao.html
```

#### 9.1. `oficinas/templates/base.html`
Carrega o Bootstrap 5, mostra saudação + botão de logout (via `POST` com `{% csrf_token %}`) se o usuário estiver logado, ou o link **Entrar** se não estiver, seguido do menu de navegação:

```html
{% load bootstrap5 %}
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Plataforma de Oficinas e Eventos</title>
    {% bootstrap_css %}
</head>
<body>
    <div class="container mt-3">
        {% if user.is_authenticated %}
            <p class="mb-2">Olá, {{ user.first_name }} {{ user.last_name }}</p>
            <form action="{% url 'oficinas:logout' %}" method="post" class="mb-2">
                {% csrf_token %}
                <button type="submit" class="btn btn-danger btn-sm">Sair</button>
            </form>
        {% else %}
            <a href="{% url 'oficinas:login' %}" class="d-inline-block mb-2">Entrar</a>
        {% endif %}

        <nav class="mb-3">
            <a href="{% url 'oficinas:home' %}" class="me-3">Home</a>
            <a href="{% url 'oficinas:oficinas_disponiveis' %}" class="me-3">Oficinas Disponíveis</a>
            <a href="{% url 'oficinas:registrar_inscricao' %}">Registrar Inscrição</a>
        </nav>
    </div>

    <div class="container mb-5">
        <h2>{% block titulo_pagina %}{% endblock %}</h2>
        {% block conteudo %}{% endblock %}
    </div>

    {% bootstrap_javascript %}
</body>
</html>
```

#### 9.2. `oficinas/templates/403.html`
Fica na raiz de `templates/` (junto ao `base.html`) para o Django localizar automaticamente quando ocorrer erro 403:

```html
{% extends 'base.html' %}

{% block titulo_pagina %}Aviso sobre Permissão{% endblock %}

{% block conteudo %}
    <p>O seu usuário não possui permissão para acessar esta página</p>
    <p>Em caso de dúvida, procure o Administrador do sistema.</p>
{% endblock %}
```

#### 9.3. `oficinas/templates/oficinas/login.html`
Usa `{% bootstrap_form form %}` para renderizar automaticamente os campos de usuário e senha da `LoginView`:

```html
{% extends 'base.html' %}
{% load bootstrap5 %}

{% block titulo_pagina %}Login{% endblock %}

{% block conteudo %}
    <form method="post">
        {% csrf_token %}
        {% bootstrap_form form %}
        <button type="submit" class="btn btn-success">Entrar</button>
    </form>
{% endblock %}
```

#### 9.4. `oficinas/templates/oficinas/home.html`
```html
{% extends 'base.html' %}

{% block titulo_pagina %}Plataforma de Oficinas e Eventos{% endblock %}

{% block conteudo %}
    <h3>Bem-vindo à Plataforma de Oficinas e Eventos!</h3>
    <p>Aqui você pode encontrar oficinas e eventos disponíveis para inscrição.</p>
    <p>Para acessar a lista de oficinas, clique no botão abaixo:</p>
    <a href="{% url 'oficinas:oficinas_disponiveis' %}" class="btn btn-primary">Lista de Oficinas</a>
{% endblock %}
```

#### 9.5. `oficinas/templates/oficinas/oficinas_disponiveis.html`
```html
{% extends 'base.html' %}

{% block titulo_pagina %}Oficinas Disponíveis{% endblock %}

{% block conteudo %}
    <h3>Oficinas Disponíveis para Inscrição</h3>
    <ul class="list-group mb-3">
        {% for oficina in oficinas %}
            <li class="list-group-item">
                {{ oficina.titulo }} ({{ oficina.ano_edicao }})
            </li>
        {% empty %}
            <li class="list-group-item">Nenhuma oficina disponível no momento.</li>
        {% endfor %}
    </ul>
    <a href="{% url 'oficinas:home' %}">Voltar para a Página Inicial</a>
{% endblock %}
```

#### 9.6. `oficinas/templates/oficinas/inscricao.html`
```html
{% extends 'base.html' %}

{% block titulo_pagina %}Inscrição{% endblock %}

{% block conteudo %}
    <h3>Registrar Nova Inscrição</h3>
    <form method="post">
        {% csrf_token %}
        <div class="mb-3">
            <label for="oficina" class="form-label">Oficina:</label>
            <select id="oficina" name="oficina" class="form-select" required>
                {% for oficina in oficinas %}
                    <option value="{{ oficina.id }}">{{ oficina.titulo }}</option>
                {% endfor %}
            </select>
        </div>
        <div class="mb-3">
            <label for="participante" class="form-label">Participante:</label>
            <select id="participante" name="participante" class="form-select" required>
                {% for participante in participantes %}
                    <option value="{{ participante.id }}">{{ participante.usuario.first_name|default:participante.usuario.username }}</option>
                {% endfor %}
            </select>
        </div>
        <button type="submit" class="btn btn-success">Salvar</button>
    </form>
    <div class="mt-2">
        <a href="{% url 'oficinas:home' %}">Voltar para a Página Inicial</a>
    </div>
{% endblock %}
```

---

### Passo 10 — Criar Superusuário, Configurar Grupos/Usuários e Testar

#### 10.1. Criar o superusuário e subir o servidor
```bash
python manage.py createsuperuser
python manage.py runserver
```

#### 10.2. Configurar tudo no `/admin/` (`http://127.0.0.1:8000/admin/`)
1. **Grupos (`Autenticação e Autorização → Grupos`):**
   - Criar grupo **`Administrador`** com todas as permissões (`add`, `change`, `delete`, `view`) de `Instrutor`, `Oficina`, `Participante` e `Inscricao`.
   - Criar grupo **`Registrado`** com apenas a permissão **`oficinas | Oficina | Can view Oficina`** (`oficinas.view_oficina`).
2. **Usuários (`Autenticação e Autorização → Usuários`):**
   - Criar um usuário gestor, preencher **Nome** e **Sobrenome**, marcar **Membro da equipe** (para acessar o `/admin/`) e vincular ao grupo **`Administrador`**.
   - Criar um usuário comum (aluno), preencher **Nome** e **Sobrenome** e vincular ao grupo **`Registrado`**.
3. **Participantes (`Oficinas → Participantes`):**
   - Cadastrar um registro de `Participante` para cada usuário criado (relacionamento 1:1 com `User`).
4. **Instrutores e Oficinas:**
   - Cadastrar instrutores e algumas oficinas (marcando `Disponível` nas que devem aparecer na listagem).

#### 10.3. Checklist final de testes no navegador (`http://127.0.0.1:8000/`)
- **Sem login:** acessa a `Home`, mas ao clicar em *Oficinas Disponíveis* ou *Registrar Inscrição* é redirecionado para `/login/`.
- **Logado como `Registrado`:** vê `"Olá, Nome Sobrenome"` e botão **Sair**; acessa *Oficinas Disponíveis*; ao clicar em *Registrar Inscrição* recebe a tela personalizada **`403.html`**.
- **Logado como `Administrador`:** acessa tudo, registra uma inscrição, a oficina some da lista de disponíveis (`disponivel = False`) e volta para a `Home`.
- **Logout:** clicar em **Sair** encerra a sessão e redireciona para a `Home`.
