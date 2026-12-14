---
title: Todoist
area: connections
summary: As tarefas do Todoist que importam agora viram tarefas na sua Machine, e suas tarefas também aparecem no Todoist. Quando você conclui uma em um dos lados, ela é concluída nos dois.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: c78d25f8ee88375d
---
## O que ela lê

Suas próprias tarefas no Todoist. Uma tarefa passa a aparecer como tarefa na sua Machine quando importa agora:

- Vence hoje ou venceu nas últimas duas semanas.
- Foi adicionada na última semana.

O restante da sua lista fica em segundo plano: ajuda a responder perguntas e preencher seu [Graph](graph.md), sem virar tarefa. Uma tarefa passa a aparecer como tarefa quando chega o vencimento.

O título continua sendo seu, assim como a data de vencimento. A The Machine preenche o restante, como faz com qualquer tarefa que você adiciona.

Projetos compartilhados ficam de fora, assim como as tarefas adicionadas por outra pessoa ou atribuídas a você.

O Todoist reúne trabalho e vida pessoal, então cada tarefa vai para Trabalho ou Pessoal, de acordo com o assunto, como acontece com as tarefas que você adiciona. Uma tarefa que você coloca em **Trabalho - The Machine** ou **Pessoal - The Machine** vai para esse lado. Mova-a para o outro projeto e a tarefa na sua Machine também muda. O Todoist nunca é compartilhado com um Fleet de Trabalho.

## Concluída em qualquer um dos lados

- Concluída no Todoist: a tarefa correspondente na sua Machine é concluída automaticamente. **Desfazer** abre a tarefa de novo. Quando você conclui uma tarefa recorrente no Todoist, a tarefa correspondente na sua Machine é concluída só daquela vez. Se ela for movida para outro dia, a tarefa na sua Machine também muda de dia.
- Reaberta no Todoist: a tarefa correspondente na sua Machine também é reaberta.
- Título ou data de vencimento alterados no Todoist: a tarefa na sua Machine recebe as alterações.
- Movida para um dia futuro no Todoist: a tarefa na sua Machine é adiada até lá. Se for movida para hoje ou antes, a tarefa adiada volta. Uma tarefa com um horário de Enviar mais tarde mantém esse horário.
- Excluída no Todoist: a tarefa na sua Machine continua aqui, mas deixa de estar vinculada à tarefa no Todoist.

## Suas tarefas no Todoist

Suas tarefas abertas também aparecem no Todoist, inclusive as adiadas e as que estão aguardando, com o título e a data de vencimento: as pessoais em um projeto chamado **Pessoal - The Machine**, e as de trabalho em **Trabalho - The Machine**. Você pode renomear esses projetos. Uma tarefa cuja área ainda não está definida vai para Trabalho e muda de projeto quando a área é definida.

No plano gratuito do Todoist, se não houver espaço para outro projeto, as tarefas vão para a Caixa de entrada. O mesmo acontece quando você compartilha esse projeto. Cada tarefa tem um link **Abrir na The Machine** na descrição. Uma cópia criada sem esse link recebe o rótulo **Machine**.

Quando você adia uma tarefa, a cópia continua aberta e muda para o dia em que ela volta. Quando a tarefa está aguardando outras pessoas, a cópia muda para a data em que é hora de fazer follow-up. O prazo original continua na The Machine e no campo de prazo do Todoist nos planos Pro e Business, a menos que você já tenha definido um prazo lá.

Se você mesmo mover uma cópia para um dia futuro, a tarefa na sua Machine também muda, assim como as outras cópias. Uma data definida pela The Machine nunca conta como um novo adiamento.

Em cada projeto, sua Machine cria três seções, na mesma ordem das tarefas na The Machine: **Precisa de você** no topo, depois **Aguardando** e **Depois** (adiadas), cada uma com a data em que as tarefas voltam. Essas seções são criadas uma vez e nunca são excluídas, e suas próprias seções continuam como estão. Se você arrastar uma cópia para outro lugar, ela fica lá até a tarefa correspondente mudar de seção.

Uma cópia reservada para uma notificação programada continua aberta e recebe essa data até a tarefa correspondente ser concluída ou a reserva terminar. Caso contrário, uma tarefa que parece concluída é marcada como concluída no Todoist e reaberta se voltar. Um novo título definido aqui também é aplicado à cópia, a menos que você tenha alterado o título no Todoist desde então. Nesse caso, vale o título definido por você no Todoist.

As mensagens da tarefa continuam aqui. Um projeto chamado **The Machine** que já existia passa a se chamar **Trabalho - The Machine**, com suas tarefas.

- Cópia movida para um dia futuro no Todoist: a tarefa na sua Machine é adiada até lá, e a data de vencimento não muda.
- Concluída ou marcada como Não precisa aqui: a tarefa também é concluída no Todoist, inclusive se for uma das suas próprias tarefas. **Desfazer** reabre a tarefa no Todoist. Nada é excluído do Todoist.
- Cópia excluída no Todoist: a tarefa na sua Machine é concluída como Não precisa, com a opção **Desfazer**.
- Tarefa movida para um projeto compartilhado ou atribuída a outra pessoa: sua Machine para de alterá-la.
- Concluída no Todoist: a tarefa na sua Machine também é concluída, como acontece com suas próprias tarefas.

Com vários apps de tarefas conectados (Todoist e Microsoft To Do, ou duas contas do Todoist), cada um recebe todas as tarefas. Concluir uma tarefa em um app conclui a tarefa na sua Machine e suas cópias nos outros apps.

Para parar isso, desative **Adicionar e concluir tarefas** em **Detalhes**. Suas tarefas ainda serão adicionadas. Se você ativar essa opção novamente, só o que decidir a partir daí vai para o Todoist.

## Conectar

1. No painel: **Conexões**, **+ Adicionar**, Todoist. Ou, na página de configuração de uma Machine hospedada em app.themachine.computer/setup: **Mais fontes**, Todoist. No seu próprio computador, primeiro pareie sua Machine com sua conta.
2. Pressione **Entrar com o Todoist** e permita o acesso.
3. Ao voltar para a The Machine, ela verifica o acesso na hora e mostra sua conta do Todoist.

Não é necessário escolher Trabalho ou Pessoal: o cartão mostra **Trabalho e pessoal**.

## Colar um token de API

Em **Ou cole um token de API**, pressione **Criar seu token**. O Todoist abre **Configurações**, **Integrações**, **Desenvolvedor**. Copie seu token de API, cole-o e pressione **Conectar**. No seu próprio computador, `assistant connect todoist` também solicita o token.

## Remover

- No painel: **Conexões**, abra o Todoist, selecione **Detalhes** e depois **Desconectar**. O que já foi importado continua aqui, e nada muda no Todoist. Sua Machine esquece o acesso.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado do Todoist na página de configuração.

## Revogar o acesso no Todoist

No Todoist: **Configurações**, **Integrações**, **Conectado** e, em seguida, remova a The Machine. Se você colou um token, redefina-o em **Desenvolvedor**.
