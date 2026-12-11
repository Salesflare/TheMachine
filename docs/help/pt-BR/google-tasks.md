---
title: Google Tasks
area: connections
summary: Traga suas tarefas abertas do Google Tasks para a The Machine e veja suas tarefas por lá também. O que você concluir em um dos dois lugares será concluído nos dois.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: a959c08df30d0958
---
## Mover suas tarefas

Conecte o Google Tasks para importar as tarefas abertas das suas listas. Os títulos e as datas de vencimento também são importados. Cada tarefa vai para Trabalho ou Pessoal, de acordo com o assunto, como uma tarefa que você adiciona. Uma tarefa que você colocar em **Trabalho - The Machine** ou **Pessoal - The Machine** vai para essa área, e o cartão dela mostra **Trabalho e pessoal**. Tarefas concluídas recentemente ficam guardadas como referência e não viram tarefas.

Mova uma tarefa entre essas duas listas e a tarefa correspondente também será movida. O Google Tasks nunca é compartilhado com um Fleet de Trabalho.

Listas grandes podem levar algumas rodadas para serem importadas. Quando a importação terminar, **Atividade** mostra quantas tarefas foram importadas. Depois disso, novas tarefas e tarefas com vencimento hoje ou atrasadas há pouco são importadas conforme se tornam relevantes. Uma tarefa criada a partir de uma mensagem do Gmail inclui um link para ela. Se essa conversa já tiver uma tarefa em aberto do mesmo endereço do Gmail, a nova tarefa será adicionada a ela.

## O que continua sincronizado

- Concluir uma tarefa no Google Tasks conclui a tarefa aqui. **Desfazer** reabre a tarefa.
- Reabrir uma tarefa no Google Tasks pode reabrir a tarefa aqui. As alterações no título ou na data de vencimento de uma tarefa aberta também aparecem aqui.
- Se você mudar uma tarefa para uma data posterior, ela será adiada até lá. Se mudar para hoje ou uma data anterior, uma tarefa adiada voltará. Uma tarefa com **Enviar mais tarde** mantém o horário.
- Excluir uma das suas tarefas no Google Tasks encerra o vínculo, mas mantém a tarefa aqui.

## Suas tarefas no Google Tasks

Suas tarefas em aberto também aparecem no Google Tasks, inclusive as adiadas e as que estão aguardando, com a data de vencimento e um link para a tarefa na The Machine nas notas da tarefa: as pessoais ficam em uma lista chamada **Pessoal - The Machine**, e as de trabalho, em **Trabalho - The Machine**. Você pode renomear essas listas. Uma tarefa cuja área ainda não está definida vai para Trabalho e muda de área quando ela for definida.

As cópias seguem a mesma ordem das suas tarefas na The Machine: primeiro as que precisam da sua atenção, depois as que estão aguardando e, por fim, as adiadas, cada uma com a data em que volta. Se você arrastar uma tarefa para outro lugar, ela fica lá até a ordem mudar na The Machine.

Quando você adia uma tarefa, a cópia continua aberta e passa para o dia em que ela volta. Quando ela fica aguardando outras pessoas, a cópia passa para a data em que é hora de fazer follow-up. O prazo original continua na tarefa da The Machine. As notas da cópia incluem uma linha **Abrir na The Machine**, além de qualquer outra coisa que você tenha adicionado.

Uma cópia retida para uma notificação agendada continua aberta e fica com essa data até a tarefa ser concluída ou a retenção terminar. Caso contrário, uma tarefa que parece concluída é marcada como feita no Google Tasks e reaberta se voltar. Um novo título aqui também é atualizado na cópia, a menos que você tenha alterado o título no Google Tasks desde então. Nesse caso, vale o título que você definiu lá.

O conteúdo das mensagens da tarefa continua aqui. Mover uma cópia para outra lista mantém o vínculo, desde que as notas continuem incluindo esse link.

- Marcar como Feito ou Não precisa aqui conclui a tarefa no Google Tasks, inclusive as suas próprias tarefas quando você as conclui. **Desfazer** reabre a tarefa lá. Nada é excluído no Google Tasks.
- Excluir uma cópia no Google Tasks conclui a tarefa correspondente aqui como Não precisa, e você pode usar **Desfazer**.
- Marcar uma tarefa como Feito no Google Tasks conclui a tarefa correspondente aqui, como acontece com as suas próprias tarefas.

Quando você conecta vários apps de tarefas, como Google Tasks e Todoist ou duas contas do Google Tasks, cada um recebe todas as tarefas. Concluir uma tarefa em um app conclui a tarefa aqui e também as cópias nos outros apps.

Para interromper isso, desative **Adicionar e concluir tarefas** em **Detalhes**. Suas tarefas continuarão sendo importadas. Se ativar de novo, só o que você decidir a partir daí será enviado para o Google Tasks.

## Conectar

Em **Conexões**, toque em **+ Adicionar**, escolha Google Tasks, toque em **Fazer login com o Google** e autorize o acesso às suas tarefas. O Google solicita essa autorização por conta própria, somente quando você adiciona o Google Tasks. No primeiro login com o Google, essa permissão nunca é incluída. Se você não autorizar, nada mais muda: o Gmail e o Calendar continuam conectados como estão. Se você executa a The Machine por conta própria, primeiro conecte-a à sua conta.

## Remover

Em **Conexões**, abra o Google Tasks, toque em **Detalhes** e depois em **Desconectar**. Isso remove apenas o acesso às suas tarefas. O Gmail e o Calendar continuam conectados. As tarefas já importadas continuam aqui, e suas listas do Google Tasks permanecem como estão.
