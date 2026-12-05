---
title: Todoist
area: connections
summary: As tarefas do Todoist que importam agora viram tarefas, e as suas tarefas também aparecem no Todoist. Quando você conclui uma em um dos dois, ela é concluída nos dois.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 9ce07ab0d6bc55cb
---
## O que o Todoist lê

Suas próprias tarefas no Todoist. Uma tarefa vira uma tarefa quando importa agora:

- Vence hoje ou venceu nas últimas duas semanas.
- Foi adicionada na última semana.

O restante da sua lista fica em segundo plano: ajuda a responder perguntas e preencher seu [Graph](graph.md), sem virar tarefa. Uma tarefa vira tarefa quando chega a data de vencimento.

O título continua sendo seu, assim como a data de vencimento. A The Machine preenche o restante, como faz com qualquer tarefa que você adiciona.

Projetos compartilhados ficam de fora, assim como tarefas adicionadas por outra pessoa ou atribuídas a você.

O Todoist reúne Trabalho e pessoal, então cada tarefa vai para Trabalho ou Pessoal de acordo com o assunto, como uma tarefa que você adiciona. Uma tarefa que você coloca em **Trabalho - The Machine** ou **Pessoal - The Machine** vai para esse lado. Mude-a para o outro projeto e a tarefa correspondente também muda. O Todoist nunca é compartilhado com um Fleet de Trabalho.

## Conclua em um dos dois

- Concluída no Todoist: a tarefa correspondente é fechada automaticamente. **Desfazer** abre a tarefa novamente. Quando você conclui uma tarefa recorrente no Todoist, a tarefa correspondente é fechada só para aquela ocorrência. Se ela for movida para outro dia, a tarefa correspondente também é movida.
- Reaberta no Todoist: a tarefa correspondente é aberta novamente.
- Título ou data de vencimento alterados no Todoist: a tarefa correspondente recebe essas alterações.
- Movida para um dia posterior no Todoist: a tarefa correspondente é adiada até esse dia. Se for movida para hoje ou para uma data anterior, uma tarefa adiada volta. Uma tarefa com um Enviar mais tarde mantém o horário.
- Excluída no Todoist: a tarefa correspondente continua aqui, mas deixa de estar vinculada à tarefa do Todoist.

## Suas tarefas no Todoist

Suas tarefas em **Para você** também aparecem no Todoist, com o marcador **machine** e a data de vencimento: as pessoais em um projeto chamado **Pessoal - The Machine** e as de trabalho em **Trabalho - The Machine**. Você pode renomear esses projetos. Uma tarefa cuja área ainda não está definida vai para Trabalho e muda de projeto quando a área é definida.

No plano gratuito do Todoist, se não houver espaço para outro projeto, as tarefas vão para sua Caixa de entrada. O mesmo acontece se você compartilhar esse projeto. Cada tarefa tem um link para a tarefa correspondente e o chat.

Quando você adia uma tarefa, a cópia continua aberta e é movida para o dia em que volta. Quando ela está aguardando outras pessoas, a cópia recebe o marcador **aguardando** e é movida para a data em que é hora de acompanhar. A data de vencimento da própria tarefa continua sendo o prazo da tarefa no Todoist (nos planos Pro e Business, a menos que ela tenha um dos seus prazos) ou uma linha "Vence" na descrição. Em **Para você**, só aparece o que a sua Machine adicionou.

As mensagens da tarefa continuam aqui. Um projeto chamado **The Machine** criado anteriormente passa a se chamar **Trabalho - The Machine**, junto com as tarefas dele.

- Se você mover uma cópia para um dia posterior no Todoist: a tarefa correspondente é adiada até esse dia, e a data de vencimento não muda.
- Se você concluir ou marcar como Não precisa aqui: a tarefa também é concluída no Todoist, mesmo que seja uma das suas próprias tarefas. **Desfazer** abre a tarefa novamente no Todoist. Nada é excluído de lá.
- Se você excluir a cópia no Todoist: a tarefa correspondente é fechada como Não precisa, com a opção **Desfazer**.
- Se você mover uma tarefa para um projeto compartilhado ou atribuí-la a outra pessoa: sua Machine para de alterá-la.
- Se você concluir a tarefa no Todoist: a tarefa correspondente é fechada aqui, como acontece com as suas próprias tarefas.

Quando vários apps de tarefas estão conectados (Todoist e Microsoft To Do, ou duas contas do Todoist), cada um recebe todas as tarefas. Concluir uma tarefa em um app fecha a tarefa correspondente aqui e também as cópias nos outros apps.

Para interromper isso, desative **Adicionar e concluir tarefas** em **Detalhes**. Suas tarefas ainda serão importadas. Quando você ativar essa opção novamente, só o que decidir a partir daí será enviado ao Todoist.

## Conectar o Todoist

1. No painel: **Conexões**, **+ Adicionar**, Todoist. Ou, na página de configuração de uma Machine hospedada, em app.themachine.computer/setup: **Mais fontes**, Todoist. No seu próprio computador, primeiro conecte sua conta.
2. Pressione **Entrar com Todoist** e permita o acesso.
3. Ao voltar para a The Machine, a conexão é verificada na hora e sua conta do Todoist aparece.

Não é preciso escolher Trabalho ou Pessoal: o cartão mostra **Trabalho e pessoal**.

## Cole um token de API

Em **Ou cole um token de API**, pressione **Criar seu token**. O Todoist abre **Configurações**, **Integrações**, **Desenvolvedor**. Copie seu token de API, cole-o e pressione **Conectar**. No seu próprio computador, `assistant connect todoist` também pede o token.

## Remover o Todoist

- No painel: **Conexões**, abra Todoist, selecione **Detalhes** e depois **Desconectar**. O que já foi importado continua aqui, e nada muda no Todoist. Sua Machine esquece a conexão.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado do Todoist na página de configuração.

## Revogar o acesso no Todoist

No Todoist: **Configurações**, **Integrações**, **Conectado** e, em seguida, remova The Machine. Se você colou um token, redefina-o em **Desenvolvedor**.
