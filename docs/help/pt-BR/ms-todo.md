---
title: Microsoft To Do
area: connections
summary: Traga suas tarefas abertas do Microsoft To Do para The Machine e veja suas tarefas por lá também. O que você concluir em um lado fica concluído nos dois.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 1ad6df7af223a3bb
---
## Mova suas tarefas

Conecte o Microsoft To Do para trazer as tarefas abertas das suas próprias listas. Você não precisa exportá-las antes. Os títulos e prazos vêm junto. Listas compartilhadas ficam de fora. Cada tarefa vai para Trabalho ou Pessoal, dependendo do assunto, assim como uma tarefa que você adiciona. Uma tarefa que você colocar em **Trabalho - The Machine** ou **Pessoal - The Machine** vai para essa área. Tarefas concluídas recentemente são mantidas como contexto e não viram tarefas.

Mova uma tarefa entre essas duas listas para mover também a tarefa correspondente. O Microsoft To Do nunca é compartilhado com um Fleet de Trabalho.

Listas grandes podem levar algumas tentativas para serem importadas. **Atividade** mostra quantas tarefas chegaram quando a importação termina. Depois disso, novas tarefas e tarefas com prazo para hoje ou atrasadas recentemente são importadas conforme necessário. Um e-mail sinalizado leva de volta ao Outlook. Se a mesma conversa já tiver uma tarefa aberta da sua caixa de e-mail do Outlook conectada, a tarefa é associada a ela.

## O que fica sincronizado

- Concluir uma tarefa no Microsoft To Do também conclui a tarefa aqui. **Desfazer** a reabre.
- Reabrir uma tarefa no Microsoft To Do pode reabrir a tarefa aqui. As alterações no título ou no prazo de uma tarefa aberta também aparecem aqui.
- Ao mover uma tarefa para um dia posterior, a tarefa correspondente é adiada até lá. Ao movê-la para hoje ou para uma data anterior, uma tarefa adiada volta. Uma tarefa com Enviar mais tarde mantém o horário.
- Excluir uma das suas tarefas no Microsoft To Do encerra o vínculo e mantém a tarefa aqui.

## Suas tarefas no Microsoft To Do

Suas tarefas abertas também aparecem no Microsoft To Do, inclusive as adiadas e as que estão aguardando, com o prazo e um link para voltar à tarefa: as pessoais ficam em uma lista chamada **Pessoal - The Machine**, e as de trabalho, em **Trabalho - The Machine**. Você pode renomear essas listas. Uma tarefa cuja área ainda não está definida vai para Trabalho e é movida quando a área é definida.

As mensagens da tarefa continuam aqui. Uma lista chamada **The Machine** que já existia passa a se chamar **Trabalho - The Machine**, junto com as tarefas dela.

O Microsoft To Do não aceita instruções de outros apps. Por isso, as cópias que precisam da sua atenção são marcadas como importantes, e as que estão aguardando ou adiadas não. Ordene uma lista por importância para vê-las no topo. Se você alterar a importância, ela permanece assim até a tarefa ser movida.

Quando você adia uma tarefa, a cópia continua aberta e é movida para o dia em que ela volta. Quando ela está aguardando outras pessoas, a cópia recebe a categoria **Aguardando** e é movida para quando chegar a hora de fazer follow-up. O prazo original continua na tarefa na The Machine. Suas próprias notas permanecem como você as escreveu.

Uma cópia mantida para uma notificação agendada continua aberta e recebe essa data até a tarefa ser concluída ou o período de espera terminar. Nos outros casos, uma tarefa que parece concluída é marcada como concluída no Microsoft To Do e é reaberta se voltar. Um novo título definido aqui também é aplicado à cópia, a menos que você tenha alterado o título no Microsoft To Do desde então. Nesse caso, o título que você definiu lá prevalece.

Se uma dessas listas for compartilhada, nenhuma cópia será enviada para ela. Mover uma cópia para outra das suas listas não compartilhadas mantém o vínculo. Mover uma tarefa para uma lista compartilhada ou compartilhar a lista impede que sua Machine faça alterações nela.

- Marcar uma tarefa como Feito ou Não precisa aqui conclui a tarefa no Microsoft To Do, inclusive as suas próprias tarefas quando você as conclui. **Desfazer** a reabre por lá. Suas próprias tarefas nunca são excluídas do Microsoft To Do. Como o Microsoft To Do não consegue mover uma tarefa entre listas, quando uma cópia muda de área, ela é criada novamente na outra lista e a cópia antiga é removida. Uma cópia à qual você adicionou notas, um lembrete ou um arquivo permanece onde está.
- Excluir uma cópia no Microsoft To Do conclui a tarefa correspondente aqui como Não precisa, com a opção **Desfazer**.
- Concluir uma tarefa no Microsoft To Do também conclui a tarefa correspondente aqui, assim como acontece com as suas próprias tarefas.

Quando vários apps de tarefas estão conectados, como Microsoft To Do e Todoist ou duas contas do Microsoft To Do, cada um recebe todas as tarefas. Concluir uma tarefa em um app conclui a tarefa aqui e também as cópias nos outros apps.

Para interromper isso, desative **Adicionar e concluir tarefas** em **Detalhes**. Suas tarefas continuarão chegando. Quando você ativar novamente, só o que decidir a partir daí será enviado ao Microsoft To Do.

## Conecte o app

Em **Conexões**, toque em **+ Adicionar**, escolha Microsoft To Do, toque em **Entrar com a Microsoft** e permita o acesso. Você pode usar uma conta pessoal, de trabalho ou escolar. Não é preciso escolher Trabalho ou Pessoal: o cartão mostra **Trabalho e pessoal**. Em uma Machine hospedada, você também encontra essa opção em **Mais fontes**, na página de configuração. Se você mesmo administra a The Machine, vincule-a à sua conta primeiro.

## Remova o app

Em **Conexões**, abra o Microsoft To Do e toque em **Detalhes** e **Desconectar**. Em uma Machine hospedada, toque em **Remover** na página de configuração. As tarefas que já foram importadas continuam aqui, e suas listas do Microsoft To Do permanecem como estão.
