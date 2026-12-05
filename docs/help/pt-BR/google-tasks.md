---
title: Google Tasks
area: connections
summary: Importe suas tarefas abertas do Google Tasks para a The Machine e veja suas tarefas lá também. Ao concluir uma tarefa em um dos dois lugares, ela é concluída nos dois.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: ea478cbb708525ce
---
## Importe suas tarefas

Conecte o Google Tasks para importar as tarefas abertas das suas listas. Os títulos e as datas de vencimento também são importados. Tarefas concluídas recentemente ficam guardadas como contexto e não viram tarefas na The Machine.

Listas grandes podem levar algumas rodadas para importar. **Atividade** mostra quantas tarefas foram importadas quando o processo termina. Depois disso, novas tarefas e tarefas com vencimento hoje ou vencidas há pouco são importadas quando forem relevantes. Uma tarefa criada a partir de uma mensagem do Gmail inclui um link para ela. Se essa conversa já tiver uma tarefa aberta do mesmo endereço do Gmail, a nova tarefa será associada a ela.

## O que fica sincronizado

- Concluir uma tarefa no Google Tasks encerra a tarefa aqui. **Desfazer** reabre.
- Reabrir uma tarefa no Google Tasks pode reabrir a tarefa aqui. Alterações no título ou na data de vencimento de uma tarefa aberta também aparecem aqui.
- Excluir uma das suas tarefas no Google Tasks encerra o vínculo e mantém a tarefa aqui.

## Suas tarefas no Google Tasks

Suas tarefas em **Para você** também aparecem no Google Tasks, com a data de vencimento e um link para a tarefa na The Machine nas notas da tarefa: as pessoais ficam em uma lista chamada **Pessoal - The Machine** e as de trabalho, em **Trabalho - The Machine**. Você pode renomear essas listas. Uma tarefa cuja área ainda não está definida vai para Trabalho e é movida quando a área é definida.

O conteúdo das mensagens da tarefa continua aqui. Mover uma cópia para outra lista mantém o vínculo, desde que as notas dela continuem com esse link.

- Marcar uma tarefa como **Feito** ou **Não precisa** aqui conclui a tarefa no Google Tasks, inclusive as tarefas que você criou e concluiu por conta própria. **Desfazer** reabre a tarefa lá. Nada é excluído do Google Tasks.
- Excluir uma cópia no Google Tasks encerra a tarefa aqui como **Não precisa**, com a opção de **Desfazer**.
- Concluir uma tarefa no Google Tasks encerra a tarefa aqui, assim como acontece com as tarefas que você criou.

Quando vários apps de tarefas estão conectados (Google Tasks e Todoist, ou duas contas do Google Tasks), cada app recebe todas as tarefas. Concluir uma tarefa em um app encerra a tarefa aqui e também as cópias nos outros apps.

Para parar isso, desative **Pode fazer coisas** em **Detalhes**. Suas tarefas ainda serão importadas. Se ativar de novo, só o que você decidir a partir daí será enviado para o Google Tasks.

## Conectar

Em **Conexões**, toque em **+ Adicionar**, escolha Google Tasks, toque em **Fazer login com o Google** e autorize o acesso às suas tarefas. O Google pede essa autorização separadamente, somente quando você adiciona o Google Tasks. No seu primeiro login no Google, ela nunca é incluída. Se você não autorizar, nada mais muda: Gmail e Calendário continuam conectados como antes. Se você executa a The Machine por conta própria, primeiro vincule-a à sua conta.

## Remover

Em **Conexões**, abra o Google Tasks e toque em **Detalhes** e depois em **Desconectar**. Isso remove somente o acesso às suas tarefas: Gmail e Calendário continuam conectados. As tarefas já importadas continuam aqui, e suas listas do Google Tasks permanecem como estão.
