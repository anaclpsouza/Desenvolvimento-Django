# Gerenciador de Biblioteca — Estudo de Prova Django

Repositório de estudo baseado na avaliação prática de **Tópicos Avançados em SI (Django)** — sistema web **Biblioteca ABC** para gerenciamento de empréstimos de livros, utilizando **Django 5.2**, **MySQL**, **Bootstrap 5 (`django-bootstrap-v5` / `bootstrap5`)**, **Django Admin** e **Controle de Usuários/Permissões**.

---

## Estrutura da Pasta

- `gerenciador_biblioteca/` — Pasta de configuração do projeto Django (`settings.py`, `urls.py`, `wsgi.py`, `asgi.py`).
- `biblioteca/` — Aplicação principal (models, views, urls, admin e templates).
- `manage.py` — Script de gerenciamento do Django (na raiz da pasta).
- `avaliacao_descricao.pdf` — Enunciado completo da prova e prints das telas esperadas.
- `comandos.md` — Guia rápido com todos os comandos de `pip`, Django, MySQL e Admin.

---

## Como o Sistema Funciona

### Modelos de Dados (`biblioteca/models.py`)
- **`Autor`**: `nome`, `biografia`.
- **`Livro`**: `titulo`, `ano_publicacao`, `autores` (ManyToMany), `disponivel` (`BooleanField`, padrão `True`).
- **`Leitor`**: `usuario` (OneToOne com `User`), `endereco`, `telefone`.
- **`Emprestimo`**: `livro` (FK), `leitor` (FK), `data_emprestimo` (`auto_now_add`), `data_devolucao`.

### Rotas e Regras de Acesso

| Rota | Name (`biblioteca:...`) | Acesso / Permissão | Comportamento |
| --- | --- | --- | --- |
| `/` | `home` | Público (sem login) | Tela inicial com botão para a lista de livros. |
| `/login/` | `login` | Público | Login nativo (`LoginView`), redireciona para `home`. |
| `/logout/` | `logout` | Logado (`POST`) | Logout nativo (`LogoutView`), redireciona para `home`. |
| `/livros_disponiveis/` | `livros_disponiveis` | Login + `biblioteca.view_livro` | Lista apenas livros com `disponivel=True`. |
| `/registrar_emprestimo/` | `registrar_emprestimo` | Login + `biblioteca.add_emprestimo` | Registra o empréstimo, marca `livro.disponivel = False` e volta para `home`. |
| `/admin/` | — | Superusuário ou *Membro da equipe* | Painel administrativo personalizado. |

- **Usuário não logado** tentando acessar rota protegida → redireciona para `/login/`.
- **Usuário logado sem permissão** (ex.: grupo `Registrado` tentando acessar `/registrar_emprestimo/`) → exibe a página personalizada `403.html`.

---

## Organização das Branches (Tabela Comparativa)

A branch **`main`** mantém o código inicial exato da prova, sem alterações. Cada tópico foi desenvolvido em sua própria branch e integrado em **`develop`** via merge `--no-ff`, permitindo inspecionar cada etapa separadamente.

| Tópico da Prova | Branch | Commit | O que foi pedido na prova | O que foi feito na branch |
| --- | --- | --- | --- | --- |
| **Base inicial** | `main` | `3cba62f` | Código inicial fornecido no SIGAA (`models.py`, `urls.py`, esqueletos de views e templates). | Código original preservado intacto + `.gitignore`. |
| **5. Funções das Views** | `feat/views` | `e0cb4bb` | Tela principal; listar apenas livros disponíveis; registrar empréstimo, marcar livro como indisponível e voltar para a tela principal. | Implementadas `livros_disponiveis` e `registrar_emprestimo` em `biblioteca/views.py`. |
| **6. Templates** | `feat/templates` | `2208f3d` | Completar `base.html` (login/logout, boas-vindas com nome e menu), `home.html` (rota de livros), `livros_disponiveis.html` (título, ano e link home), `emprestimo.html` (form livro/leitor), `login.html` (form login) e criar `403.html`. | Todos os 5 templates completados + criação de `biblioteca/templates/403.html` seguindo os prints da prova e os slides. |
| **7. Django Admin** | `feat/django-admin` | `41fbaa9` | Personalizar `Autor`, `Livro`, `Leitor` e `Emprestimo` com `list_display` (incluindo campos relacionados via `__`), `list_display_links`, `list_filter`, `list_editable`, `search_fields`, `search_help_text`, `readonly_fields` e `ordering`. | Registrados `AutorAdmin`, `LivroAdmin`, `LeitorAdmin` e `EmprestimoAdmin` com `@admin.register` em `biblioteca/admin.py`. |
| **8. Controle de Usuários** | `feat/controle-usuarios` | `ed320c6` | Configurar redirecionamento pós-login e pós-logout para a tela principal; manter `home` pública; exigir login e permissão adequada nas demais views com página 403. | Adicionados `LOGIN_URL`, `LOGIN_REDIRECT_URL` e `LOGOUT_REDIRECT_URL` em `settings.py`; aplicados `@login_required` e `@permission_required(..., raise_exception=True)` em `biblioteca/views.py`. |
| **Projeto completo** | `develop` | `8e8ef90` | Todas as implementações integradas. | União de todas as branches `feat/*` via merges `--no-ff`. |

---

## Como Consultar no Estudo / Prova

Dentro da pasta `gerenciador_biblioteca/`:

```bash
# Ver o gráfico completo de branches e commits
git log --oneline --graph --decorate --all

# Ver todas as diferenças entre o código inicial e o projeto pronto
git diff main..develop

# Ver apenas o diff de um tópico específico
git show e0cb4bb   # Views
git show 2208f3d   # Templates + 403.html
git show 41fbaa9   # Django Admin
git show ed320c6   # Controle de Usuários e Permissões
```

---

## Como Rodar Localmente

1. **Criar o banco no MySQL**:
   ```sql
   CREATE DATABASE biblioteca_prova;
   ```
2. **Aplicar migrações e criar o superusuário** (na raiz de `Provas/Exemplo_biblioteca/`):
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   ```
3. **Subir o servidor**:
   ```bash
   python manage.py runserver
   ```
4. **Configurar grupos e usuários no `/admin`**:
   - Grupo **`Administrador`**: CRUD em `Autor`, `Livro`, `Leitor` e `Emprestimo` (marcar *Membro da equipe* nos usuários deste grupo).
   - Grupo **`Registrado`**: permissão `Can view Livro` (`biblioteca.view_livro`).
   - Cadastrar usuários de teste (com Nome e Sobrenome) nos dois grupos e criar seus registros correspondentes em **Leitores**.

> Para todos os comandos detalhados e snippets rápidos, consulte [comandos.md](comandos.md).
