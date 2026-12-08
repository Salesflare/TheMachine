---
title: Todoist
area: connections
summary: As tarefas do Todoist que importam agora viram tarefas aqui, e as suas tarefas daqui também aparecem no Todoist. Se você concluir em um dos lados, ela fica concluída nos dois.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: e96272ef8c814986
---
## O que é lido

Suas tarefas no Todoist. Uma tarefa vira uma tarefa aqui quando é importante agora:

- Vence hoje ou venceu nas últimas duas semanas.
- Foi adicionada na última semana.

O restante da sua lista fica em segundo plano: ajuda a responder perguntas e preencher seu [Graph](graph.md), mas não vira tarefa aqui. Uma tarefa vira tarefa aqui quando vence.

O título e a data de vencimento continuam sendo os que você definiu. A The Machine preenche o restante, como faz com qualquer tarefa que você adiciona.

Projetos compartilhados ficam de fora, assim como as tarefas adicionadas por outra pessoa ou atribuídas a você.

O Todoist inclui Trabalho e Pessoal, então cada tarefa vai para Trabalho ou Pessoal, de acordo com o assunto, como acontece com uma tarefa que você adiciona. Uma tarefa que você coloca em **Trabalho - The Machine** ou **Pessoal - The Machine** vai para essa categoria. Mova-a para a outra e a tarefa correspondente também muda. O Todoist nunca é compartilhado com um Fleet de Trabalho.

## Conclua em qualquer um dos lados

- Concluída no Todoist: a tarefa correspondente é concluída automaticamente. **Desfazer** reabre a tarefa. Se você concluir uma tarefa recorrente, a tarefa correspondente é concluída apenas naquela ocorrência. Se ela for movida para outro dia, a tarefa correspondente também muda de dia.
- Reaberta no Todoist: a tarefa correspondente também é reaberta.
- Novo título ou nova data de vencimento no Todoist: a tarefa correspondente recebe essas alterações.
- Movida para um dia posterior no Todoist: a tarefa correspondente é adiada até esse dia. Se for movida para hoje ou para uma data anterior, a tarefa adiada volta. Uma tarefa com **Enviar mais tarde** mantém o horário definido.
- Excluída no Todoist: a tarefa correspondente continua aqui, mas deixa de estar vinculada à tarefa do Todoist.

## Suas tarefas no Todoist

Suas tarefas em aberto também aparecem no Todoist, incluindo as adiadas e as que estão **aguardando**, com o marcador **machine** e a data de vencimento: as pessoais em um projeto chamado **Pessoal - The Machine**, e as de trabalho em **Trabalho - The Machine**. Você pode renomear esses projetos. Uma tarefa cuja categoria ainda não está definida vai para Trabalho e muda de categoria quando ela é definida.

No plano gratuito do Todoist, se não houver espaço para outro projeto, as tarefas vão para a Caixa de entrada. Isso também acontece quando você compartilha o projeto. Cada tarefa tem um link para a tarefa correspondente e o chat.

Quando você adia uma tarefa, a cópia continua em aberto e muda para o dia em que ela volta. Quando ela fica aguardando outras pessoas, a cópia recebe o marcador **aguardando** e muda para o dia de fazer o follow-up. A data de vencimento da tarefa continua sendo o prazo definido para a tarefa no Todoist (com Todoist Pro e Business, a menos que você defina uma data) ou uma linha "Prazo" na descrição. Em **Para você**, só aparece o que a sua Machine adicionou.

Uma tarefa que parece concluída é marcada como feita no Todoist e reaberta se voltar. Um novo título definido aqui também é enviado para a cópia, a menos que você tenha alterado o título no Todoist depois disso. Nesse caso, vale o título que você definiu lá.

As mensagens da tarefa continuam aqui. Um projeto chamado **The Machine** criado anteriormente passa a se chamar **Trabalho - The Machine**, e as tarefas dele também são movidas.

- Se você mover uma cópia para um dia posterior no Todoist, a tarefa correspondente é adiada até esse dia e mantém a data de vencimento.
- Se você marcar uma tarefa como Feito ou Não precisa aqui, ela também é concluída no Todoist, mesmo que seja uma das suas próprias tarefas. **Desfazer** reabre a tarefa lá. Nada é excluído no Todoist.
- Se você excluir a cópia no Todoist, a tarefa correspondente é concluída como Não precisa, com a opção **Desfazer**.
- Se você mover uma tarefa para um projeto compartilhado ou atribuí-la a outra pessoa, sua Machine deixa de fazer alterações nela.
- Se você concluir uma tarefa no Todoist, a tarefa correspondente também é concluída aqui, assim como acontece com as suas próprias tarefas.

Quando vários apps de tarefas estão conectados (Todoist e Microsoft To Do, ou duas contas do Todoist), cada um recebe todas as tarefas. Se você concluir uma tarefa em um app, ela é concluída aqui e as cópias nos outros apps também.

Para interromper essa sincronização, desative **Adicionar e concluir tarefas** em **Detalhes**. Suas tarefas ainda serão importadas. Quando você ativar a opção novamente, só o que decidir a partir daí será enviado para o Todoist.

## Conectar

1. No painel: **Conexões**, **+ Adicionar**, Todoist. Ou, na página de configuração de uma Machine hospedada, em app.themachine.computer/setup: **Mais fontes**, Todoist. No seu próprio computador, primeiro pareie a Machine com sua conta.
2. Pressione **Entrar com o Todoist** e autorize o acesso.
3. Ao voltar para a The Machine, ela verifica o acesso imediatamente e mostra sua conta do Todoist.

Não é necessário escolher Trabalho ou Pessoal: o cartão mostra **Trabalho e pessoal**.

## Colar um token de API

Em **Ou cole um token de API**, pressione **Criar seu token**. O Todoist abre **Configurações**, **Integrações**, **Desenvolvedor**. Copie seu token de API, cole-o e pressione **Conectar**. No seu próprio computador, `assistant connect todoist` também pede o token.

## Remover

- No painel: **Conexões**, abra Todoist, selecione **Detalhes** e depois **Desconectar**. O que já foi importado continua aqui, e nada muda no Todoist. Sua Machine esquece o acesso.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado do Todoist na página de configuração.

## Revogar o acesso no Todoist

No Todoist: **Configurações**, **Integrações**, **Conectado** e remova The Machine. Se você colou um token, redefina-o em **Desenvolvedor**.
