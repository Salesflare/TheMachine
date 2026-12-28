---
title: Google Tasks
area: connections
summary: Traga suas tarefas em aberto do Google Tasks para a The Machine e veja suas tarefas lá também. O que for concluído em um lugar também será concluído no outro.
covers: connector:google_tasks
code: connectors/google_tasks.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 1c28cc1a53d36d91
---
## Mova suas tarefas

Conecte o Google Tasks para trazer as tarefas em aberto das suas listas. Os títulos e as datas de vencimento também vêm junto. Cada tarefa vai para Trabalho ou Pessoal, de acordo com o assunto, como uma tarefa que você adiciona. Uma tarefa que você colocar em **Work - The Machine** ou **Personal - The Machine** vai para essa área, e o cartão dela mostra **Trabalho e pessoal**. Tarefas concluídas recentemente são mantidas como contexto e não viram tarefas.

Mova uma tarefa entre essas duas listas e a tarefa correspondente também será movida. O Google Tasks nunca é compartilhado com um Fleet de Trabalho.

Listas grandes podem levar algumas rodadas para serem importadas. **Atividade** mostra quantas tarefas chegaram quando a importação termina. Depois disso, novas tarefas e tarefas que vencem hoje ou estão vencidas há pouco são importadas quando necessário. Uma tarefa criada a partir de uma mensagem do Gmail tem um link para ela. Se essa conversa já tiver uma tarefa em aberto do mesmo endereço do Gmail, a nova tarefa será adicionada a ela.

## O que fica sincronizado

- Concluir uma tarefa no Google Tasks conclui a tarefa correspondente aqui. **Desfazer** restaura a tarefa.
- Reabrir uma tarefa no Google Tasks pode reabrir a tarefa correspondente aqui. Alterações no título ou na data de vencimento de uma tarefa em aberto também aparecem aqui.
- Adiar uma tarefa para outro dia adia a tarefa correspondente até essa data. Mover uma tarefa para hoje ou antes disso faz uma tarefa adiada voltar. Uma tarefa com **Enviar mais tarde** mantém o horário.
- Excluir uma das suas tarefas no Google Tasks encerra o vínculo e mantém a tarefa aqui.

## Suas tarefas no Google Tasks

Suas tarefas em aberto também aparecem no Google Tasks, incluindo as adiadas e as que estão aguardando, com a data de vencimento e um link para a tarefa correspondente nas notas: as pessoais em uma lista chamada **Personal - The Machine**, e as de trabalho em **Work - The Machine**. Você pode renomear essas listas. Uma tarefa cuja área ainda não está definida vai para Trabalho e é movida quando a área é identificada.

As cópias seguem a mesma ordem das suas tarefas na The Machine: primeiro as que precisam de você, depois as que estão aguardando e, por fim, as adiadas, cada uma com a data em que volta. Se você arrastar uma cópia para outro lugar, ela fica lá até a ordem mudar na The Machine.

Quando você adia uma tarefa, a cópia continua em aberto e vai para o dia em que ela volta. Quando ela está aguardando outras pessoas, a cópia vai para o dia de fazer follow-up. O prazo original continua na tarefa na The Machine. As notas de uma cópia têm uma linha **Open in The Machine**, junto com qualquer outra coisa que você tenha adicionado.

O Google Tasks mantém apenas o dia. Se você mesmo mover uma cópia para outro dia, a tarefa correspondente e as outras cópias também serão movidas. Uma data definida pela The Machine nunca conta como um novo adiamento.

Uma cópia mantida para uma notificação agendada continua em aberto e fica com essa data até a tarefa correspondente ser concluída ou o período de retenção terminar. Caso contrário, uma tarefa que parece concluída é marcada no Google Tasks e volta a ficar em aberto se reaparecer. Um novo título definido aqui também aparece na cópia, a menos que você tenha alterado o título no Google Tasks desde então. Nesse caso, vale o título definido por você lá.

O conteúdo das mensagens da tarefa continua aqui. Mover uma cópia para outra lista mantém o vínculo, desde que as notas dela continuem com esse link.

- Concluir ou marcar como **Não precisa** aqui conclui a tarefa no Google Tasks, inclusive as suas próprias tarefas quando você as conclui. **Desfazer** reabre a tarefa lá. Nada é excluído no Google Tasks.
- Excluir uma cópia no Google Tasks conclui a tarefa correspondente aqui como **Não precisa**, com a opção **Desfazer**.
- Concluir uma tarefa no Google Tasks conclui a tarefa correspondente aqui, assim como acontece com as suas próprias tarefas.

Quando vários apps de tarefas estão conectados, como Google Tasks e Todoist ou duas contas do Google Tasks, cada um recebe todas as tarefas. Concluir uma tarefa em um app conclui a tarefa correspondente aqui e também as cópias nos outros apps.

Para impedir isso, desative **Adicionar e concluir tarefas** em **Detalhes**. Suas tarefas ainda serão importadas. Se você ativar essa opção novamente, só o que você decidir a partir daí será enviado ao Google Tasks.

## Conecte o Google Tasks

Em **Conexões**, abra **Projetos e tarefas**, selecione Google Tasks, toque em **Entrar com o Google** e permita o acesso às suas tarefas. O Google só solicita essa autorização quando você adiciona o Google Tasks. Ela nunca é solicitada no primeiro acesso à sua conta do Google. Se você disser não, nada mais muda: o Gmail e o Google Agenda continuam conectados como antes. Se você roda a The Machine por conta própria, faça primeiro o pareamento dela com sua conta.

## Remova o Google Tasks

Em **Conexões**, abra o Google Tasks, toque em **Detalhes** e em **Desconectar**. Isso remove apenas o acesso às suas tarefas. O Gmail e o Google Agenda continuam conectados. As tarefas que já foram importadas continuam aqui, e suas listas do Google Tasks permanecem como estão.
