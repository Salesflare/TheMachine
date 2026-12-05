---
title: Microsoft To Do
area: connections
summary: Traga suas tarefas em aberto do Microsoft To Do para The Machine e veja suas tarefas por lá também. O que for concluído em um lado fica concluído nos dois.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 150a0831ddb3d939
---
## Mova suas tarefas

Conecte o Microsoft To Do para importar as tarefas em aberto das suas listas. Não é preciso exportá-las antes. Os títulos e as datas de vencimento também são importados. Listas compartilhadas ficam de fora. Cada tarefa vai para Trabalho ou Pessoal, conforme o assunto, como uma tarefa que você adiciona. Uma tarefa que você colocar em **Trabalho - The Machine** ou **Pessoal - The Machine** vai para esse lado. Tarefas concluídas recentemente são mantidas como contexto e não viram tarefas.

Mova uma tarefa entre essas duas listas e a tarefa correspondente também muda de lado. O Microsoft To Do nunca é compartilhado com um Fleet de Trabalho.

Listas grandes podem levar algumas sincronizações. Quando a importação terminar, **Atividade** mostra quantas tarefas foram importadas. Depois disso, novas tarefas e tarefas com vencimento hoje ou vencidas recentemente são importadas conforme se tornam relevantes. Um e-mail sinalizado leva de volta ao Outlook. Se a mesma conversa já tiver uma tarefa em aberto da sua caixa de e-mail do Outlook conectada, a tarefa é adicionada a ela.

## O que fica sincronizado

- Marcar uma tarefa como Feito no Microsoft To Do conclui a tarefa aqui. **Desfazer** faz com que ela volte a ficar em aberto.
- Reabrir uma tarefa no Microsoft To Do pode reabrir a tarefa aqui. As alterações no título ou na data de vencimento de uma tarefa em aberto também aparecem aqui.
- Excluir uma das suas tarefas no Microsoft To Do encerra o vínculo e mantém a tarefa aqui.

## Suas tarefas no Microsoft To Do

Suas tarefas em **Para você** também aparecem no Microsoft To Do, com a data de vencimento e um link de volta para a tarefa: as pessoais em uma lista chamada **Pessoal - The Machine** e as de trabalho em **Trabalho - The Machine**. Você pode renomear essas listas. Uma tarefa cuja área ainda não está definida vai para Trabalho e muda de lista quando a área é identificada.

As mensagens da tarefa continuam aqui. Uma lista chamada **The Machine** que já existia passa a se chamar **Trabalho - The Machine**, junto com as tarefas dela.

Quando uma tarefa sai de **Para você** (fica aguardando outras pessoas ou você a adia), a cópia dela é concluída no Microsoft To Do e volta a ficar em aberto quando a tarefa retorna. Se uma dessas listas for compartilhada, nenhuma cópia vai para lá. Mover uma cópia para outra das suas listas não compartilhadas mantém o vínculo. Mover uma tarefa para uma lista compartilhada ou compartilhar a lista impede sua Machine de fazer alterações nela.

- Marcar uma tarefa como Feito ou Não precisa aqui conclui a tarefa no Microsoft To Do, inclusive as suas próprias tarefas quando você as conclui. **Desfazer** reabre a tarefa por lá. Suas próprias tarefas nunca são excluídas no Microsoft To Do. O Microsoft To Do não permite mover uma tarefa entre listas, então uma cópia que muda de área é criada de novo na outra lista e a cópia antiga é removida. Uma cópia à qual você adicionou notas, um lembrete ou um arquivo continua onde está.
- Excluir uma cópia no Microsoft To Do conclui a tarefa correspondente aqui como Não precisa, com a opção **Desfazer**.
- Marcar uma tarefa como Feito no Microsoft To Do conclui a tarefa correspondente aqui, assim como acontece com as suas próprias tarefas.

Quando vários apps de tarefas estão conectados (Microsoft To Do e Todoist, ou duas contas do Microsoft To Do), cada um recebe todas as tarefas. Concluir uma tarefa em um app conclui a tarefa aqui e também as cópias nos outros apps.

Para impedir isso, desative **Adicionar e concluir tarefas** em **Detalhes**. Suas tarefas ainda serão importadas. Se você ativar a opção de novo, só as tarefas que decidir a partir daí serão enviadas para o Microsoft To Do.

## Conecte o Microsoft To Do

Em **Conexões**, pressione **+ Adicionar**, escolha Microsoft To Do, depois **Entrar com a Microsoft** e permita o acesso. Você pode usar uma conta pessoal, de trabalho ou escolar. Não é preciso escolher Trabalho ou Pessoal: o cartão mostra **Trabalho e pessoal**. Em uma The Machine hospedada, você também pode encontrar essa opção em **Mais fontes** na página de configuração. Se você mesmo executa The Machine, primeiro conecte-a à sua conta.

## Remova o Microsoft To Do

Em **Conexões**, abra Microsoft To Do e depois **Detalhes** e **Desconectar**. Em uma The Machine hospedada, use **Remover** na página de configuração. As tarefas já importadas continuam aqui, e suas listas do Microsoft To Do não mudam.
