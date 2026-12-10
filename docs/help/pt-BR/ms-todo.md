---
title: Microsoft To Do
area: connections
summary: Traga suas tarefas em aberto do Microsoft To Do para a The Machine e veja suas tarefas por lá também. Ao concluir em um dos apps, a tarefa é concluída nos dois.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 9b0bfc5f6eb183b2
---
## Mova suas tarefas

Conecte o Microsoft To Do para trazer as tarefas em aberto das suas próprias listas. Não é preciso exportá-las antes. Os títulos e as datas de vencimento também vêm junto. Listas compartilhadas ficam de fora. Cada tarefa vai para Trabalho ou Pessoal, de acordo com o assunto, como acontece com uma tarefa que você adiciona. Uma tarefa que você coloca em **Trabalho - The Machine** ou **Pessoal - The Machine** vai para essa área. Tarefas concluídas recentemente são mantidas como contexto e não viram tarefas.

Mova uma tarefa entre essas duas listas e a tarefa correspondente também muda de área. O Microsoft To Do nunca é compartilhado com um Fleet de Trabalho.

Listas grandes podem levar algumas sincronizações. Quando a importação terminar, **Atividade** mostra quantas tarefas foram adicionadas. Depois disso, novas tarefas e tarefas que vencem hoje ou estão atrasadas há pouco são importadas quando forem relevantes. Um e-mail sinalizado leva de volta ao Outlook. Se a mesma conversa já tiver uma tarefa em aberto da sua caixa de e-mail conectada do Outlook, a tarefa é vinculada a ela.

## O que fica sincronizado

- Ao concluir uma tarefa no Microsoft To Do, a tarefa correspondente é concluída aqui. **Desfazer** faz com que ela volte a ficar em aberto.
- Reabrir uma tarefa no Microsoft To Do pode reabrir a tarefa correspondente aqui. As alterações no título ou na data de vencimento de uma tarefa em aberto também aparecem aqui.
- Adiar uma tarefa para um dia mais tarde adia a tarefa correspondente até esse dia. Se você mudar a tarefa para hoje ou uma data anterior, ela volta a ficar em aberto. Uma tarefa com envio mais tarde mantém o horário.
- Excluir uma das suas tarefas no Microsoft To Do encerra o vínculo, mas mantém a tarefa aqui.

## Suas tarefas no Microsoft To Do

Suas tarefas em aberto também aparecem no Microsoft To Do, incluindo as adiadas e as que estão aguardando, com a data de vencimento e um link para a tarefa correspondente: as tarefas pessoais ficam em uma lista chamada **Pessoal - The Machine**, e as de trabalho, em **Trabalho - The Machine**. Você pode renomear essas listas. Uma tarefa cuja área ainda não está definida vai para Trabalho e muda de área quando ela for identificada.

As mensagens da tarefa ficam aqui. Uma lista chamada **The Machine** que já existia passa a se chamar **Trabalho - The Machine**, junto com as tarefas dela.

O Microsoft To Do não aceita instruções de outros apps, então as cópias que precisam da sua atenção são marcadas como importantes, e as que estão aguardando ou adiadas não. Ordene uma lista por importância para vê-las no topo. Se você mudar essa ordem manualmente, ela será mantida até a tarefa mudar de área.

Quando você adia uma tarefa, a cópia continua em aberto e passa para o dia em que ela volta. Quando a tarefa está aguardando outras pessoas, a cópia recebe a categoria **Aguardando** e passa para o dia em que é hora de retomar o assunto. O prazo original continua na tarefa da The Machine. Suas notas permanecem como você escreveu.

Uma tarefa que parece concluída é marcada como concluída no Microsoft To Do e volta a ficar em aberto se reaparecer. Um novo título que você definir aqui também aparece na cópia, a menos que você tenha alterado o título no Microsoft To Do desde então. Nesse caso, vale o título que você definiu lá.

Se uma dessas listas for compartilhada, nenhuma cópia será enviada para ela. Mover uma cópia para outra lista sua que não seja compartilhada mantém o vínculo. Mover uma tarefa para uma lista compartilhada, ou compartilhar a lista em que ela está, impede que sua Machine faça alterações nela.

- Concluir uma tarefa ou marcar **Não precisa** aqui conclui a tarefa no Microsoft To Do, inclusive as suas próprias tarefas quando você as conclui manualmente. **Desfazer** faz com que ela volte a ficar em aberto por lá. Suas próprias tarefas nunca são excluídas do Microsoft To Do. O Microsoft To Do não consegue mover uma tarefa entre listas, então, quando uma cópia muda de área, ela é criada novamente na outra lista e a cópia antiga é removida. Uma cópia à qual você adicionou notas, um lembrete ou um arquivo permanece onde está.
- Excluir uma cópia no Microsoft To Do conclui a tarefa correspondente aqui como **Não precisa**, com a opção **Desfazer**.
- Concluir uma tarefa no Microsoft To Do conclui a tarefa correspondente aqui, assim como acontece com as suas próprias tarefas.

Quando vários apps de tarefas estão conectados, como o Microsoft To Do e o Todoist ou duas contas do Microsoft To Do, cada um recebe todas as tarefas. Concluir uma tarefa em um app conclui a tarefa aqui e também as cópias nos outros apps.

Para interromper isso, desative **Adicionar e concluir tarefas** em **Detalhes**. Suas tarefas continuarão sendo importadas. Quando você ativar essa opção novamente, só o que decidir a partir daí será enviado ao Microsoft To Do.

## Conecte o app

Em **Conexões**, toque em **+ Adicionar**, escolha Microsoft To Do, toque em **Entrar com a Microsoft** e autorize o acesso. Você pode usar uma conta pessoal, profissional ou escolar. Não é preciso escolher Trabalho ou Pessoal: o cartão mostra **Trabalho e pessoal**. Em uma Machine hospedada, você também pode encontrar o app em **Mais fontes** na página de configuração. Se você hospeda a The Machine por conta própria, primeiro conecte-a à sua conta.

## Remova o app

Em **Conexões**, abra o Microsoft To Do, toque em **Detalhes** e depois em **Desconectar**. Em uma Machine hospedada, toque em **Remover** na página de configuração. As tarefas que já foram importadas continuam aqui, e suas listas do Microsoft To Do permanecem como estão.
