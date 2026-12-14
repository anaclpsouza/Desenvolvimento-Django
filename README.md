# Desenvolvimento Django

Repositório com as atividades e exercícios da disciplina **Tópicos Avançados em SI II — Desenvolvimento Web com Django** (8º período de Sistemas de Informação).

## Estrutura

### Projetos de Aula (`Projetos/`)
- `A_HelloWorld/` — Projeto inicial (Slide 1.2)
- `B_Rotas/` — Exemplos de rotas em aula (Slide 2)
- `G_Controle_Usuario/` — Adaptação do aplicativo de cursos com autenticação (`sistema`), grupos, permissões (`@login_required` e `@permission_required`) e página `403.html` personalizada (Slide 7)

### Exercícios (`Projetos/_Exercicios/`)
- `A_Exercicio_Rotas/` — Exercício de rotas, parâmetros, valores padrão, query strings e namespaces (Slide 2)
- `B_Exercicio_Views/` — Exercício de views, `service.py`, formulários e JSON (Slide 3)
- `C_Exercicio_Template_Basico/` — Exercício de templates básicos, variáveis, tags e filtros (Slide 4)
- `D_Exercicio_Template_Heranca/` — Exercício de herança de templates, arquivos estáticos e Bootstrap 5 (Slide 4)
- `D_Exercicio_Models/` — Exercício de models, relacionamentos (1:1, 1:N, N:N) e CRUD com MySQL (Slide 5)
- `E_Exercicio_DjangoAdmin/` — Exercício de Django Admin e personalizações de `ModelAdmin` (Slide 6)
- `F_Exercicio_ControleUsuario/` — Exercício final de controle de usuário e permissões com a aplicação `calculos` (Slide 7)

### Exemplo Completo (fora de `Projetos/`)
- `../F_Exemplo_Completo/` — Aplicação completa integrando todos os conteúdos dos slides: Rotas, Views (`service.py`, `FileResponse`, `JsonResponse`), Templates com herança e Bootstrap 5, Models (1:1, 1:N, N:N + CRUD), Django Admin personalizado e Controle de Usuário (`sistema`, grupos, permissões e `403.html`).

## Bancos de Dados no MySQL

Todos os projetos com banco de dados estão configurados para MySQL (`127.0.0.1:3306`, usuário `usuario_django`, senha `django#IF`):

| Projeto | Nome do Banco (Schema) |
|---|---|
| `Projetos/_Exercicios/D_Exercicio_Models` | `curso` |
| `Projetos/_Exercicios/E_Exercicio_DjangoAdmin` | `curso_admin` |
| `Projetos/G_Controle_Usuario` | `curso_controle_usuario` |
| `Projetos/_Exercicios/F_Exercicio_ControleUsuario` | `calculos` |
| `F_Exemplo_Completo` | `eventos_completo` |

## Como executar um projeto

Após criar os schemas acima no MySQL Workbench, entre na pasta do projeto desejado (onde está o `manage.py`) e execute:

```bash
pip install django django-bootstrap-v5 mysqlclient
python manage.py migrate
python manage.py runserver
```
