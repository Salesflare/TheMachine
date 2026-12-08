---
title: Microsoft To Do
area: connections
summary: Traga suas tarefas abertas do Microsoft To Do para a The Machine e veja suas tarefas lá também. Conclua em um app e elas serão concluídas nos dois.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: d709207efdc0024c
---
## Transfira suas tarefas

Conecte o Microsoft To Do para trazer as tarefas abertas das suas próprias listas. Não precisa exportá-las antes. Os títulos e as datas de vencimento vêm junto. Listas compartilhadas ficam de fora. Cada tarefa vai para Trabalho ou Pessoal, de acordo com o assunto, como uma tarefa que você adiciona. Uma tarefa que você coloca em **Trabalho - The Machine** ou **Pessoal - The Machine** vai para essa área. Tarefas concluídas recentemente ficam disponíveis como contexto e não viram tarefas.

Mova uma tarefa entre essas duas listas e a tarefa correspondente também será movida. O Microsoft To Do nunca é compartilhado com um Fleet de Trabalho.

Listas grandes podem levar algumas etapas para serem importadas. Quando a importação terminar, **Atividade** mostra quantas tarefas foram importadas. Depois disso, novas tarefas e tarefas que vencem hoje ou estão vencidas há pouco são importadas quando necessário. Um e-mail sinalizado leva de volta ao Outlook. Se já houver uma tarefa aberta da mesma conversa na sua caixa de e-mail conectada do Outlook, a tarefa é adicionada a ela.

## O que fica sincronizado

- Concluir uma tarefa no Microsoft To Do também conclui a tarefa aqui. **Desfazer** reabre a tarefa.
- Reabrir uma tarefa no Microsoft To Do pode reabrir a tarefa aqui. Alterações no título ou na data de vencimento de uma tarefa aberta também aparecem aqui.
- Adiar uma tarefa para um dia posterior adia a tarefa correspondente até esse dia. Mover para hoje ou para uma data anterior reativa uma tarefa adiada. Uma tarefa com **Enviar mais tarde** mantém o horário.
- Excluir uma das suas tarefas no Microsoft To Do encerra o vínculo e mantém a tarefa aqui.

## Suas tarefas no Microsoft To Do

Suas tarefas abertas também aparecem no Microsoft To Do, incluindo as adiadas e as que estão aguardando alguém, com a data de vencimento e um link para a tarefa: as pessoais ficam em uma lista chamada **Pessoal - The Machine** e as de trabalho, em **Trabalho - The Machine**. Você pode renomear essas listas. Uma tarefa cuja área ainda não está definida vai para Trabalho e é movida quando a área é conhecida.

As mensagens da tarefa continuam aqui. Uma lista chamada **The Machine** passa a se chamar **Trabalho - The Machine**, junto com as tarefas dela.

Quando você adia uma tarefa, a cópia continua aberta e é movida para o dia em que ela volta. Quando a tarefa está aguardando outras pessoas, a cópia recebe a categoria **Aguardando** e é movida para a data de fazer follow-up. A data de vencimento da própria tarefa continua como uma linha "Vence" nas anotações da tarefa, a menos que elas tenham formatação. Nesse caso, elas nunca são alteradas. Em **Para você**, só aparece o que sua Machine adicionou.

Uma tarefa que parece concluída é marcada como concluída no Microsoft To Do e volta a ser aberta se reaparecer. Um novo título definido aqui também é aplicado à cópia, a menos que você tenha alterado o título no Microsoft To Do desde então. Nesse caso, o título que você definiu lá prevalece.

Se uma dessas listas for compartilhada, nenhuma cópia será enviada para ela. Mover uma cópia para outra das suas listas não compartilhadas mantém o vínculo. Mover uma tarefa para uma lista compartilhada, ou compartilhar a lista, impede que sua Machine faça alterações nela.

- Marcar uma tarefa como **Feito** ou **Não precisa** aqui conclui a tarefa no Microsoft To Do, inclusive as suas próprias tarefas quando você mesmo as conclui. **Desfazer** reabre a tarefa lá. Suas próprias tarefas nunca são excluídas do Microsoft To Do. Como o Microsoft To Do não permite mover uma tarefa entre listas, quando uma cópia muda de área, ela é criada de novo na outra lista e a cópia antiga é removida. Uma cópia à qual você adicionou anotações, um lembrete ou um arquivo permanece onde está.
- Excluir uma cópia no Microsoft To Do conclui a tarefa correspondente aqui como **Não precisa**, com **Desfazer**.
- Concluir uma tarefa no Microsoft To Do também conclui a tarefa correspondente aqui, assim como acontece com as suas próprias tarefas.

Quando vários apps de tarefas estão conectados, como Microsoft To Do e Todoist ou duas contas do Microsoft To Do, cada um recebe todas as tarefas. Concluir uma tarefa em um app conclui a tarefa aqui e também as cópias nos outros apps.

Para interromper isso, desative **Adicionar e concluir tarefas** em **Detalhes**. Suas tarefas continuarão sendo importadas. Se você ativar a opção novamente, só o que decidir a partir daí será enviado ao Microsoft To Do.

## Conectar

Em **Conexões**, toque em **+ Adicionar**, escolha Microsoft To Do, depois toque em **Entrar com a Microsoft** e permita o acesso. Você pode usar uma conta pessoal, profissional ou escolar. Não será perguntado se a conta é de Trabalho ou Pessoal: o cartão mostra **Trabalho e pessoal**. Em uma Machine hospedada, você também pode encontrar a opção em **Mais fontes**, na página de configuração. Se você executa a The Machine por conta própria, primeiro vincule-a à sua conta.

## Remover

Em **Conexões**, abra Microsoft To Do e toque em **Detalhes** e **Desconectar**. Em uma Machine hospedada, toque em **Remover** na página de configuração. As tarefas já importadas continuam aqui e suas listas do Microsoft To Do permanecem como estão.
