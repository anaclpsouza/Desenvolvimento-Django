# Desenvolvimento Django

Repositório com os projetos de aula, exercícios, estudos e provas da disciplina **Tópicos Avançados em SI II — Desenvolvimento Web com Django** (8º período de Sistemas de Informação).

---

## Estrutura do Repositório

### Projetos de Aula (raiz)
- `A_HelloWorld/` — Projeto inicial (Slide 1.2)
- `B_Rotas/` — Exemplos de rotas em aula (Slide 2)
- `G_Controle_Usuario/` — Adaptação do aplicativo de cursos com autenticação (`sistema`), grupos, permissões (`@login_required` e `@permission_required`) e página `403.html` personalizada (Slide 7)

### Exercícios (`_Exercicios/`)
- `A_Exercicio_Rotas/` — Rotas, parâmetros, valores padrão, query strings e namespaces (Slide 2)
- `B_Exercicio_Views/` — Views, `service.py`, formulários e JSON (Slide 3)
- `C_Exercicio_Template_Basico/` — Templates básicos, variáveis, tags e filtros (Slide 4)
- `D_Exercicio_Template_Heranca/` — Herança de templates, arquivos estáticos e Bootstrap 5 (Slide 4)
- `D_Exercicio_Models/` — Models, relacionamentos (1:1, 1:N, N:N) e CRUD com MySQL (Slide 5)
- `E_Exercicio_DjangoAdmin/` — Django Admin e personalizações de `ModelAdmin` (Slide 6)
- `F_Exercicio_ControleUsuario/` — Controle de usuário e permissões com a aplicação `calculos` (Slide 7)

### Estudos e Projetos Integradores (`_Estudos/`)
- `Exemplo_Completo/` — Aplicação completa integrando todos os conteúdos dos slides (1 a 7): Rotas, Views (`service.py`, `FileResponse`, `JsonResponse`), Templates com herança e Bootstrap 5, Models (1:1, 1:N, N:N + CRUD), Django Admin personalizado e Controle de Usuário (`sistema`, grupos, permissões e `403.html`).
- `Exemplo_Biblioteca/` — Exercício da Biblioteca ABC (referência da Prova 3 do período anterior, com `avaliacao_descricao.pdf` e `comandos.md`).
- `Previsao_Prova3_Oficinas/` — Estudo de previsão da Prova 3 no tema de oficinas (app `oficinas`, Django Admin personalizado e Controle de Usuários).
- `Previsao_Prova3_Completa/` — Estudo completo multi-app (`catalogo`, `pessoas`, `inscricoes` e `sistema`) integrando a Prova 2 com Admin e Controle de Usuários.
- `PASSO_A_PASSO_PROVA3.md` — Passo a passo detalhado de construção de uma aplicação Django completa do zero.

### Provas do Semestre (`_Provas/`)
- `Prova1_agenda_eventos/` — **1ª Prova:** Rotas, Views (`HttpResponse`, `render`, `JsonResponse`, `FileResponse`) e Templates com herança e Bootstrap 5.
- `Prova2_plataforma_oficinas/` — **2ª Prova:** Models multi-app (`catalogo`, `pessoas`, `inscricoes`), relacionamentos (1:1, 1:N, N:N), Migrations, ORM/CRUD, filtros e pesquisa.
- `Prova3_eventos/` — **3ª Prova (real):** Sistema de Eventos (`CategoriaEvento`, `Evento`, `Participante` 1:1 com `User`, `Inscricao`), Django Admin personalizado, Login/Logout, Controle de Usuários/Permissões e `403.html`.

### Guia de Referência
- `GUIA_DJANGO.md` — Resumo rápido de criação de projeto, configurações, templates, Admin e comandos essenciais.

---

## Bancos de Dados no MySQL

Todos os projetos com banco de dados estão configurados para MySQL (`127.0.0.1:3306`, usuário `usuario_django`, senha `django#IF`):

| Projeto | Nome do Banco (Schema) |
|---|---|
| `_Exercicios/D_Exercicio_Models` | `curso` |
| `_Exercicios/E_Exercicio_DjangoAdmin` | `curso_admin` |
| `G_Controle_Usuario` | `curso_controle_usuario` |
| `_Exercicios/F_Exercicio_ControleUsuario` | `calculos` |
| `_Estudos/Exemplo_Completo` | `eventos_completo` |
| `_Estudos/Exemplo_Biblioteca` | `biblioteca_prova` |
| `_Estudos/Previsao_Prova3_Oficinas` | `oficinas_prova` |
| `_Estudos/Previsao_Prova3_Completa` | `prova_completa` |
| `_Provas/Prova2_plataforma_oficinas` | `oficinas` |
| `_Provas/Prova3_eventos` | `eventos_prova` |

---

## Como executar um projeto

Após criar o schema correspondente no MySQL, entre na pasta do projeto desejado (onde está o `manage.py`) e execute:

```bash
pip install django-bootstrap-v5 mysqlclient
python -m pip install --upgrade "Django>=5.2,<6.0"
python manage.py migrate
python manage.py runserver
```
