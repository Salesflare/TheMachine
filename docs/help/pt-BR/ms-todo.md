---
title: Microsoft To Do
area: connections
summary: Traga suas tarefas em aberto do Microsoft To Do para a The Machine e veja suas tarefas lá também. Ao concluir em um dos apps, a tarefa é concluída nos dois.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: a23d1220e4cd0fd7
---
## Transfira suas tarefas

Conecte o Microsoft To Do para importar as tarefas em aberto das suas listas. Não é preciso exportá-las antes. Os títulos e os prazos vêm junto. Listas compartilhadas não são importadas. Tarefas concluídas recentemente são mantidas para dar contexto, mas não viram tarefas.

Listas grandes podem exigir algumas rodadas. **Atividade** mostra quantas tarefas foram importadas quando o processo termina. Depois, novas tarefas e tarefas que vencem hoje ou estão atrasadas há pouco tempo são importadas conforme necessário. Um e-mail sinalizado leva de volta ao Outlook. Se já houver uma tarefa em aberto para a mesma conversa na sua caixa de entrada conectada do Outlook, a tarefa é vinculada a ela.

## O que continua sincronizado

- Ao concluir uma tarefa no Microsoft To Do, ela é concluída aqui também. **Desfazer** reabre a tarefa.
- Se você reabrir uma tarefa no Microsoft To Do, ela poderá ser reaberta aqui também. As alterações no título ou no prazo de uma tarefa em aberto também aparecem aqui.
- Se você excluir uma das suas tarefas no Microsoft To Do, o vínculo é encerrado e a tarefa continua aqui.

## Suas tarefas no Microsoft To Do

As tarefas em **Para você** também aparecem no Microsoft To Do, com o prazo e um link para voltar à tarefa: as pessoais ficam na lista **Pessoal - The Machine**, e as de trabalho, na lista **Trabalho - The Machine**. Você pode renomear essas listas. Uma tarefa cuja área ainda não está definida vai para Trabalho e é movida quando a área é identificada.

As mensagens da tarefa continuam aqui. Uma lista chamada **The Machine** que já existia passa a se chamar **Trabalho - The Machine**, com as tarefas dela.

Quando uma tarefa sai de **Para você** (porque está aguardando outras pessoas ou porque você a adia), a cópia dela é concluída no Microsoft To Do. Ela é reaberta quando a tarefa volta. Se uma dessas listas for compartilhada, nenhuma cópia será enviada para lá. Mover uma cópia para outra das suas listas não compartilhadas mantém o vínculo. Mover uma tarefa para uma lista compartilhada, ou compartilhar a lista dela, impede que sua Machine a altere.

- Marcar uma tarefa como Feito ou Não precisa aqui conclui a tarefa no Microsoft To Do, inclusive as suas próprias tarefas quando você as conclui. **Desfazer** reabre a tarefa lá. Suas tarefas nunca são excluídas do Microsoft To Do. O Microsoft To Do não permite mover uma tarefa entre listas, então uma cópia que muda de área é criada novamente na outra lista, e a cópia antiga é removida. Uma cópia à qual você adicionou notas, um lembrete ou um arquivo continua onde está.
- Excluir uma cópia no Microsoft To Do fecha a tarefa aqui como Não precisa, e você pode usar **Desfazer**.
- Marcar uma tarefa como Feito no Microsoft To Do também a conclui aqui, assim como acontece com as suas próprias tarefas.

Quando vários apps de tarefas estão conectados (Microsoft To Do e Todoist, ou duas contas do Microsoft To Do), cada app recebe todas as tarefas. Ao concluir uma tarefa em um app, ela é concluída aqui e também nas cópias dos outros apps.

Para interromper isso, desative **Pode fazer coisas** em **Detalhes**. Suas tarefas continuarão sendo importadas. Quando você ativar a opção novamente, só o que decidir a partir daí será enviado ao Microsoft To Do.

## Conecte o app

Em **Conexões**, toque em **+ Adicionar**, escolha Microsoft To Do, toque em **Entrar com a Microsoft** e autorize o acesso. Você pode usar uma conta pessoal, de trabalho ou escolar. Em uma Machine hospedada, você também encontra essa opção em **Mais fontes**, na página de configuração. Se você mesmo mantém sua Machine, conecte-a à sua conta primeiro.

## Remova o app

Em **Conexões**, abra o Microsoft To Do, toque em **Detalhes** e depois em **Desconectar**. Em uma Machine hospedada, toque em **Remover** na página de configuração. As tarefas já importadas continuam aqui, e suas listas do Microsoft To Do não mudam.
