---
title: Microsoft To Do
area: connections
summary: Traga suas tarefas em aberto do Microsoft To Do para The Machine e veja suas tarefas por lá também. Se concluir em um dos apps, elas serão concluídas nos dois.
covers: connector:ms_todo
code: connectors/ms_todo.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Microsoft, More sources, Remove
translated: 9e501138245af7ea
---
## Mover suas tarefas

Conecte o Microsoft To Do para importar as tarefas em aberto das suas próprias listas. Não é preciso exportá-las antes. Os títulos e prazos também são importados. Listas compartilhadas ficam de fora. Cada tarefa vai para Trabalho ou Pessoal, dependendo do assunto, assim como uma tarefa que você adiciona. Uma tarefa que você coloca em **Trabalho - The Machine** ou **Pessoal - The Machine** vai para essa área. As tarefas concluídas recentemente são mantidas como contexto e não viram tarefas.

Se você mover uma tarefa entre essas duas listas, a tarefa correspondente também será movida. O Microsoft To Do nunca é compartilhado com um Fleet de Trabalho.

Listas grandes podem levar algumas etapas para importar. Quando a importação terminar, **Atividade** mostra quantas tarefas foram importadas. Depois disso, as tarefas novas e as que vencem hoje ou estão atrasadas há pouco tempo são importadas conforme necessário. Um e-mail sinalizado leva de volta ao Outlook. Se já houver uma tarefa em aberto para a mesma conversa na sua caixa de entrada conectada do Outlook, a tarefa será adicionada a ela.

## O que fica sincronizado

- Concluir uma tarefa no Microsoft To Do conclui a tarefa correspondente aqui. **Desfazer** restaura a tarefa.
- Reabrir uma tarefa no Microsoft To Do pode reabrir a tarefa correspondente aqui. As alterações no título ou no prazo de uma tarefa em aberto também aparecem aqui.
- Se você mudar uma tarefa para um dia mais tarde, a tarefa correspondente será adiada até esse dia. Se mudar para hoje ou para uma data anterior, uma tarefa adiada voltará. Uma tarefa com **Enviar mais tarde** mantém o horário definido.
- Excluir uma das suas tarefas no Microsoft To Do encerra o vínculo, mas mantém a tarefa aqui.

## Suas tarefas no Microsoft To Do

Suas tarefas em aberto também aparecem no Microsoft To Do, inclusive as adiadas e as que estão **Aguardando**, com o prazo e um link de volta para a tarefa: as pessoais ficam na lista **Pessoal - The Machine** e as de trabalho, em **Trabalho - The Machine**. Você pode renomear essas listas. Uma tarefa cuja área ainda não está definida vai para Trabalho e é movida quando a área é identificada.

As mensagens da tarefa continuam aqui. Uma lista antiga chamada **The Machine** passa a se chamar **Trabalho - The Machine**, junto com as tarefas dela.

O Microsoft To Do não consegue seguir a ordem definida por outros apps. Por isso, as cópias que precisam da sua atenção são marcadas como importantes, e as que estão aguardando ou adiadas, não. Ordene a lista por importância para vê-las no topo. Se você alterar a importância manualmente, ela não muda até a tarefa ser movida.

Quando você adia uma tarefa, a cópia continua em aberto e passa para o dia em que ela volta. Quando a tarefa está aguardando outras pessoas, a cópia recebe a categoria **Aguardando** e passa para a data em que é hora de acompanhar. O prazo original continua na tarefa em The Machine. Suas anotações continuam como você as escreveu.

Se você mudar uma cópia para um dia mais tarde, a tarefa correspondente e as outras cópias também serão movidas. Uma data definida pela The Machine nunca conta como um novo adiamento.

Uma cópia retida para uma notificação agendada continua em aberto e fica com essa data até a tarefa ser concluída ou a retenção terminar. Caso contrário, uma tarefa que parece concluída é marcada como concluída no Microsoft To Do e volta a ficar em aberto se reaparecer. Um novo título definido aqui também aparece na cópia, a menos que você tenha alterado o título no Microsoft To Do nesse meio-tempo. Nesse caso, vale o título de lá.

Se uma dessas listas for compartilhada, nenhuma cópia será enviada para ela. Mover uma cópia para outra lista sua que não seja compartilhada mantém o vínculo. Mover uma tarefa para uma lista compartilhada ou compartilhar a lista impede sua Machine de alterá-la.

- **Feito** ou **Não precisa** conclui a tarefa no Microsoft To Do, inclusive as suas próprias tarefas quando você as conclui. **Desfazer** reabre a tarefa por lá. Suas próprias tarefas nunca são excluídas do Microsoft To Do. Como o Microsoft To Do não consegue mover tarefas entre listas, uma cópia que muda de área é criada novamente na outra lista, e a cópia antiga é removida. Uma cópia à qual você adicionou anotações, um lembrete ou um arquivo permanece onde está.
- Excluir uma cópia no Microsoft To Do conclui a tarefa correspondente aqui como **Não precisa**, com a opção **Desfazer**.
- Concluir uma tarefa no Microsoft To Do conclui a tarefa correspondente aqui, assim como acontece com as suas próprias tarefas.

Se você conectar vários apps de tarefas, como Microsoft To Do e Todoist ou duas contas do Microsoft To Do, cada app receberá todas as tarefas. Concluir uma tarefa em um app conclui a tarefa aqui e também as cópias nos outros apps.

Para interromper isso, desative **Adicionar e concluir tarefas** em **Detalhes**. Suas tarefas continuarão sendo importadas. Quando você ativar a opção novamente, só o que decidir a partir daí será enviado para o Microsoft To Do.

## Conectar

Em **Conexões**, toque em **+ Adicionar**, escolha Microsoft To Do, toque em **Entrar com a Microsoft** e autorize o acesso. Você pode usar uma conta pessoal, de trabalho ou escolar. Não é preciso escolher Trabalho ou Pessoal: o cartão mostra **Trabalho e pessoal**. Em uma Machine hospedada, você também encontra essa opção em **Mais fontes** na página de configuração. Se você executa a The Machine por conta própria, conecte-a à sua conta primeiro.

## Remover

Em **Conexões**, abra o Microsoft To Do, depois **Detalhes** e **Desconectar**. Em uma Machine hospedada, use **Remover** na página de configuração. As tarefas que já foram importadas continuam aqui, e suas listas do Microsoft To Do permanecem como estão.
