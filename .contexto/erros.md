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
