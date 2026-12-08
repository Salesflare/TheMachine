---
title: Microsoft To Do
area: connections
summary: Traga suas tarefas abertas do Microsoft To Do para a The Machine e veja suas tarefas lá também. O que for concluído em um app fica concluído nos dois.
covers: connector:ms_todo
code: connectors/ms_todo.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 7a80dc33cae356d7
---
## Mova suas tarefas

Conecte o Microsoft To Do para trazer as tarefas abertas das suas próprias listas. Não precisa exportar nada antes. Os títulos e prazos também são importados. Listas compartilhadas ficam de fora. Cada tarefa vai para Trabalho ou Pessoal, conforme o assunto, como acontece com uma tarefa que você adiciona. Uma tarefa que você coloca em **Trabalho - The Machine** ou **Pessoal - The Machine** vai para essa área. Tarefas concluídas recentemente ficam disponíveis como contexto, mas não viram tarefas.

Mova uma tarefa entre essas duas listas e a tarefa correspondente também muda de lugar. O Microsoft To Do nunca é compartilhado com um Fleet de Trabalho.

Listas grandes podem levar algumas etapas para serem importadas. **Atividade** mostra quantas tarefas chegaram quando a importação termina. Depois disso, novas tarefas e tarefas que vencem hoje ou estão atrasadas há pouco tempo são importadas conforme necessário. Um e-mail sinalizado leva de volta ao Outlook. Se a mesma conversa já tiver uma tarefa aberta da sua caixa de e-mail do Outlook conectada, a tarefa se junta a ela.

## O que fica sincronizado

- Marcar uma tarefa como concluída no Microsoft To Do conclui a tarefa aqui. **Desfazer** reabre a tarefa.
- Reabrir uma tarefa no Microsoft To Do pode reabrir a tarefa aqui. As alterações no título ou no prazo de uma tarefa aberta também aparecem aqui.
- Mover uma tarefa para um dia mais tarde adia a tarefa correspondente até essa data. Mover para hoje ou para uma data anterior traz de volta uma tarefa adiada. Uma tarefa com **Enviar mais tarde** mantém o horário definido.
- Excluir uma das suas tarefas no Microsoft To Do encerra o vínculo e mantém a tarefa aqui.

## Suas tarefas no Microsoft To Do

Suas tarefas abertas também aparecem no Microsoft To Do, inclusive as adiadas e as que estão aguardando, com o prazo e um link para a tarefa: as pessoais ficam em uma lista chamada **Pessoal - The Machine** e as de trabalho, em **Trabalho - The Machine**. Você pode renomear essas listas. Uma tarefa cuja área ainda não foi definida vai para Trabalho e muda de área quando ela for identificada.

As mensagens da tarefa continuam aqui. Uma lista chamada **The Machine** que já existia passa a se chamar **Trabalho - The Machine**, com as tarefas que estavam nela.

O Microsoft To Do não aceita instruções de outros apps. Por isso, as cópias que precisam da sua atenção são marcadas como importantes, mas as que estão aguardando ou adiadas, não. Ordene uma lista por importância para vê-las no topo. Se você alterar isso manualmente, a alteração permanece até a tarefa mudar de lugar.

Quando você adia uma tarefa, a cópia continua aberta e é movida para o dia em que ela volta. Quando a tarefa está aguardando outras pessoas, a cópia recebe a categoria **Aguardando** e é movida para a data de acompanhamento. O prazo da tarefa continua em uma linha "Prazo" nas notas da tarefa, a menos que as notas tenham formatação. Nesse caso, elas nunca são alteradas. Na seção **Para você**, só aparece o que sua Machine adicionou.

Uma tarefa que parece concluída é marcada como concluída no Microsoft To Do e é reaberta se voltar. Um novo título definido aqui também aparece na cópia, a menos que você tenha alterado o título no Microsoft To Do nesse meio-tempo. Nesse caso, vale o título que você definiu lá.

Se uma dessas listas for compartilhada, nenhuma cópia será enviada para ela. Mover uma cópia para outra lista sua que não seja compartilhada mantém o vínculo. Mover uma tarefa para uma lista compartilhada ou compartilhar a lista impede sua Machine de alterá-la.

- Marcar uma tarefa como **Feito** ou **Não precisa** aqui conclui a tarefa no Microsoft To Do, inclusive as suas próprias tarefas quando você as conclui. **Desfazer** reabre a tarefa lá. Suas próprias tarefas nunca são excluídas do Microsoft To Do. Como o Microsoft To Do não consegue mover uma tarefa entre listas, quando uma cópia muda de área, ela é criada de novo na outra lista e a cópia antiga é removida. Uma cópia à qual você adicionou notas, um lembrete ou um arquivo permanece onde está.
- Excluir uma cópia no Microsoft To Do fecha a tarefa correspondente aqui como **Não precisa**, com a opção **Desfazer**.
- Marcar uma tarefa como concluída no Microsoft To Do conclui a tarefa correspondente aqui, assim como acontece com as suas próprias tarefas.

Quando vários apps de tarefas estão conectados, como Microsoft To Do e Todoist ou duas contas do Microsoft To Do, cada app recebe todas as tarefas. Concluir uma tarefa em um app conclui a tarefa aqui e também as cópias nos outros apps.

Para impedir isso, desative **Adicionar e concluir tarefas** em **Detalhes**. Suas tarefas ainda serão importadas. Quando você ativar essa opção novamente, só as tarefas que decidir a partir daí serão enviadas para o Microsoft To Do.

## Conecte o app

Em **Conexões**, toque em **+ Adicionar**, escolha Microsoft To Do, toque em **Entrar com a Microsoft** e autorize o acesso. Você pode usar uma conta pessoal, de trabalho ou escolar. O app não pergunta se a conta é de Trabalho ou Pessoal: o cartão mostra **Trabalho e pessoal**. Em uma Machine hospedada, você também encontra o app em **Mais fontes** na página de configuração. Se você hospeda The Machine por conta própria, vincule-a à sua conta primeiro.

## Remova o app

Em **Conexões**, abra o Microsoft To Do e toque em **Detalhes** e **Desconectar**. Em uma Machine hospedada, use **Remover** na página de configuração. As tarefas que já foram importadas continuam aqui, e suas listas do Microsoft To Do permanecem como estão.
