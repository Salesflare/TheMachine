---
title: Todoist
area: connections
summary: As tarefas do Todoist que importam agora viram tarefas, e suas tarefas também aparecem no Todoist. Se você concluir em um dos lados, fica concluída nos dois.
covers: connector:todoist
code: connectors/todoist.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 6052214cadf8b332
---
## O que ele lê

Suas próprias tarefas no Todoist. Uma tarefa vira uma tarefa quando importa agora:

- Vence hoje ou venceu nas últimas duas semanas.
- Foi adicionada na última semana.

O restante da sua lista fica em segundo plano: ajuda a responder perguntas e preencher seu [Graph](graph.md), sem virar tarefa. Uma tarefa vira tarefa quando chega o prazo.

O título e o prazo continuam sendo seus. A The Machine preenche o restante, como faz com qualquer tarefa que você adiciona.

Projetos compartilhados ficam de fora, assim como tarefas adicionadas por outra pessoa ou atribuídas a você.

O Todoist reúne Trabalho e Pessoal, então cada tarefa vai para Trabalho ou Pessoal, dependendo do assunto, como acontece com uma tarefa que você adiciona. Uma tarefa que você coloca em **Work - The Machine** ou **Personal - The Machine** vai para esse lado. Mova-a para o outro projeto e a tarefa correspondente também muda. O Todoist nunca é compartilhado com um Fleet de Trabalho.

## Conclua de qualquer lado

- Concluída no Todoist: a tarefa correspondente é encerrada automaticamente. **Desfazer** reabre a tarefa. Se uma tarefa recorrente for concluída no Todoist, a tarefa correspondente é encerrada só daquela vez. Se ela for movida para outro dia, a tarefa correspondente também muda de dia.
- Reaberta no Todoist: a tarefa correspondente também é reaberta.
- Novo título ou prazo no Todoist: a tarefa correspondente recebe essas alterações.
- Movida para um dia posterior no Todoist: a tarefa correspondente é adiada até esse dia. Se for movida para hoje ou antes, a tarefa adiada volta. Uma tarefa com a opção Enviar mais tarde mantém o horário.
- Excluída no Todoist: a tarefa correspondente continua aqui, mas deixa de estar vinculada à tarefa do Todoist.

## Suas tarefas no Todoist

Suas tarefas em aberto também aparecem no Todoist, inclusive as adiadas e as que estão aguardando, com o título e o prazo: as pessoais no projeto **Personal - The Machine** e as de trabalho em **Work - The Machine**. Você pode renomear esses projetos. Uma tarefa cuja área ainda não está definida vai para Trabalho e muda de projeto quando a área é identificada.

No plano gratuito do Todoist, quando não há espaço para outro projeto, as tarefas vão para a Caixa de entrada. Isso também acontece quando você compartilha o projeto. Cada tarefa tem um link **Open in The Machine** na descrição. Uma cópia criada sem esse link recebe a etiqueta **machine**.

Quando você adia uma tarefa, a cópia continua aberta e passa para o dia em que ela volta. Quando ela está aguardando outras pessoas, a cópia passa para o dia em que é hora de acompanhar. O prazo original continua na The Machine e no campo de prazo do Todoist nos planos Pro e Business, a menos que você já tenha definido um prazo lá.

Mova uma cópia para um dia posterior e a tarefa correspondente também muda, assim como as outras cópias. Uma data definida pela The Machine nunca conta como um novo adiamento.

Em cada projeto, sua Machine adiciona três seções, na mesma ordem das tarefas na The Machine: **Needs you** (precisa de você) no topo, depois **Waiting** (aguardando) e, por fim, **Later** (adiadas), cada uma com a data em que as tarefas voltam. Elas são criadas uma vez e nunca são excluídas, e suas próprias seções continuam como estão. Arraste uma cópia para outro lugar e ela fica lá até a tarefa correspondente mudar de seção.

Uma cópia retida para uma notificação agendada continua aberta e recebe essa data até a tarefa correspondente ser concluída ou a retenção terminar. Caso contrário, uma tarefa que parece concluída é marcada como concluída no Todoist e reaberta se voltar. Um novo título definido aqui também vai para a cópia, a menos que você tenha alterado o título no Todoist desde então. Nesse caso, vale o título do Todoist.

As mensagens da tarefa continuam aqui. Um projeto chamado **The Machine**, criado antes, passa a se chamar **Work - The Machine**, junto com as tarefas dele.

- Se você mover uma cópia para um dia posterior no Todoist, a tarefa correspondente é adiada até esse dia, e o prazo dela continua igual.
- Se você marcar como Feito ou Não precisa aqui, a tarefa também é concluída no Todoist, inclusive se for uma das suas próprias tarefas. **Desfazer** reabre a tarefa lá. Nada é excluído no Todoist.
- Se você excluir a cópia no Todoist, a tarefa correspondente é encerrada como Não precisa, com a opção **Desfazer**.
- Se você mover uma tarefa para um projeto compartilhado ou atribuí-la a outra pessoa, sua Machine para de alterá-la.
- Se você concluir uma tarefa no Todoist, a tarefa correspondente é encerrada aqui, assim como acontece com suas próprias tarefas.

Quando há vários apps de tarefas conectados (Todoist e Microsoft To Do, ou duas contas do Todoist), cada um recebe todas as tarefas. Concluir uma tarefa em um app encerra a tarefa correspondente aqui e as cópias nos outros apps também.

Para interromper isso, desative **Adicionar e concluir tarefas** em **Detalhes**. Suas tarefas ainda serão adicionadas. Quando você ativar a opção novamente, só o que decidir a partir daí vai para o Todoist.

## Conectar

1. No painel: **Conexões**, **Projetos e tarefas**, Todoist. Ou na página de configuração de uma Machine hospedada em app.themachine.computer/setup: **Mais fontes**, Todoist. No seu próprio computador, primeiro pareie a Machine com sua conta.
2. Pressione **Entrar com Todoist** e autorize o acesso.
3. Ao voltar para a The Machine, ela verifica o acesso na hora e mostra sua conta do Todoist.

Não é necessário escolher Trabalho ou Pessoal: o cartão mostra **Trabalho e pessoal**.

## Cole um token de API

Em **Ou cole um token de API**, pressione **Criar seu token**. O Todoist abre **Configurações**, **Integrações**, **Desenvolvedor**. Copie seu token de API, cole-o e pressione **Conectar**. No seu próprio computador, `assistant connect todoist` também pede o token.

## Remover

- No painel: **Conexões**, abra o Todoist, selecione **Detalhes** e depois **Desconectar**. O que já foi importado continua aqui, e nada muda no Todoist. Sua Machine esquece o acesso.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado do Todoist na página de configuração.

## Revogar o acesso no Todoist

No Todoist: **Configurações**, **Integrações**, **Conectado** e remova a The Machine. Se você colou um token, redefina-o em **Desenvolvedor**.
