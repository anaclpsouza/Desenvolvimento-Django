# Guia Rápido — Criando um Projeto Django do Zero

Resumo prático de tudo o que foi visto nas aulas: criação de projeto e apps, o que configurar em cada arquivo e os comandos principais.

---

## 1. Instalação de Pacotes

*(Caso precise instalar ou atualizar os pacotes — conforme visto nos slides 1.2, 4 e 5)*

```bash
# Instalar Django (versão 5.2 LTS — evita erro no Django Admin com Python 3.14)
python -m pip install --upgrade "Django>=5.2,<6.0"

# Instalar Bootstrap 5 e driver do MySQL
pip install django-bootstrap-v5
pip install mysqlclient
```

---

## 2. Criar Projeto e Aplicações

```bash
# Cria a pasta do projeto com a pasta de configuração "config" e o manage.py
django-admin startproject config MeuProjeto
cd MeuProjeto

# Cria as aplicações necessárias
python manage.py startapp minha_app
python manage.py startapp sistema   # opcional: para login e logout
```

### Hierarquia padrão de pastas

```text
MeuProjeto/
├── config/
│   ├── settings.py      # Configurações globais do projeto
│   └── urls.py          # Rotas principais (incluem as rotas dos apps)
├── minha_app/
│   ├── migrations/      # Versionamento do banco (gerado pelo Django)
│   ├── static/css/      # Arquivos CSS, JS e imagens da app
│   ├── templates/
│   │   ├── base.html    # Template base (herança)
│   │   ├── 403.html     # Página personalizada de acesso negado
│   │   └── minha_app/   # HTMLs específicos da app
│   ├── admin.py         # Registro e personalização do Django Admin
│   ├── models.py        # Modelos de dados (tabelas e relacionamentos)
│   ├── service.py       # Opcional: regras de negócio auxiliares
│   ├── urls.py          # Rotas da app (precisa ser criado manualmente)
│   └── views.py         # Funções que processam requisições e retornam respostas
├── sistema/             # App de autenticação (login/logout)
│   ├── templates/sistema/login.html
│   └── urls.py
└── manage.py
```

---

## 3. O que Configurar e Onde

### A. `config/settings.py`

1. **Registrar aplicações** (`INSTALLED_APPS`):
   ```python
   INSTALLED_APPS = [
       'django.contrib.admin',
       'django.contrib.auth',
       'django.contrib.contenttypes',
       'django.contrib.sessions',
       'django.contrib.messages',
       'django.contrib.staticfiles',
       'bootstrap5',
       'sistema',
       'minha_app',
   ]
   ```

2. **Idioma e fuso horário** (afeta formatação de números, datas e textos do Admin):
   ```python
   LANGUAGE_CODE = 'pt-br'
   TIME_ZONE = 'America/Sao_Paulo'
   USE_I18N = True
   USE_TZ = True
   ```

3. **Banco de dados MySQL** *(lembre-se de criar o schema antes no MySQL Workbench)*:
   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.mysql',
           'NAME': 'nome_do_banco',
           'USER': 'usuario_django',
           'PASSWORD': 'django#IF',
           'HOST': '127.0.0.1',
           'PORT': '3306',
       }
   }
   ```

4. **Rotas de autenticação** (quando usar controle de usuário):
   ```python
   LOGIN_URL = 'sistema:login'
   LOGIN_REDIRECT_URL = 'minha_app:principal'
   LOGOUT_REDIRECT_URL = 'sistema:login'
   ```

*(Se colocar `templates/` ou `static/` na raiz do projeto em vez de dentro do app, configure `DIRS: [BASE_DIR / 'templates']` em `TEMPLATES` e `STATICFILES_DIRS = [BASE_DIR / 'static']`.)*

---

### B. Rotas (`config/urls.py` e `<app>/urls.py`)

**`config/urls.py`**:
```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('sistema.urls')),
    path('', include('minha_app.urls')),
]
```

**`minha_app/urls.py`** (sempre definir `app_name` para usar namespace `minha_app:nome_rota`):
```python
from django.urls import path
from . import views

app_name = 'minha_app'

urlpatterns = [
    path('', views.index, name='principal'),
    path('item/<int:id_item>/', views.detalhe, name='detalhe'),
]
```

**`sistema/urls.py`** (login e logout usando views nativas do Django):
```python
from django.urls import path
from django.contrib.auth import views as auth_views

