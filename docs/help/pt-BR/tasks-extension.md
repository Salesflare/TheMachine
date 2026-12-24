---
title: The Machine: Tasks
area: connections
summary: Uma extensão de navegador que leva a The Machine às suas tarefas no Todoist, Microsoft To Do e Google Tasks na web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/popover.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, machine/todos/task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 5675de61e08da0d6
---
## O que ela faz

No Todoist, Microsoft To Do e Google Tasks na web, a extensão mostra o status da sua Machine na linha da tarefa, ao lado da data, e nos detalhes da tarefa aberta:

- Um status como **Rascunho pronto**, **Precisa da sua resposta** ou **Aguardando resposta deles**. Selecione-o para ver o rascunho, o resultado ou a pergunta sem sair da lista.
- **Enviar para The Machine** em uma das suas tarefas que ainda não é uma tarefa para sua Machine. Ela a adiciona como tarefa e a prepara, como faria com uma tarefa que tem prazo.

Leia o rascunho, rolando até o fim se necessário, para habilitar **Enviar**. Use **Fazer** para iniciar o trabalho quando essa opção aparecer. **Editar** abre a tarefa na sua Machine, onde você pode responder a perguntas, alterar rascunhos e revisar etapas que precisam de mais espaço na tela.

Use **Adiar** para escolher quando a tarefa voltará, ou **Não precisa** para descartá-la. Se precisar, use **Desfazer**. Pressione Escape ou clique fora para fechar a janela pop-up.

Enquanto a extensão estiver conectada, o status substitui a linha **Abrir na The Machine** nas anotações da tarefa. Sem a extensão, o link ainda abre a tarefa. Cópias antigas são removidas durante a sincronização. Suas anotações continuam intactas.

A extensão funciona com os apps de tarefas que você conectou: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) ou [Google Tasks](google-tasks.md). Uma tarefa que sua Machine ainda não importou não terá botão. Tente novamente alguns minutos depois de adicioná-la.

## O que ela lê

A extensão envia apenas os IDs das tarefas para sua Machine. Ela identifica o link e o marcador antigo nas anotações exibidas na página para ocultá-los localmente. Não envia suas anotações nem os títulos das tarefas desses sites e mantém apenas a conexão com sua Machine.

É uma extensão separada de [Histórico do navegador](browser.md) e não pede acesso ao seu histórico.

## Conectar

1. Adicione [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd) pela Chrome Web Store. Também é possível instalá-la por lá no Edge, Brave e Arc. A página de Configurações da extensão será aberta.
2. Faça login na sua Machine no mesmo navegador.
3. Digite o endereço da sua Machine e pressione **Conectar**.

Uma Machine no seu próprio computador precisa de um endereço `https`. A extensão pede acesso a esse endereço quando você se conecta.

Para parar, pressione **Desconectar** na página de Configurações da extensão ou remova a extensão.

Instalou manualmente a extensão de um arquivo zip antes de ela estar na loja? Remova essa cópia e instale a versão da loja. Só a versão da loja recebe atualizações automáticas.
