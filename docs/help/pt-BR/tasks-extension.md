---
title: The Machine: Tasks
area: connections
summary: Uma extensão de navegador que adiciona a The Machine às suas tarefas no Todoist, Microsoft To Do e Google Tasks na web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 73d63f0fbdb08c83
---
## O que ela faz

No Todoist, Microsoft To Do e Google Tasks na web, ela adiciona um botão pequeno às suas tarefas:

- **The Machine** em uma tarefa que já está na sua Machine. O botão abre essa tarefa, com o rascunho, o que foi encontrado e **Fazer**.
- **Enviar para sua Machine** em uma tarefa sua que ainda não é uma tarefa da The Machine. Sua Machine a adiciona como tarefa e prepara tudo, como faz com uma tarefa que está vencendo.

Nada é enviado nem feito por conta própria. Você ainda aprova cada etapa na sua Machine.

A tarefa aberta também ganha um botão no canto inferior direito. No Microsoft To Do, só esse botão aparece.

Ela funciona com os apps de tarefas que você conectou: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) ou Google Tasks. Uma tarefa que sua Machine ainda não importou não terá botão. Tente de novo alguns minutos depois de adicioná-la.

## O que ela lê

Somente os IDs das tarefas nessas páginas e o endereço da tarefa que está aberta. Nunca o título de uma tarefa, as notas ou qualquer outra informação da página. Ela envia os IDs somente para sua Machine e guarda apenas a informação de qual Machine está conectada.

É uma extensão separada de [Histórico do navegador](browser.md) e não pede acesso ao seu histórico.

## Conectar

1. Adicione [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd) pela Chrome Web Store. O Edge, o Brave e o Arc também instalam a extensão por lá. A página de configurações dela será aberta.
2. Entre na sua Machine pelo mesmo navegador.
3. Digite o endereço da sua Machine e pressione **Conectar**.

Se sua Machine estiver no seu próprio computador, ela precisa de um endereço `https`. A extensão solicita acesso a esse endereço quando você se conecta.

Para parar, pressione **Desconectar** na página de configurações da extensão ou remova a extensão.

Instalou manualmente a partir de um arquivo ZIP antes de ela estar na loja? Remova essa versão e instale a da loja: só a versão da loja se atualiza sozinha.
