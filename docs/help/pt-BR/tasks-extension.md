---
title: The Machine: Tasks
area: connections
summary: Uma extensão de navegador que adiciona sua Machine às tarefas do Todoist, Microsoft To Do e Google Tasks na web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: dbb692edd935ef3e
---
## O que faz

No Todoist, Microsoft To Do e Google Tasks na web, ela adiciona um pequeno botão às suas tarefas:

- **The Machine** em uma tarefa que já é uma tarefa na sua Machine. O botão abre essa tarefa, com o rascunho, o que foi encontrado e **Fazer**.
- **Encaminhar para a The Machine** em uma das suas tarefas que ainda não é uma tarefa na sua Machine. Sua Machine a adiciona como tarefa e a prepara como uma tarefa com prazo.

Nada é enviado nem feito automaticamente. Você ainda aprova cada etapa na sua Machine.

A tarefa aberta também ganha um botão no canto inferior direito. No Microsoft To Do, só essa tarefa ganha um botão.

A extensão funciona com os apps de tarefas que você conectou: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) ou [Google Tasks](google-tasks.md). Uma tarefa que sua Machine ainda não adicionou não terá botão. Tente de novo alguns minutos depois de adicioná-la.

## O que ela lê

Somente os IDs das tarefas nessas páginas e o endereço da tarefa aberta. Nunca o título, as notas nem qualquer outra informação da página. Os IDs são enviados apenas para sua Machine, e a extensão guarda apenas a informação de qual Machine está conectada.

É uma extensão separada do [Histórico de navegação](browser.md) e não pede acesso ao seu histórico.

## Conectar

1. Adicione [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd) pela Chrome Web Store. O Edge, o Brave e o Arc também permitem instalá-la por lá. A página de configurações da extensão será aberta.
2. Faça login na sua Machine no mesmo navegador.
3. Digite o endereço da sua Machine e clique em **Conectar**.

Uma Machine no seu próprio computador precisa de um endereço `https`. A extensão pede acesso a esse endereço quando você se conecta.

Para desconectar, clique em **Desconectar** na página de configurações da extensão ou remova a extensão.

Instalou manualmente a partir de um arquivo zip antes de ela estar na loja? Remova essa cópia e instale a versão da loja: só a versão da loja recebe atualizações automaticamente.
