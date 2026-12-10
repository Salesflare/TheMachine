---
title: The Machine: Tasks
area: connections
summary: Uma extensão de navegador que coloca a The Machine nas suas tarefas do Todoist, Microsoft To Do e Google Tasks na web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/popover.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 9e3f0b449d2eed4e
---
## O que ela faz

No Todoist, Microsoft To Do e Google Tasks na web, a extensão mostra o status da sua Machine na linha da tarefa, ao lado da data, e nos detalhes da tarefa aberta:

- Um status como **Rascunho pronto**, **Precisa da sua resposta** ou **Aguardando resposta deles**. Selecione-o para ver o rascunho, o resultado ou a pergunta sem sair da lista.
- **Enviar para The Machine** em uma tarefa sua que ainda não é uma tarefa da sua Machine. Sua Machine a adiciona como tarefa e a prepara, como uma tarefa com prazo.

Leia o rascunho, rolando até o fim se necessário, para habilitar **Enviar**. Use **Fazer** para iniciar o trabalho quando essa opção aparecer. **Editar** abre a tarefa na sua Machine, onde você pode responder a perguntas, alterar rascunhos e revisar etapas que precisam de mais espaço na tela.

Use **Adiar** para escolher quando ela volta, ou **Não precisa** para descartá-la. Se mudar de ideia, use **Desfazer**. Pressione Escape ou clique fora para fechar a janela pop-up.

Enquanto a extensão estiver conectada, o status substitui a linha **Abrir na The Machine** nas notas da tarefa. Sem a extensão, o link ainda abre a tarefa na sua Machine. As cópias antigas são removidas durante a sincronização. Suas notas continuam lá.

A extensão funciona com os apps de tarefas que você conectou: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) ou [Google Tasks](google-tasks.md). Uma tarefa que sua Machine ainda não adicionou não terá botão. Tente de novo alguns minutos depois de adicioná-la.

## O que ela lê

A extensão envia apenas os IDs das tarefas para sua Machine. Ela identifica o link e o marcador antigo nas notas exibidas na página para ocultá-los localmente. Ela não envia suas notas nem os títulos das tarefas desses sites e mantém apenas a conexão com sua Machine.

É uma extensão separada da [Histórico de navegação](browser.md) e não pede acesso ao seu histórico.

## Conectar

1. Adicione [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd) pela Chrome Web Store. O Edge, o Brave e o Arc também instalam a extensão por lá. A página de configurações será aberta.
2. Faça login na sua Machine no mesmo navegador.
3. Digite o endereço da sua Machine e pressione **Conectar**.

Uma Machine no seu próprio computador precisa de um endereço `https`. A extensão pede acesso a esse endereço quando você se conecta.

Para parar, pressione **Desconectar** na página de configurações da extensão ou remova a extensão.

Instalou manualmente a partir de um arquivo zip antes de ela estar na loja? Remova essa cópia e instale a da loja. Só a versão da loja recebe atualizações automaticamente.
