---
title: Google Tasks
area: connections
summary: Traga suas tarefas abertas do Google Tasks para a The Machine e veja suas tarefas por lá também. O que você concluir em um lugar fica concluído nos dois.
covers: connector:google_tasks
code: connectors/google_tasks.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Google
translated: 9f64aef6d942ab94
---
## Traga suas tarefas

Conecte o Google Tasks para importar as tarefas abertas das suas listas. Os títulos e as datas de vencimento vêm junto. Cada tarefa vai para Trabalho ou Pessoal, de acordo com o assunto, assim como uma tarefa que você adiciona. Uma tarefa que você colocar em **Trabalho - The Machine** ou **Pessoal - The Machine** vai para essa área, e o cartão dela mostra **Trabalho e pessoal**. As tarefas concluídas recentemente são mantidas como contexto, mas não viram tarefas.

Mova uma tarefa entre essas duas listas e a tarefa correspondente também será movida. O Google Tasks nunca é compartilhado com um Fleet de Trabalho.

Listas grandes podem levar algumas sincronizações. Quando a importação terminar, **Atividade** mostra quantas tarefas foram importadas. Depois disso, novas tarefas e tarefas que vencem hoje ou estão vencidas há pouco são importadas quando forem relevantes. Uma tarefa criada a partir de uma mensagem do Gmail inclui um link para ela. Se essa conversa já tiver uma tarefa aberta do mesmo endereço do Gmail, a tarefa será adicionada a ela.

## O que fica em sincronia

- Concluir uma tarefa no Google Tasks também conclui a tarefa aqui. **Desfazer** reabre a tarefa.
- Reabrir uma tarefa no Google Tasks pode reabrir a tarefa aqui. Alterações no título ou na data de vencimento de uma tarefa aberta também aparecem aqui.
- Se você mover uma tarefa para um dia mais adiante, a tarefa correspondente será adiada até esse dia. Se mover para hoje ou para um dia anterior, uma tarefa adiada volta. Uma tarefa com **Enviar mais tarde** mantém o horário definido.
- Se você excluir uma das suas tarefas no Google Tasks, o vínculo será encerrado, mas a tarefa continuará aqui.

## Suas tarefas no Google Tasks

Suas tarefas em **Para você** também aparecem no Google Tasks, com a data de vencimento e um link para a tarefa na The Machine nas notas. As pessoais ficam em uma lista chamada **Pessoal - The Machine**, e as de trabalho, em **Trabalho - The Machine**. Você pode renomear essas listas. Uma tarefa cuja área ainda não está definida vai para Trabalho e é movida quando a área for definida.

Quando você adia uma tarefa, a cópia dela continua aberta e é movida para o dia em que ela volta. Quando ela está aguardando outras pessoas, a cópia recebe uma linha "Aguardando outras pessoas" nas notas e é movida para o dia de fazer o acompanhamento. A data de vencimento da própria tarefa continua nas notas, na linha "Prazo". De volta a **Para você**, só aparece o que sua Machine adicionou.

As mensagens da tarefa continuam aqui. Se você mover uma cópia para outra lista, o link será mantido, desde que as notas continuem com esse link.

- Marcar como Feito ou Não precisa aqui conclui a tarefa no Google Tasks, inclusive as tarefas que você criou, quando você mesmo as conclui. **Desfazer** reabre a tarefa lá. Nada é excluído do Google Tasks.
- Se você excluir uma cópia no Google Tasks, a tarefa correspondente será marcada como Não precisa aqui, e você poderá usar **Desfazer**.
- Concluir uma tarefa no Google Tasks também conclui a tarefa correspondente aqui, assim como acontece com as tarefas que você criou.

Se você conectar vários apps de tarefas, como Google Tasks e Todoist ou duas contas do Google Tasks, cada um receberá todas as tarefas. Concluir uma tarefa em um app conclui a tarefa aqui e também as cópias nos outros apps.

Para interromper isso, desative **Adicionar e concluir tarefas** em **Detalhes**. Suas tarefas ainda serão importadas. Se você ativar essa opção novamente, só o que você decidir a partir daí será enviado para o Google Tasks.

## Conectar

Em **Conexões**, toque em **+ Adicionar**, escolha Google Tasks, toque em **Fazer login com o Google** e autorize o acesso às suas tarefas. O Google pede essa autorização por conta própria, somente quando você adiciona o Google Tasks. No primeiro login com o Google, essa autorização nunca é incluída. Se você não autorizar, nada mais muda: o Gmail e o Calendar continuam conectados como estão. Se você executa a The Machine por conta própria, primeiro conecte sua conta.

## Remover

Em **Conexões**, abra o Google Tasks, depois **Detalhes** e **Desconectar**. Isso remove apenas o acesso às suas tarefas. O Gmail e o Calendar continuam conectados. As tarefas que já foram importadas continuam aqui, e suas listas do Google Tasks permanecem como estão.
