---
title: Microsoft To Do
area: connections
summary: Traga suas tarefas em aberto do Microsoft To Do para a The Machine e veja suas tarefas lá também. O que for concluído em um lado fica concluído nos dois.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 33d930e60f0cf7a8
---
## Transfira suas tarefas

Conecte o Microsoft To Do para trazer as tarefas em aberto das suas listas. Não é preciso exportá-las antes. Os títulos e prazos vêm junto. As listas compartilhadas ficam de fora. Cada tarefa vai para Trabalho ou Pessoal, de acordo com o assunto, assim como uma tarefa que você adiciona. Uma tarefa que você coloca em **Trabalho - The Machine** ou **Pessoal - The Machine** vai para essa área. As tarefas concluídas recentemente são mantidas como contexto e não viram tarefas.

Mova uma tarefa entre essas duas listas e a tarefa correspondente também será movida. O Microsoft To Do nunca é compartilhado com um Fleet de Trabalho.

Listas grandes podem levar algumas etapas para serem importadas. **Atividade** mostra quantas tarefas chegaram quando a importação termina. Depois disso, novas tarefas e tarefas com prazo para hoje ou vencidas recentemente são importadas conforme necessário. Um e-mail sinalizado leva de volta ao Outlook. Se a mesma conversa já tiver uma tarefa em aberto da sua caixa de e-mail conectada ao Outlook, a tarefa será associada a ela.

## O que fica sincronizado

- Concluir uma tarefa no Microsoft To Do também conclui a tarefa aqui. **Desfazer** restaura a tarefa.
- Reabrir uma tarefa no Microsoft To Do pode reabrir a tarefa aqui. As alterações no título ou no prazo de uma tarefa em aberto também aparecem aqui.
- Adiar uma tarefa para outro dia adia a tarefa correspondente até lá. Mover uma tarefa adiada para hoje ou para uma data anterior faz com que ela volte. Uma tarefa com **Enviar mais tarde** mantém o horário definido.
- Excluir uma das suas tarefas no Microsoft To Do encerra o vínculo e mantém a tarefa aqui.

## Suas tarefas no Microsoft To Do

Suas tarefas em aberto também aparecem no Microsoft To Do, inclusive as adiadas e as que estão aguardando, com o prazo e um link para a tarefa: as pessoais ficam em uma lista chamada **Pessoal - The Machine** e as de trabalho, em **Trabalho - The Machine**. Você pode renomear essas listas. Uma tarefa cuja área ainda não está definida vai para Trabalho e é movida quando a área é identificada.

O conteúdo das mensagens da tarefa fica aqui. Uma lista chamada **The Machine** criada anteriormente passa a se chamar **Trabalho - The Machine**, com as tarefas dela.

O Microsoft To Do não aceita instruções de outros apps. Por isso, as cópias que precisam da sua atenção são marcadas como importantes, mas as que estão aguardando ou adiadas não. Ordene uma lista por importância para vê-las no início. Se você alterar essa configuração, ela será mantida até a tarefa ser movida.

Quando você adia uma tarefa, a cópia continua em aberto e passa para o dia em que ela volta. Quando ela está aguardando outras pessoas, a cópia recebe a categoria **Aguardando** e passa para a data de fazer follow-up. O prazo original continua na tarefa na The Machine. Suas próprias anotações permanecem como você as escreveu.

Se você mover uma cópia para uma data posterior, a tarefa e as outras cópias também serão movidas. Uma data definida pela The Machine nunca conta como um novo adiamento.

Uma cópia retida para uma notificação agendada continua em aberto e fica nessa data até a tarefa ser concluída ou a retenção terminar. Caso contrário, uma tarefa que parecer concluída será marcada como concluída no Microsoft To Do e será reaberta se voltar. Um novo título definido aqui também é aplicado à cópia, a menos que você tenha alterado o título no Microsoft To Do nesse meio-tempo. Nesse caso, vale o seu título.

Se uma dessas listas for compartilhada, nenhuma cópia será enviada para ela. Mover uma cópia para outra lista sua que não seja compartilhada mantém o vínculo. Mover uma tarefa para uma lista compartilhada ou compartilhar a lista impede que sua Machine faça alterações nela.

- Marcar uma tarefa como concluída ou como não necessária aqui conclui a tarefa no Microsoft To Do, inclusive as suas próprias tarefas quando você as conclui. **Desfazer** reabre a tarefa lá. Suas próprias tarefas nunca são excluídas do Microsoft To Do. O Microsoft To Do não consegue mover uma tarefa entre listas. Por isso, quando uma cópia muda de área, ela é criada de novo na outra lista e a cópia antiga é removida. Uma cópia à qual você adicionou anotações, um lembrete ou um arquivo permanece onde está.
- Excluir uma cópia no Microsoft To Do conclui a tarefa correspondente aqui como não necessária, com **Desfazer**.
- Concluir uma tarefa no Microsoft To Do também conclui a tarefa correspondente aqui, assim como acontece com as suas próprias tarefas.

Quando vários apps de tarefas estão conectados, como o Microsoft To Do e o Todoist, ou duas contas do Microsoft To Do, todos recebem cada tarefa. Concluir uma tarefa em um app também conclui a tarefa aqui e as cópias nos outros apps.

Para interromper isso, desative **Adicionar e concluir tarefas** em **Detalhes**. Suas tarefas ainda serão importadas. Ao ativar novamente, somente as tarefas que você decidir a partir daí serão enviadas para o Microsoft To Do.

## Conecte o app

Em **Conexões**, toque em **+ Adicionar**, escolha Microsoft To Do, toque em **Entrar com a Microsoft** e permita o acesso. Você pode usar uma conta pessoal, de trabalho ou escolar. Não é preciso escolher Trabalho ou Pessoal: o cartão mostra **Trabalho e pessoal**. Em uma Machine hospedada, você também pode encontrá-lo em **Mais fontes**, na página de configuração. Se você mesmo hospeda a The Machine, primeiro conecte-a à sua conta.

## Remova o app

Em **Conexões**, abra o Microsoft To Do, toque em **Detalhes** e depois em **Desconectar**. Em uma Machine hospedada, toque em **Remover** na página de configuração. As tarefas que já foram importadas continuam aqui, e suas listas do Microsoft To Do permanecem como estão.