app_name = 'sistema'

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name='sistema/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]
```

---

### C. Modelos de Dados (`minha_app/models.py`)

- Herdam de `models.Model`.
- Principais tipos: `CharField(max_length=...)`, `TextField()`, `IntegerField()`, `PositiveIntegerField()`, `FloatField()`, `EmailField(unique=True)`, `BooleanField(default=True)`, `DateField(auto_now=...)` / `DateField(auto_now_add=...)`.
- Campos opcionais: `null=True, blank=True`.
- Relacionamentos:
  - **1:1**: `models.OneToOneField(OutroModelo, on_delete=models.CASCADE)`
  - **1:N**: `models.ForeignKey(OutroModelo, on_delete=models.CASCADE)`
  - **N:N**: `models.ManyToManyField(OutroModelo)`
- Sempre incluir `class Meta` (`db_table`, `ordering`, `verbose_name`, `verbose_name_plural`) e `def __str__(self):`.

---

### D. Views (`minha_app/views.py`)

- Retornos comuns: `HttpResponse(...)`, `render(request, 'app/tela.html', contexto)`, `redirect('app:rota')`, `JsonResponse(dicionario)`, `FileResponse(open(caminho, 'rb'), as_attachment=True, filename='...')`.
- Leitura de dados: `request.method`, `request.GET.get('campo')`, `request.POST.get('campo')`, `request.POST.getlist('campo_multiplo')`, `request.get_full_path()`.
- Operações ORM (CRUD):
  - Criar: `Modelo.objects.create(...)`
  - Listar / Filtrar / Ordenar: `Modelo.objects.all()`, `.filter(nome__contains=termo)`, `.filter(idade__gte=60)`, `.order_by('nome')`, `.select_related('fk')`
  - Buscar 1 registro: `get_object_or_404(Modelo, id=id_item)` ou `Modelo.objects.get(id=id_item)`
  - Atualizar: alterar atributos + `obj.save()`
  - Excluir: `obj.delete()`
- Controle de acesso nas views:
  ```python
  from django.contrib.auth.decorators import login_required, permission_required

  @login_required
  @permission_required('minha_app.view_modelo', raise_exception=True)
  def minha_view(request):
      ...
  ```
  - Sem login → redireciona para `LOGIN_URL` com `?next=...`.
  - Logado sem permissão → renderiza `403.html` (status HTTP 403).

---

### E. Templates (`templates/`)

- **`base.html`**: carrega `{% load static %}` e `{% load bootstrap5 %}`, inclui `{% bootstrap_css %}` e `{% bootstrap_javascript %}`, define `{% block titulo %}` / `{% block conteudo %}`, exibe saudação e formulário `POST` de logout com `{% csrf_token %}` quando `{% if request.user.is_authenticated %}`.
- **Templates filhos**: começam com `{% extends 'base.html' %}` e preenchem os blocos.
- **Tags principais**: `{% if %}...{% elif %}...{% else %}...{% endif %}`, `{% for item in lista %}...{% empty %}...{% endfor %}`, `{% url 'app:rota' param %}`, `{% now "d/m/Y H:i" %}`, `{% csrf_token %}`, `{# comentário #}`.
- **Filtros principais**: `capfirst`, `title`, `default:"..."`, `floatformat:'2g'`, `pluralize`, `truncatechars:50`, `truncatewords:6`.
- **`sistema/templates/sistema/login.html`**: usa `{% load bootstrap5 %}` e `{% bootstrap_form form %}` dentro de um `<form method="post">` com `{% csrf_token %}`.
- **`403.html`**: na mesma pasta do `base.html`, estendendo `base.html` com aviso de permissão negada.

---

### F. Django Admin (`minha_app/admin.py`)

Registro padrão:
```python
admin.site.register(MeuModelo)
```

Registro personalizado:
```python
@admin.register(MeuModelo)
class MeuModeloAdmin(admin.ModelAdmin):
    list_display = ['id', 'nome', 'ativo']
    list_display_links = ['id', 'nome']
    list_editable = ['ativo']               # não pode estar em list_display_links
    list_filter = ['ativo']
    ordering = ['nome']
    fields = [('id', 'nome'), 'ativo']      # tupla agrupa campos na mesma linha
    raw_id_fields = ['relacionamento_m2m']
    readonly_fields = ['id']
    search_fields = ['nome']
    search_help_text = 'Digite o nome para pesquisar.'
```

---

## 4. Comandos Essenciais (Dia a Dia)

| Comando | Para que serve |
|---|---|
| `django-admin startproject config <NomeProjeto>` | Cria um novo projeto Django com pasta de configuração `config` |
| `python manage.py startapp <app>` | Cria uma nova aplicação dentro do projeto |
| `python manage.py check` | Verifica erros de configuração/sintaxe sem subir o servidor |
| `python manage.py makemigrations` | Gera os arquivos de migração a partir das alterações nos `models.py` |
| `python manage.py sqlmigrate <app> <num>` | Mostra o SQL gerado por uma migração específica (ex.: `0001`) |
| `python manage.py migrate` | Aplica as migrações e cria/atualiza as tabelas no banco de dados |
| `python manage.py createsuperuser` | Cria o usuário administrador para acessar `/admin/` |
| `python manage.py runserver` | Inicia o servidor local em `http://127.0.0.1:8000/` |

> **Ordem típica ao configurar controle de usuário:** `makemigrations` → `migrate` → `createsuperuser` → acessar `/admin/` → criar **Grupos** com as permissões CRUD de cada modelo → criar **Usuários** e vinculá-los aos grupos → proteger as views com `@login_required` e `@permission_required`.
