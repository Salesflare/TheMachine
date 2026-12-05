---
title: The Machine: Tasks
area: connections
summary: Uma extensão de navegador que coloca a The Machine nas suas tarefas do Todoist, Microsoft To Do e Google Tasks na web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: c1d81dfe47bea020
---
## O que ela faz

No Todoist, Microsoft To Do e Google Tasks na web, ela adiciona um botão pequeno às suas tarefas:

- **The Machine** em uma tarefa que já é uma tarefa na sua Machine. O botão abre essa tarefa, com o rascunho, o que ela encontrou e **Fazer**.
- **Enviar para The Machine** em uma das suas tarefas que ainda não é uma tarefa. Sua Machine a adiciona como tarefa e a prepara, como uma tarefa com prazo.

Nada é enviado nem feito automaticamente. Você ainda aprova cada etapa na sua Machine.

No Microsoft To Do, o botão aparece na tarefa que está aberta.

A extensão funciona com os apps de tarefas que você conectou: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) ou Google Tasks. Uma tarefa que sua Machine ainda não importou não terá botão. Tente novamente alguns minutos depois de adicioná-la.

## O que ela lê

A extensão lê apenas os IDs das tarefas nessas páginas e o endereço da tarefa aberta. Ela nunca lê o título ou as notas de uma tarefa, nem qualquer outra coisa na página. Envia os IDs apenas para sua Machine e mantém somente a informação de qual Machine está conectada.

É uma extensão separada do [Histórico do navegador](browser.md) e não pede acesso ao seu histórico.

## Conectar

1. Instale The Machine: Tasks no Chrome ou Edge. A página de configurações da extensão será aberta.
2. Entre na sua Machine no mesmo navegador.
3. Digite o endereço da sua Machine e clique em **Conectar**.

Uma Machine no seu próprio computador precisa de um endereço `https`. A extensão pede acesso a esse endereço quando você se conecta.

Para parar, clique em **Desconectar** na página de configurações da extensão ou remova a extensão.

## Antes de ela entrar na loja

Baixe `the-machine-tasks-extension-<version>.zip` da versão mais recente em [GitHub](https://github.com/Salesflare/TheMachine/releases) e descompacte o arquivo. Abra `chrome://extensions` (no Edge, `edge://extensions`), ative o modo do desenvolvedor, clique em Carregar sem compactação e selecione a pasta descompactada.
