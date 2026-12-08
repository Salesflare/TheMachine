---
title: Google Tasks
area: connections
summary: Traga suas tarefas abertas do Google Tasks para a The Machine e veja suas tarefas por lá também. Feito em um lugar vale nos dois.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: b095632d297baaa2
---
## Mova suas tarefas

Conecte o Google Tasks para importar as tarefas abertas das suas listas. Os títulos e as datas de vencimento vêm junto. Cada tarefa vai para Trabalho ou Pessoal, conforme o assunto, como uma tarefa que você adiciona. Uma tarefa que você colocar em **Trabalho - The Machine** ou **Pessoal - The Machine** vai para esse lado, e o cartão mostra **Trabalho e pessoal**. As tarefas concluídas recentemente são mantidas como contexto e não viram tarefas.

Mova uma tarefa entre essas duas listas e a tarefa correspondente também muda de lugar. O Google Tasks nunca é compartilhado com um Fleet de Trabalho.

Listas grandes podem levar algumas rodadas para importar. Quando a importação terminar, **Atividade** mostra quantas tarefas foram importadas. Depois disso, novas tarefas e tarefas com vencimento hoje ou atrasadas há pouco são importadas conforme se tornam relevantes. Uma tarefa criada a partir de uma mensagem do Gmail inclui um link para ela. Se essa conversa já tiver uma tarefa aberta do mesmo endereço do Gmail, a nova tarefa se junta a ela.

## O que fica em sincronia

- Marcar uma tarefa como concluída no Google Tasks também conclui a tarefa aqui. **Desfazer** reabre a tarefa.
- Reabrir uma tarefa no Google Tasks pode reabrir a tarefa aqui. As alterações no título ou na data de vencimento de uma tarefa aberta também aparecem aqui.
- Mover uma tarefa para um dia mais adiante adia a tarefa até lá. Mover para hoje ou para uma data anterior traz de volta uma tarefa adiada. Uma tarefa com **Enviar mais tarde** mantém o horário definido.
- Excluir uma das suas tarefas no Google Tasks encerra o vínculo e mantém a tarefa aqui.

## Suas tarefas no Google Tasks

Suas tarefas abertas também aparecem no Google Tasks, inclusive as adiadas e as que estão aguardando, com a data de vencimento e um link para a tarefa nas notas: as pessoais ficam em uma lista chamada **Pessoal - The Machine**, e as de trabalho, em **Trabalho - The Machine**. Você pode renomear essas listas. Uma tarefa cuja área ainda não está definida vai para Trabalho e muda de lista quando a área for identificada.

As cópias seguem a mesma ordem das suas tarefas na The Machine: primeiro as que precisam da sua atenção, depois as que estão aguardando e, por fim, as adiadas, cada uma com a data em que volta. Arraste uma para outro lugar e ela ficará lá até a ordem mudar na The Machine.

Quando você adia uma tarefa, a cópia continua aberta e muda para o dia em que ela volta. Quando ela fica aguardando outras pessoas, a cópia recebe a linha "Aguardando outras pessoas" nas notas e muda para a data de fazer follow-up. A data de vencimento da tarefa continua nas notas, em uma linha chamada "Prazo". Em **Para você**, só aparecem as tarefas adicionadas pela sua Machine.

Uma tarefa que parece concluída é marcada como concluída no Google Tasks e volta a ficar aberta se reaparecer. Um novo título definido aqui também atualiza a cópia, a menos que você tenha alterado o título no Google Tasks desde então. Nesse caso, a alteração feita lá prevalece.

O conteúdo das mensagens da tarefa continua aqui. Mover uma cópia para outra lista mantém o link, desde que as notas continuem incluindo esse link.

- Marcar uma tarefa como Feito ou Não precisa aqui também conclui a tarefa no Google Tasks, inclusive as tarefas que você criou e conclui por conta própria. **Desfazer** reabre a tarefa lá. Nada é excluído no Google Tasks.
- Excluir uma cópia no Google Tasks conclui a tarefa correspondente aqui como Não precisa. Você pode usar **Desfazer**.
- Marcar uma tarefa como concluída no Google Tasks também conclui a tarefa correspondente aqui, como acontece com as tarefas que você criou.

Quando vários apps de tarefas estão conectados, como Google Tasks e Todoist ou duas contas do Google Tasks, cada um recebe todas as tarefas. Concluir uma tarefa em um app também conclui a tarefa aqui e as cópias nos outros apps.

Para interromper isso, desative **Adicionar e concluir tarefas** em **Detalhes**. Suas tarefas continuarão sendo importadas. Ao ativar de novo, só o que você decidir a partir daí vai para o Google Tasks.

## Conecte o Google Tasks

Em **Conexões**, toque em **+ Adicionar**, escolha Google Tasks, toque em **Fazer login com o Google** e permita o acesso às suas tarefas. O Google pede essa permissão por conta própria, somente quando você adiciona o Google Tasks. Seu primeiro login com o Google nunca inclui essa permissão. Se você não permitir, nada mais muda: o Gmail e o Calendar continuam conectados como antes. Se você executa sua Machine por conta própria, vincule-a à sua conta primeiro.

## Remova o Google Tasks

Em **Conexões**, abra o Google Tasks, toque em **Detalhes** e em **Desconectar**. Isso remove apenas o acesso às suas tarefas. O Gmail e o Calendar continuam conectados. As tarefas já importadas continuam aqui, e suas listas do Google Tasks permanecem como estão.
