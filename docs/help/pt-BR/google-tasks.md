---
title: Google Tasks
area: connections
summary: Suas tarefas em aberto do Google Tasks também aparecem na The Machine. O que você concluir em um lugar fica concluído nos dois.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 2a81cd677571f29e
---
## Mover suas tarefas

Conecte o Google Tasks para importar as tarefas em aberto das suas listas. Os títulos e as datas de vencimento vêm junto. Cada tarefa vai para Trabalho ou Pessoal, dependendo do assunto, assim como uma tarefa que você adiciona. Uma tarefa que você colocar em **Trabalho - The Machine** ou **Pessoal - The Machine** vai para essa área, e o cartão mostra **Trabalho e pessoal**. Tarefas concluídas recentemente ficam guardadas como contexto e não viram tarefas.

Mova uma tarefa entre essas duas listas para mover a tarefa correspondente também. O Google Tasks nunca é compartilhado com um Fleet de Trabalho.

Listas grandes podem levar algumas etapas para importar. **Atividade** mostra quantas tarefas foram importadas quando o processo termina. Depois disso, novas tarefas e tarefas com vencimento hoje ou atrasadas recentemente são importadas conforme necessário. Uma tarefa criada a partir de uma mensagem do Gmail tem um link para ela. Se essa conversa já tiver uma tarefa em aberto do mesmo endereço do Gmail, a nova tarefa é adicionada a ela.

## O que continua sincronizado

- Marcar uma tarefa como concluída no Google Tasks conclui a tarefa aqui. **Desfazer** traz a tarefa de volta.
- Reabrir uma tarefa no Google Tasks pode reabrir a tarefa aqui. Alterações no título ou na data de vencimento de uma tarefa em aberto também aparecem aqui.
- Mover uma tarefa para um dia futuro adia a tarefa correspondente até essa data. Mover para hoje ou para uma data anterior traz de volta uma tarefa adiada. Uma tarefa com **Enviar mais tarde** mantém o horário.
- Excluir uma das suas tarefas no Google Tasks encerra o vínculo e mantém a tarefa aqui.

## Suas tarefas no Google Tasks

Suas tarefas em aberto também aparecem no Google Tasks, inclusive as adiadas e as que estão aguardando, com a data de vencimento e um link para a tarefa na The Machine nas notas da tarefa: as pessoais em uma lista chamada **Pessoal - The Machine** e as de trabalho em **Trabalho - The Machine**. Você pode renomear essas listas. Uma tarefa cuja área ainda não está definida vai para Trabalho e muda de área quando isso for definido.

As cópias seguem a mesma ordem das suas tarefas na The Machine: primeiro as que precisam da sua atenção, depois as que estão aguardando e, por fim, as adiadas, cada uma com a data em que volta. Arraste uma para outro lugar e ela fica lá até a ordem na The Machine mudar.

Quando você adia uma tarefa, a cópia continua em aberto e vai para o dia em que ela volta. Quando ela fica aguardando outras pessoas, a cópia vai para a data em que é hora de acompanhar. O prazo original continua na tarefa na The Machine. As notas da cópia têm uma linha **Abrir na The Machine**, além do que você adicionou.

O Google Tasks mantém apenas o dia. Se você mesmo mover uma cópia para um dia futuro, a tarefa e as outras cópias dela também mudam. Uma data definida pela The Machine nunca conta como um novo adiamento.

Uma cópia que está aguardando uma notificação agendada continua em aberto e fica com essa data até a tarefa ser concluída ou o período de espera terminar. Caso contrário, uma tarefa que parece concluída é marcada como concluída no Google Tasks e reabre se voltar. Um novo título definido aqui também aparece na cópia, a menos que você tenha alterado o título no Google Tasks desde então. Nesse caso, vale o título que você definiu lá.

O conteúdo das mensagens da tarefa continua aqui. Mover uma cópia para outra lista mantém o link, desde que as notas continuem com esse link.

- Marcar uma tarefa como Feito ou Não precisa aqui conclui a tarefa no Google Tasks, inclusive as suas próprias tarefas quando você as conclui. **Desfazer** reabre a tarefa lá. Nada é excluído no Google Tasks.
- Excluir uma cópia no Google Tasks conclui a tarefa aqui como Não precisa, com **Desfazer**.
- Marcar uma tarefa como concluída no Google Tasks conclui a tarefa aqui, assim como acontece com as suas próprias tarefas.

Quando há vários apps de tarefas conectados (Google Tasks e Todoist, ou duas contas do Google Tasks), cada um recebe todas as tarefas. Concluir uma tarefa em um app conclui a tarefa aqui e também as cópias dela nos outros apps.

Para interromper isso, desative **Adicionar e concluir tarefas** em **Detalhes**. Suas tarefas continuarão sendo importadas. Ao ativar de novo, só o que você decidir a partir daí vai para o Google Tasks.

## Conectar

Em **Conexões**, toque em **+ Adicionar**, escolha Google Tasks e depois **Fazer login com o Google**. Em seguida, permita o acesso às suas tarefas. O Google solicita essa permissão separadamente, só quando você adiciona o Google Tasks. No primeiro login com o Google, ela nunca é incluída. Se você não permitir, nada mais muda: o Gmail e o Calendar continuam conectados como antes. Se você executa a The Machine por conta própria, vincule sua conta a ela primeiro.

## Desconectar

Em **Conexões**, abra o Google Tasks, depois **Detalhes** e **Desconectar**. Isso remove apenas o acesso às suas tarefas. O Gmail e o Calendar continuam conectados. As tarefas já importadas continuam aqui, e suas listas do Google Tasks permanecem como estão.
