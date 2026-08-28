# Registro de Erros e Aprendizados

Este arquivo registra erros cometidos durante o desenvolvimento para evitar repeti-los.
Revisar sempre antes de iniciar novas tarefas.

## Formato de registro

```
## [DATA] - Titulo do erro
- **Contexto**: onde/quando aconteceu
- **Erro**: o que foi feito errado
- **Correcao**: como foi resolvido
- **Licao**: regra para nao repetir
```

---

## [2026-08-26] - Criacao da pasta de contexto
- **Contexto**: Solicitacao do usuario para registrar erros
- **Erro**: Nenhum ainda - pasta recem-criada
- **Correcao**: -
- **Licao**: Sempre revisar este arquivo antes de comecar tarefas no projeto

## [2026-08-26] - RecursionError ao rodar runserver/makemigrations
- **Contexto**: Usuario tentou rodar `python manage.py runserver` e `makemigrations` e ambos falharam com traceback
- **Erro**: Em `core/urls.py`, a linha `path('', include('core.urls'))` fazia o arquivo de URLs incluir ele mesmo, gerando loop infinito e `RecursionError: maximum recursion depth exceeded` nas system checks do Django
- **Correcao**: Trocado para `path('', include('main.urls'))` para incluir as rotas do app `main`; validado com `manage.py check` (0 issues), `makemigrations` e `runserver`
- **Licao**: Ao usar `include()`, conferir se o modulo incluido e diferente do atual; qualquer erro de URLConf quebra TODOS os comandos do Django, pois as checks rodam em todos eles

## [2026-08-27] - AttributeError: views.registar_operador nao existe
- **Contexto**: Usuario rodou `manage.py runserver` e todos os comandos Django falharam com `AttributeError: module 'main.views' has no attribute 'registar_operador'. Did you mean: 'registrar_operador'?`
- **Erro**: Em `main/urls.py`, a rota `registro/` chamava `views.registar_operador` (com um "r" em "registar"), mas a view existe como `registrar_operador`. Erro de digitacao quebrou a importacao do URLConf em todos os comandos
- **Correcao**: Corrigido `main/urls.py:9` para `views.registrar_operador`; validado com `manage.py check` e `runserver`
- **Licao**: Conferir sempre se o nome da view usado no `urls.py` bate exatamente com o `def` do `views.py`; erros de URLConf derrubam `check`, `runserver`, `makemigrations`, tudo

## [2026-08-28] - base.html sem bloco content (paginas so renderizam o header)
- **Contexto**: Painel e demais paginas apareciam apenas com a barra de navegacao, sem a tabela/conteudo
- **Erro**: `main/templates/main/base.html` continha apenas um fragmento de `<header>`, sem `{% block content %}`; as paginas-filhas usam `{% extends 'main/base.html' %}` e definem o conteudo em `{% block content %}`, mas o bloco nunca era renderizado pelo pai. `manage.py check` nao acusa (erro de template, nao de config)
- **Correcao**: Reescrever `base.html` com estrutura HTML completa (`<!DOCTYPE html>`, `<head>`, `<body>`, `<main>`) e `{% block content %}{% endblock %}` no lugar do conteudo
- **Licao**: Ao usar `{% extends %}`, conferir que o `base.html` realmente contem o(s) bloco(s) que as filhas definem; validar sempre o HTML renderizado no navegador (ou via test client), nao so o `manage.py check`

## [2026-08-28] - Campos inexistentes no modelo usados em templates/views
- **Contexto**: Colunas em branco no painel e erro 500 ao salvar edicao/exclusao
- **Erro**: Template `painel.html` e as views `editar_servidor`/`excluir_servidor` usavam `servidor.hostname`, `servidor.endereco_ip`, `servidor.is_ativo`, mas o modelo `Servidor` so tem `nome`, `ip`, `ativo`. No template, atributo inexistente renderiza vazio em silencio; nas views, `servidor_objeto.hostname` nas mensagens gerava `AttributeError` (pagina 500)
- **Correcao**: Alinhado template e views aos campos reais do modelo (`nome`, `ip`, `ativo`); validado fluxo completo via test client com banco temporario
- **Licao**: Ao renomear campos conceituais, conferir a lista real de atributos do modelo ANTES de usar no template/view; para achar esse tipo de bug, testar os fluxos POST (editar/excluir), nao apenas abrir a pagina

## [2026-08-28] - Arquivo registro.html] com colchete no nome
- **Contexto**: Pagina `/registro/` dava `TemplateDoesNotExist: main/registro.html`
- **Erro**: O template estava salvo como `main/templates/main/registro.html]` (colchete sobrando no nome, provavelmente erro de digitacao/atalho), enquanto o `render()` pedia `'main/registro.html'`
- **Correcao**: Renomeado via `git mv` para `main/templates/main/registro.html`
- **Licao**: Conferir os nomes de arquivos de template com `find`/listagem quando `TemplateDoesNotExist` aparecer; o nome salvo pode conter caracteres estranhos
