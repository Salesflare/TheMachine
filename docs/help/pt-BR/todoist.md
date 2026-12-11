---
title: Todoist
area: connections
summary: As tarefas do Todoist que importam agora viram tarefas na The Machine, e as tarefas da The Machine também aparecem no Todoist. Se você concluir em um dos dois, a tarefa fica concluída nos dois.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 5ca0d2b87655fe23
---
## O que ela lê

Suas próprias tarefas no Todoist. Uma tarefa vira uma tarefa na The Machine quando passa a importar:

- Vence hoje ou venceu nas últimas duas semanas.
- Foi adicionada na última semana.

O restante da sua lista fica em segundo plano: ajuda a responder perguntas e preencher seu [Graph](graph.md), mas não vira tarefa na The Machine. Uma tarefa vira uma tarefa na The Machine quando chega a data de vencimento.

O título e a data de vencimento continuam como você definiu. A The Machine preenche o restante, como faz com qualquer tarefa que você adiciona.

Projetos compartilhados ficam de fora, assim como tarefas adicionadas por outra pessoa ou atribuídas a você.

O Todoist reúne tarefas de trabalho e pessoais, então cada tarefa vai para Trabalho ou Pessoal, de acordo com o assunto, como acontece com as tarefas que você adiciona. Uma tarefa colocada em **Trabalho - The Machine** ou **Pessoal - The Machine** vai para o lado correspondente. Mova-a para o outro projeto e a tarefa na The Machine também muda de lado. O Todoist nunca é compartilhado com um Fleet de Trabalho.

## Concluídas nos dois lados

- Concluída no Todoist: a tarefa correspondente na The Machine é fechada automaticamente. **Desfazer** reabre a tarefa. Quando você conclui uma tarefa recorrente no Todoist, a tarefa na The Machine é fechada para aquela ocorrência. Se a tarefa for movida para outro dia, a tarefa na The Machine também muda de dia.
- Reaberta no Todoist: a tarefa na The Machine também é reaberta.
- Novo título ou data de vencimento no Todoist: a tarefa na The Machine é atualizada.
- Movida para uma data futura no Todoist: a tarefa na The Machine é adiada até lá. Se for movida para hoje ou uma data anterior, a tarefa adiada volta. Uma tarefa com Enviar mais tarde mantém o horário.
- Excluída no Todoist: a tarefa na The Machine continua aqui, mas deixa de estar vinculada à tarefa do Todoist.

## Suas tarefas no Todoist

Suas tarefas abertas também aparecem no Todoist, inclusive as adiadas e as que estão aguardando, com título e data de vencimento: as pessoais em um projeto chamado **Pessoal - The Machine** e as de trabalho em **Trabalho - The Machine**. Você pode renomear esses projetos. Uma tarefa cuja área ainda não está definida vai para Trabalho e muda de lado quando a área é definida.

No plano gratuito do Todoist, se não houver espaço para outro projeto, as tarefas vão para a Caixa de entrada. Isso também acontece quando você compartilha o projeto. Cada tarefa inclui um link **Abrir na The Machine** na descrição. Uma cópia criada sem esse link recebe o rótulo **machine**.

Quando você adia uma tarefa, a cópia continua aberta e vai para o dia em que ela volta. Enquanto ela aguarda outras pessoas, a cópia vai para a data em que é hora de verificar o andamento. O prazo original continua na The Machine e no campo de prazo do Todoist nos planos Pro e Business, a menos que você já tenha definido um prazo lá.

Em cada projeto, sua Machine cria três seções, na mesma ordem das tarefas na The Machine: **Precisa de você** no topo, depois **Aguardando** e, por fim, **Depois** (adiadas), cada uma com a data em que as tarefas voltam. Elas são criadas uma vez e nunca são excluídas. Suas próprias seções permanecem como estão. Se você arrastar uma cópia para outro lugar, ela fica lá até a tarefa mudar de seção.

Uma cópia retida para uma notificação agendada continua aberta e recebe aquela data até a tarefa ser fechada ou a retenção terminar. Caso contrário, uma tarefa que parece concluída é marcada como concluída no Todoist e reaberta se voltar. Um novo título definido aqui também é aplicado à cópia, a menos que você tenha alterado o título no Todoist desde então. Nesse caso, vale o título do Todoist.

As mensagens da tarefa continuam aqui. Um projeto chamado **The Machine** criado anteriormente passa a se chamar **Trabalho - The Machine**, junto com as tarefas dele.

- Cópia movida para uma data futura no Todoist: a tarefa na The Machine é adiada até lá, mas a data de vencimento continua igual.
- Concluída ou marcada como Não precisa aqui: a tarefa também é concluída no Todoist, inclusive se for uma das suas próprias tarefas. **Desfazer** reabre a tarefa no Todoist. Nada é excluído do Todoist.
- Cópia excluída no Todoist: a tarefa na The Machine é fechada como Não precisa, com a opção **Desfazer**.
- Tarefa movida para um projeto compartilhado ou atribuída a outra pessoa: sua Machine para de alterá-la.
- Concluída no Todoist: a tarefa na The Machine é fechada aqui, assim como acontece com suas próprias tarefas.

Se você conectar vários apps de tarefas, como Todoist e Microsoft To Do ou duas contas do Todoist, cada app recebe todas as tarefas da The Machine. Concluir uma tarefa em um app fecha a tarefa aqui e também as cópias nos outros apps.

Para desativar isso, desative **Adicionar e concluir tarefas** em **Detalhes**. Suas tarefas ainda serão importadas. Se você ativar de novo, só o que decidir a partir daí será enviado ao Todoist.

## Conectar

1. No painel: **Conexões**, **+ Adicionar**, Todoist. Ou, na página de configuração de uma Machine hospedada, em app.themachine.computer/setup: **Mais fontes**, Todoist. No seu próprio computador, primeiro vincule sua conta.
2. Pressione **Entrar com o Todoist** e autorize o acesso.
3. Ao voltar para a The Machine, ela verifica o acesso imediatamente e mostra sua conta do Todoist.

Não é preciso escolher entre Trabalho e Pessoal: o cartão mostra **Trabalho e pessoal**.

## Cole um token de API

Em **Ou cole um token de API**, pressione **Criar seu token**. O Todoist abre **Configurações**, **Integrações**, **Desenvolvedor**. Copie seu token de API, cole-o e pressione **Conectar**. No seu próprio computador, `assistant connect todoist` também solicita o token.

## Remover

- No painel: **Conexões**, abra o Todoist, selecione **Detalhes** e depois **Desconectar**. O que já foi importado continua aqui, e nada muda no Todoist. Sua Machine esquece o acesso.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado do Todoist na página de configuração.

## Revogar o acesso no Todoist

No Todoist: **Configurações**, **Integrações**, **Conectado** e remova a The Machine. Se você colou um token, redefina-o em **Desenvolvedor**.
