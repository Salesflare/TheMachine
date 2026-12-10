---
title: Google Tasks
area: connections
summary: Traga suas tarefas abertas do Google Tasks para a The Machine e veja suas tarefas por lá também. O que for concluído de um lado fica concluído nos dois.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 1f99fc56da4a1429
---
## Mova suas tarefas

Conecte o Google Tasks para trazer as tarefas em aberto das suas listas. Os títulos e prazos vêm junto. Cada tarefa vai para Trabalho ou Pessoal, conforme o assunto, assim como uma tarefa que você adiciona. Uma tarefa que você coloca em **Trabalho - The Machine** ou **Pessoal - The Machine** vai para essa área, e o cartão mostra **Trabalho e pessoal**. Tarefas concluídas recentemente ficam para dar contexto e não viram tarefas para fazer.

Mova uma tarefa entre essas duas listas e a tarefa correspondente também muda de área. O Google Tasks nunca é compartilhado com um Fleet de Trabalho.

Listas grandes podem levar algumas rodadas para importar. **Atividade** mostra quantas tarefas foram importadas quando o processo termina. Depois disso, novas tarefas e tarefas que vencem hoje ou estão atrasadas há pouco são importadas conforme necessário. Uma tarefa criada a partir de uma mensagem do Gmail inclui um link para ela. Se essa conversa já tiver uma tarefa em aberto do mesmo endereço do Gmail, a nova tarefa é adicionada a ela.

## O que continua sincronizado

- Marcar uma tarefa como concluída no Google Tasks conclui a tarefa aqui. **Desfazer** reabre a tarefa.
- Reabrir uma tarefa no Google Tasks pode reabrir a tarefa aqui. As alterações no título ou no prazo de uma tarefa em aberto também aparecem aqui.
- Mover uma tarefa para um dia mais adiante adia a tarefa correspondente até essa data. Mover para hoje ou antes faz uma tarefa adiada voltar. Uma tarefa com a opção Enviar mais tarde mantém o horário definido.
- Excluir uma das suas tarefas no Google Tasks encerra o vínculo, mas mantém a tarefa aqui.

## Suas tarefas no Google Tasks

Suas tarefas em aberto também aparecem no Google Tasks, inclusive as adiadas e as que estão aguardando, com o prazo e um link para a tarefa na The Machine nas notas da tarefa: as pessoais ficam em uma lista chamada **Pessoal - The Machine** e as de trabalho, em **Trabalho - The Machine**. Você pode renomear essas listas. Uma tarefa cuja área ainda não está definida vai para Trabalho e muda de área quando isso for definido.

As cópias seguem a mesma ordem das suas tarefas na The Machine: primeiro as que precisam da sua atenção, depois as que estão aguardando e, por fim, as adiadas, cada uma com a data em que volta. Se você arrastar uma cópia para outro lugar, ela fica lá até a ordem na The Machine mudar.

Quando você adia uma tarefa, a cópia continua em aberto e passa para o dia em que ela volta. Quando ela está aguardando outras pessoas, a cópia passa para o momento de fazer follow-up. O prazo original continua na tarefa da The Machine. As notas de uma cópia incluem uma linha **Abrir na The Machine**, além de qualquer coisa que você tenha adicionado.

Uma tarefa que parece concluída é marcada como concluída no Google Tasks e volta a ficar em aberto se reaparecer. Um novo título definido aqui também é atualizado na cópia, a menos que você tenha alterado o título no Google Tasks nesse meio-tempo. Nesse caso, vale o título que você definiu lá.

As mensagens da tarefa continuam aqui. Mover uma cópia para outra lista mantém o vínculo, desde que as notas continuem incluindo o link.

- Marcar como Feito ou Não precisa aqui conclui a tarefa no Google Tasks, inclusive as suas próprias tarefas quando você as conclui. **Desfazer** reabre a tarefa lá. Nada é excluído do Google Tasks.
- Excluir uma cópia no Google Tasks conclui a tarefa correspondente aqui como Não precisa, com a opção **Desfazer**.
- Marcar uma tarefa como concluída no Google Tasks conclui a tarefa correspondente aqui, assim como acontece com as suas próprias tarefas.

Quando vários apps de tarefas estão conectados (Google Tasks e Todoist, ou duas contas do Google Tasks), todos recebem cada tarefa. Marcar uma tarefa como concluída em um app conclui a tarefa aqui e também as cópias nos outros apps.

Para interromper isso, desative **Adicionar e concluir tarefas** em **Detalhes**. Suas tarefas ainda serão importadas. Quando você ativar a opção novamente, só o que decidir a partir daí será enviado ao Google Tasks.

## Conecte o Google Tasks

Em **Conexões**, pressione **+ Adicionar**, escolha Google Tasks, depois **Fazer login com o Google** e permita o acesso às suas tarefas. O Google só pede essa permissão quando você adiciona o Google Tasks. No primeiro login com o Google, ela nunca é incluída. Se você não permitir, nada mais muda: o Gmail e o Calendar continuam conectados como antes. Se você mesmo executa a The Machine, conecte-a à sua conta primeiro.

## Remova o Google Tasks

Em **Conexões**, abra o Google Tasks, depois **Detalhes** e **Desconectar**. Isso remove apenas o acesso às suas tarefas: o Gmail e o Calendar continuam conectados. As tarefas que já foram importadas continuam aqui, e suas listas do Google Tasks permanecem como estão.
