---
title: Google Tasks
area: connections
summary: Traga suas tarefas em aberto do Google Tasks para a The Machine e veja suas tarefas lá também. O que você concluir em um lugar fica concluído nos dois.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: b02c4e22d47cc0d1
---
## Mover suas tarefas

Conecte o Google Tasks para importar as tarefas em aberto das suas listas, com títulos e prazos. Cada tarefa vai para Trabalho ou Pessoal, conforme o assunto, assim como as tarefas que você adiciona. Uma tarefa que você colocar em **Trabalho - The Machine** ou **Pessoal - The Machine** vai para essa área, e o cartão dela mostra **Trabalho e pessoal**. As tarefas concluídas recentemente são mantidas como contexto e não viram tarefas.

Mova uma tarefa entre essas duas listas e a tarefa correspondente também será movida. O Google Tasks nunca é compartilhado com um Fleet de Trabalho.

Listas grandes podem levar algumas rodadas para importar. Quando a importação terminar, **Atividade** mostra quantas tarefas foram importadas. Depois disso, novas tarefas e tarefas com vencimento hoje ou atrasadas há pouco tempo são importadas quando forem relevantes. Uma tarefa criada a partir de uma mensagem do Gmail leva de volta a ela. Se a conversa já tiver uma tarefa em aberto do mesmo endereço do Gmail, a nova tarefa será vinculada a ela.

## O que fica em sincronia

- Concluir uma tarefa no Google Tasks conclui a tarefa correspondente aqui. **Desfazer** reabre a tarefa.
- Reabrir uma tarefa no Google Tasks pode reabrir a tarefa correspondente aqui. As alterações no título ou no prazo de uma tarefa em aberto também aparecem aqui.
- Excluir uma das suas tarefas no Google Tasks encerra o vínculo e mantém a tarefa aqui.

## Suas tarefas no Google Tasks

Suas tarefas em **Para você** também aparecem no Google Tasks, com o prazo e um link para a tarefa aqui nas notas da tarefa: as pessoais ficam na lista **Pessoal - The Machine** e as de trabalho, em **Trabalho - The Machine**. Você pode renomear essas listas. Uma tarefa cuja área ainda não esteja definida vai para Trabalho e é movida quando a área for identificada.

As mensagens da tarefa ficam aqui. Mover uma cópia para outra lista mantém o vínculo, desde que as notas continuem com esse link.

- Marcar uma tarefa como Feito ou Não precisa aqui conclui a tarefa no Google Tasks, inclusive as tarefas que você mesmo fecha. **Desfazer** reabre a tarefa lá. Nada é excluído no Google Tasks.
- Excluir uma cópia no Google Tasks marca a tarefa correspondente aqui como Não precisa, com a opção **Desfazer**.
- Concluir uma tarefa no Google Tasks conclui a tarefa correspondente aqui, assim como acontece com as suas próprias tarefas.

Quando há vários apps de tarefas conectados, como Google Tasks e Todoist, ou duas contas do Google Tasks, cada um recebe todas as tarefas. Concluir uma tarefa em um app conclui a tarefa aqui e também as cópias nos outros apps.

Para parar essa sincronização, desative **Adicionar e concluir tarefas** em **Detalhes**. Suas tarefas ainda serão importadas. Se você ativar a opção novamente, só o que decidir a partir daí será enviado ao Google Tasks.

## Conectar

Em **Conexões**, toque em **+ Adicionar**, escolha Google Tasks, depois **Fazer login com o Google** e permita o acesso às suas tarefas. O Google solicita essa permissão por conta própria, somente quando você adiciona o Google Tasks. O primeiro login na sua conta do Google não inclui essa permissão. Se você não permitir, nada mais muda: o Gmail e o Calendar continuam conectados como antes. Se você executa a The Machine por conta própria, conecte-a à sua conta primeiro.

## Remover

Em **Conexões**, abra o Google Tasks, depois **Detalhes** e **Desconectar**. Isso remove apenas o acesso às suas tarefas. O Gmail e o Calendar continuam conectados. As tarefas já importadas continuam aqui, e suas listas do Google Tasks permanecem como estão.
