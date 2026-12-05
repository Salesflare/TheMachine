---
title: Microsoft To Do
area: connections
summary: Traga suas tarefas em aberto do Microsoft To Do para a The Machine e veja suas tarefas por lá também. O que for concluído em um dos apps também será concluído no outro.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: db9c2aa2e6a13624
---
## Mova suas tarefas

Conecte o Microsoft To Do para importar as tarefas em aberto das suas listas. Não é preciso exportá-las antes. Os títulos e as datas de vencimento também são importados. As listas compartilhadas ficam de fora. Cada tarefa vai para Trabalho ou Pessoal, conforme o assunto, assim como uma tarefa que você adiciona. Uma tarefa que você coloca em **Trabalho - The Machine** ou **Pessoal - The Machine** vai para essa área. As tarefas concluídas recentemente são mantidas como contexto e não viram tarefas.

Mova uma tarefa entre essas duas listas e a tarefa correspondente também será movida. O Microsoft To Do nunca é compartilhado com um Fleet de Trabalho.

Listas grandes podem levar algumas rodadas para serem importadas. Quando a importação terminar, **Atividade** mostra quantas tarefas foram importadas. Depois disso, novas tarefas e tarefas que vencem hoje ou estão atrasadas há pouco tempo são importadas conforme necessário. Um e-mail sinalizado leva de volta ao Outlook. Se a mesma conversa já tiver uma tarefa em aberto da sua caixa de e-mail do Outlook conectada, a tarefa será vinculada a ela.

## O que fica sincronizado

- Concluir uma tarefa no Microsoft To Do também conclui a tarefa aqui. **Desfazer** reabre a tarefa.
- Reabrir uma tarefa no Microsoft To Do pode reabrir a tarefa aqui. As alterações no título ou na data de vencimento de uma tarefa em aberto também aparecem aqui.
- Adiar uma tarefa para um dia posterior adia a tarefa correspondente até lá. Mover uma tarefa para hoje ou para uma data anterior traz de volta uma tarefa adiada. Uma tarefa com a opção Enviar mais tarde mantém o horário definido.
- Excluir uma das suas tarefas no Microsoft To Do encerra o vínculo, mas mantém a tarefa aqui.

## Suas tarefas no Microsoft To Do

Suas tarefas em **Para você** também aparecem no Microsoft To Do, com a data de vencimento e um link para a tarefa: as pessoais ficam em uma lista chamada **Pessoal - The Machine** e as de trabalho, em **Trabalho - The Machine**. Você pode renomear essas listas. Uma tarefa cuja área ainda não está definida vai para Trabalho e é movida quando a área é identificada.

As mensagens da tarefa continuam aqui. Uma lista chamada **The Machine** criada anteriormente passa a se chamar **Trabalho - The Machine**, e mantém suas tarefas.

Quando você adia uma tarefa, a cópia continua em aberto e é movida para o dia em que ela volta. Quando a tarefa está aguardando outras pessoas, a cópia recebe a categoria **Aguardando** e é movida para a data de acompanhamento. A data de vencimento original da tarefa continua em uma linha “Prazo” nas notas da tarefa, a menos que as notas tenham formatação. Nesse caso, elas nunca são alteradas. De volta ao **Para você**, só vão as tarefas adicionadas pela sua Machine.

Se uma dessas listas for compartilhada, nenhuma cópia será enviada para lá. Mover uma cópia para outra das suas listas não compartilhadas mantém o vínculo. Mover uma tarefa para uma lista compartilhada, ou compartilhar a lista dela, impede que sua Machine a altere.

- Marcar uma tarefa como Feito ou Não precisa aqui também conclui a tarefa no Microsoft To Do, inclusive as suas próprias tarefas quando você as conclui. **Desfazer** reabre a tarefa lá. Suas próprias tarefas nunca são excluídas do Microsoft To Do. O Microsoft To Do não permite mover uma tarefa entre listas. Por isso, uma cópia que muda de área é criada de novo na outra lista, e a cópia antiga é removida. Uma cópia à qual você adicionou notas, um lembrete ou um arquivo fica onde está.
- Excluir uma cópia no Microsoft To Do conclui a tarefa correspondente aqui como Não precisa, com a opção **Desfazer**.
- Concluir uma tarefa no Microsoft To Do também conclui a tarefa correspondente aqui, assim como acontece com as suas próprias tarefas.

Quando vários apps de tarefas estão conectados (Microsoft To Do e Todoist, ou duas contas do Microsoft To Do), cada um recebe todas as tarefas. Concluir uma tarefa em um app também conclui a tarefa aqui e suas cópias nos outros apps.

Para interromper isso, desative **Adicionar e concluir tarefas** em **Detalhes**. Suas tarefas ainda serão importadas. Quando você ativar a opção de novo, só o que decidir a partir daí irá para o Microsoft To Do.

## Conecte o app

Em **Conexões**, toque em **+ Adicionar**, escolha Microsoft To Do, toque em **Entrar com a Microsoft** e permita o acesso. Você pode usar uma conta pessoal, de trabalho ou escolar. Não é preciso escolher entre Trabalho e Pessoal: o cartão mostra **Trabalho e pessoal**. Em uma Machine hospedada, você também pode encontrar o app em **Mais fontes**, na página de configuração. Se você hospeda a sua própria Machine, primeiro conecte-a à sua conta.

## Remova o app

Em **Conexões**, abra o Microsoft To Do e toque em **Detalhes** e **Desconectar**. Em uma Machine hospedada, use **Remover** na página de configuração. As tarefas já importadas continuam aqui, e suas listas do Microsoft To Do permanecem como estão.
