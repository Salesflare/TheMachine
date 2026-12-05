---
title: The Machine: Tasks
area: connections
summary: Uma extensão para navegador que leva a The Machine às suas tarefas no Todoist, Microsoft To Do e Google Tasks na web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: a869d7ef654eb330
---
## O que ela faz

No Todoist, Microsoft To Do e Google Tasks na web, ela adiciona um botão pequeno às suas tarefas:

- **The Machine** em uma tarefa que é uma tarefa na sua Machine. O botão abre essa tarefa, com o rascunho, o que ela encontrou e **Fazer**.
- **Entregar à The Machine** em uma tarefa sua que ainda não é uma tarefa. Sua Machine a transforma em uma tarefa e a prepara, como uma tarefa com prazo.

Nada é enviado nem feito automaticamente. Você ainda aprova cada etapa na sua Machine.

A tarefa que está aberta também ganha um botão no canto inferior direito. No Microsoft To Do, só essa tarefa ganha um botão.

A extensão funciona com os apps de tarefas que você conectou: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) ou Google Tasks. Uma tarefa que sua Machine ainda não trouxe não terá botão. Tente de novo alguns minutos depois de adicioná-la.

## O que ela lê

Somente os IDs das tarefas nessas páginas e o endereço da tarefa aberta. Ela nunca lê o título de uma tarefa, as notas nem qualquer outra coisa na página. Envia os IDs somente para sua Machine e guarda apenas a informação de qual Machine está conectada.

Ela é uma extensão separada do [Histórico do navegador](browser.md) e não pede acesso ao seu histórico.

## Conectar

1. Instale The Machine: Tasks no Chrome ou Edge. A página de configurações será aberta.
2. Entre na sua Machine no mesmo navegador.
3. Digite o endereço da sua Machine e pressione **Conectar**.

Uma Machine no seu próprio computador precisa de um endereço `https`. A extensão pede acesso a esse endereço quando você se conecta.

Para parar, pressione **Desconectar** na página de configurações da extensão ou remova a extensão.

## Antes de ela estar na loja

Baixe `the-machine-tasks-extension-<version>.zip` da versão mais recente em [GitHub](https://github.com/Salesflare/TheMachine/releases) e descompacte o arquivo. Abra `chrome://extensions` (no Edge, `edge://extensions`), ative o Modo do desenvolvedor, clique em Carregar sem compactação e selecione a pasta descompactada.
