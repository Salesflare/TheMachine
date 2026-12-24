---
title: Microsoft To Do
area: connections
summary: Traga suas tarefas em aberto do Microsoft To Do para a The Machine e veja suas tarefas por lá também. Ao concluir em um dos apps, elas ficam concluídas nos dois.
covers: connector:ms_todo
code: connectors/ms_todo.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 59997092f0868d94
---
## Transfira suas tarefas

Conecte o Microsoft To Do para importar as tarefas em aberto das suas próprias listas. Não precisa exportá-las antes. Os títulos e as datas de vencimento vêm junto. Listas compartilhadas ficam de fora. Cada tarefa vai para Trabalho ou Pessoal, conforme o assunto, como uma tarefa que você adiciona. Uma tarefa colocada em **Trabalho - The Machine** ou **Pessoal - The Machine** vai para essa área. Tarefas concluídas recentemente são mantidas para dar contexto e não viram tarefas.

Mova uma tarefa entre essas duas listas e a tarefa correspondente também muda de área. O Microsoft To Do nunca é compartilhado com um Fleet de Trabalho.

Listas grandes podem levar algumas rodadas para importar. Quando a importação terminar, **Atividade** mostra quantas tarefas chegaram. Depois disso, novas tarefas e tarefas que vencem hoje ou estão atrasadas há pouco tempo são importadas quando forem relevantes. Um e-mail sinalizado leva de volta ao Outlook. Se a mesma conversa já tiver uma tarefa em aberto da sua caixa de e-mail do Outlook conectada, a tarefa é vinculada a ela.

## O que fica em sincronia

- Concluir uma tarefa no Microsoft To Do conclui a tarefa correspondente aqui. **Desfazer** reabre a tarefa.
- Reabrir uma tarefa no Microsoft To Do pode reabrir a tarefa correspondente aqui. As alterações no título ou na data de vencimento de uma tarefa em aberto também aparecem aqui.
- Mover uma tarefa para um dia posterior adia a tarefa correspondente até lá. Mover para hoje ou para uma data anterior reativa uma tarefa adiada. Uma tarefa com Enviar mais tarde mantém o horário definido.
- Excluir uma das suas tarefas no Microsoft To Do encerra o vínculo e mantém a tarefa correspondente aqui.

## Suas tarefas no Microsoft To Do

Suas tarefas em aberto também aparecem no Microsoft To Do, inclusive as adiadas e as que estão aguardando, com a data de vencimento e um link para voltar à tarefa: as pessoais ficam em uma lista chamada **Pessoal - The Machine**, e as de trabalho, em **Trabalho - The Machine**. Você pode renomear essas listas. Uma tarefa cuja área ainda não está definida vai para Trabalho e muda de lista quando a área for identificada.

As mensagens da tarefa continuam aqui. Uma lista chamada **The Machine** criada anteriormente passa a se chamar **Trabalho - The Machine**, junto com as tarefas dela.

O Microsoft To Do não permite que outros apps definam a importância das tarefas. Por isso, as cópias que precisam da sua atenção são marcadas como importantes, e as que estão aguardando ou adiadas não são. Ordene uma lista por importância para vê-las no topo. Se você mudar a importância manualmente, ela permanece assim até a tarefa mudar de área.

Quando você adia uma tarefa, a cópia continua em aberto e passa para o dia em que ela volta. Quando ela fica aguardando outras pessoas, a cópia recebe a categoria **Aguardando** e passa para o dia de fazer o acompanhamento. O prazo original continua na tarefa da The Machine. Suas próprias anotações permanecem como você as escreveu.

Mova uma cópia para um dia posterior e a tarefa correspondente também muda, assim como as outras cópias. Uma data definida pela The Machine nunca conta como um novo adiamento.

Uma cópia mantida em espera por causa de uma notificação agendada continua em aberto e fica com essa data até a tarefa correspondente ser concluída ou a espera terminar. Caso contrário, uma tarefa que parece concluída é marcada como concluída no Microsoft To Do e reaberta se voltar. Um novo título definido aqui também aparece na cópia, a menos que você tenha alterado o título no Microsoft To Do desde então. Nesse caso, vale o título que você definiu lá.

Se uma dessas listas for compartilhada, nenhuma cópia vai para ela. Mover uma cópia para outra lista sua que não seja compartilhada mantém o vínculo. Mover uma tarefa para uma lista compartilhada ou compartilhar a lista impede que sua Machine faça alterações nela.

- Marcar uma tarefa como concluída ou como Não precisa aqui conclui a tarefa no Microsoft To Do, inclusive as suas próprias tarefas quando você as conclui manualmente. **Desfazer** reabre a tarefa por lá. Suas próprias tarefas nunca são excluídas do Microsoft To Do. Como o Microsoft To Do não permite mover tarefas entre listas, uma cópia que muda de área é criada de novo na outra lista e a cópia antiga é removida. Uma cópia à qual você adicionou anotações, um lembrete ou um arquivo permanece onde está.
- Excluir uma cópia no Microsoft To Do conclui a tarefa correspondente aqui como Não precisa, com a opção **Desfazer**.
- Concluir uma tarefa no Microsoft To Do conclui a tarefa correspondente aqui, assim como acontece com suas próprias tarefas.

Quando vários apps de tarefas estão conectados (Microsoft To Do e Todoist, ou duas contas do Microsoft To Do), cada um recebe todas as tarefas. Concluir uma tarefa em um app conclui a tarefa correspondente aqui e também as cópias nos outros apps.

Para interromper isso, desative **Adicionar e concluir tarefas** em **Detalhes**. Suas tarefas continuarão sendo importadas. Se ativar de novo, só o que você decidir a partir daí será enviado ao Microsoft To Do.

## Conecte o app

Em **Conexões**, toque em **+ Adicionar**, escolha Microsoft To Do, toque em **Entrar com a Microsoft** e autorize o acesso. Você pode usar uma conta pessoal, de trabalho ou escolar. Não é necessário escolher Trabalho ou Pessoal: o cartão mostra **Trabalho e pessoal**. Em uma Machine hospedada, você também encontra essa opção em **Mais fontes**, na página de configuração. Se você hospeda a The Machine por conta própria, primeiro conecte-a à sua conta.

## Remova o app

Em **Conexões**, abra o Microsoft To Do e toque em **Detalhes** e **Desconectar**. Em uma Machine hospedada, **Remover ↗** abre a página de configuração: toque em **Remover** por lá. As tarefas já importadas permanecem aqui, e suas listas do Microsoft To Do continuam como estão.
