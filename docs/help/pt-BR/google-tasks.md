---
title: Google Tasks
area: connections
summary: Traga suas tarefas abertas do Google Tasks para a The Machine e veja suas tarefas lá também. Feito em um lugar, feito nos dois.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 56311b234b9af683
---
## Traga suas tarefas

Conecte o Google Tasks para trazer as tarefas abertas das suas listas. Os títulos e prazos vêm junto. Cada tarefa vai para Trabalho ou Pessoal, de acordo com o assunto, como uma tarefa que você adiciona. Uma tarefa que você coloca em **Trabalho - The Machine** ou **Pessoal - The Machine** vai para essa área, e o cartão dela mostra **Trabalho e pessoal**. Tarefas concluídas recentemente são mantidas como referência e não viram tarefas.

Mova uma tarefa entre essas duas listas para mover a tarefa correspondente também. O Google Tasks nunca é compartilhado com um Fleet de Trabalho.

Listas grandes podem exigir algumas sincronizações. **Atividade** mostra quantas tarefas chegaram quando a importação termina. Depois disso, novas tarefas e tarefas com prazo para hoje ou vencidas há pouco são trazidas conforme necessário. Uma tarefa criada a partir de uma mensagem do Gmail tem um link para ela. Se essa conversa já tiver uma tarefa aberta do mesmo endereço do Gmail, a nova tarefa será adicionada a ela.

## O que fica sincronizado

- Marcar uma tarefa como concluída no Google Tasks conclui a tarefa aqui. **Desfazer** reabre a tarefa.
- Reabrir uma tarefa no Google Tasks pode reabrir a tarefa aqui. As alterações no título ou no prazo de uma tarefa aberta também aparecem aqui.
- Adiar uma tarefa para um dia posterior adia a tarefa correspondente até essa data. Mover uma tarefa para hoje ou para uma data anterior traz de volta uma tarefa adiada. Uma tarefa com Enviar mais tarde mantém o horário definido.
- Excluir uma das suas tarefas no Google Tasks encerra o vínculo e mantém a tarefa aqui.

## Suas tarefas no Google Tasks

Suas tarefas abertas também aparecem no Google Tasks, incluindo as adiadas e as que estão aguardando, com o prazo e um link para a tarefa aqui nas notas: as tarefas Pessoais ficam em uma lista chamada **Pessoal - The Machine**, e as tarefas de Trabalho, em **Trabalho - The Machine**. Você pode renomear essas listas. Uma tarefa cuja área ainda não está definida vai para Trabalho e muda de área quando isso for definido.

Quando você adia uma tarefa, a cópia continua aberta e passa para o dia em que ela volta. Quando ela está aguardando outras pessoas, a cópia recebe uma linha "Aguardando outras pessoas" nas notas e passa para a data em que é hora de acompanhar. O prazo da própria tarefa continua nas notas, na linha "Prazo". Em **Para você**, só aparecem as tarefas adicionadas pela sua Machine.

Uma tarefa que parece concluída é marcada como concluída no Google Tasks e volta a ficar aberta se reaparecer. Um novo título definido aqui também é atualizado na cópia, a menos que você tenha alterado o título no Google Tasks nesse meio-tempo. Nesse caso, vale o título definido por você no Google Tasks.

As mensagens da tarefa continuam aqui. Mover uma cópia para outra lista mantém o vínculo, desde que as notas continuem com esse link.

- Marcar como Feito ou Não precisa aqui conclui a tarefa no Google Tasks, inclusive as tarefas que você criou e conclui por conta própria. **Desfazer** reabre a tarefa lá. Nada é excluído do Google Tasks.
- Excluir uma cópia no Google Tasks conclui a tarefa correspondente aqui como Não precisa, e você pode usar **Desfazer**.
- Marcar uma tarefa como concluída no Google Tasks conclui a tarefa correspondente aqui, assim como acontece com as tarefas que você criou.

Quando vários apps de tarefas estão conectados (Google Tasks e Todoist, ou duas contas do Google Tasks), todos recebem cada tarefa. Marcar uma tarefa como concluída em um app conclui a tarefa aqui e também as cópias nos outros apps.

Para interromper isso, desative **Adicionar e concluir tarefas** em **Detalhes**. Suas tarefas ainda serão trazidas. Quando você ativar a opção novamente, só o que decidir a partir daí será enviado ao Google Tasks.

## Conecte o Google Tasks

Em **Conexões**, toque em **+ Adicionar**, escolha Google Tasks, toque em **Sign in with Google** e permita o acesso às suas tarefas. O Google pede essa permissão por conta própria, somente quando você adiciona o Google Tasks. No primeiro acesso à sua conta do Google, essa permissão não é solicitada. Se você não permitir, nada mais muda: o Gmail e o Calendar continuam conectados como antes. Se você executa a The Machine por conta própria, primeiro conecte sua conta a ela.

## Remova o Google Tasks

Em **Conexões**, abra Google Tasks, toque em **Detalhes** e depois em **Desconectar**. Isso remove apenas o acesso às suas tarefas. O Gmail e o Calendar continuam conectados. As tarefas já trazidas continuam aqui, e suas listas do Google Tasks permanecem como estão.
