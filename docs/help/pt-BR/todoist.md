---
title: Todoist
area: connections
summary: As tarefas do Todoist que importam agora viram tarefas na sua Machine, e as tarefas da sua Machine também aparecem no Todoist. Ao concluir em um dos lados, a tarefa fica concluída nos dois.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 996ce0845bc84f5a
---
## O que ele lê

Suas tarefas no Todoist. Uma tarefa vira uma tarefa da sua Machine quando importa agora:

- Vence hoje ou venceu nas últimas duas semanas.
- Foi adicionada na última semana.

O restante da sua lista fica em segundo plano: ajuda a responder perguntas e preencher seu [Graph](graph.md), mas não vira tarefa da sua Machine. Uma tarefa vira uma tarefa da sua Machine quando chega o prazo.

O título e a data de vencimento continuam sendo seus. A Machine preenche o restante, como faz com qualquer tarefa que você adiciona.

Projetos compartilhados ficam de fora, assim como tarefas adicionadas por outra pessoa ou atribuídas a você.

O Todoist reúne tarefas de trabalho e pessoais, então cada tarefa vai para Trabalho ou Pessoal, de acordo com o assunto, como acontece com uma tarefa que você adiciona. Uma tarefa que você colocar em **Work - The Machine** ou **Personal - The Machine** vai para esse lado. Mude-a para o outro e a tarefa correspondente também muda. O Todoist nunca é compartilhado com um Fleet de Trabalho.

## Concluídas em qualquer um dos lados

- Concluída no Todoist: a tarefa da sua Machine é concluída automaticamente. **Desfazer** reabre a tarefa. Se uma tarefa recorrente for concluída lá, a tarefa da sua Machine é concluída apenas naquela ocorrência. Se ela for movida para outro dia, a tarefa da sua Machine também muda de dia.
- Reaberta no Todoist: a tarefa da sua Machine também é reaberta.
- Novo título ou prazo no Todoist: a tarefa da sua Machine é atualizada.
- Excluída no Todoist: a tarefa da sua Machine continua aqui, sem vínculo com a tarefa do Todoist.

## Suas tarefas no Todoist

Suas tarefas em **Para você** também aparecem no Todoist, com o rótulo **Machine** e a data de vencimento: as pessoais em um projeto chamado **Personal - The Machine** e as de trabalho em **Work - The Machine**. Você pode renomear esses projetos. Uma tarefa cujo tipo ainda não está claro vai para Trabalho e muda de projeto quando o tipo é definido.

No plano gratuito do Todoist, quando não há espaço para outro projeto, as tarefas vão para a Caixa de entrada. O mesmo acontece quando você compartilha esse projeto. Cada tarefa tem um link para ela e para o chat correspondente.

Quando uma tarefa sai de **Para você** (porque está aguardando outras pessoas ou porque você a adia), a cópia no Todoist é marcada como concluída. Ela é reaberta quando a tarefa volta. As mensagens da tarefa continuam aqui. Um projeto chamado **The Machine**, criado anteriormente, passa a se chamar **Work - The Machine**, com as tarefas dele.

- Concluída ou marcada como Não precisa aqui: a tarefa correspondente também é concluída no Todoist, mesmo que seja uma das suas próprias tarefas. **Desfazer** reabre a tarefa lá. Nada é excluído no Todoist.
- Cópia excluída no Todoist: a tarefa da sua Machine é concluída como Não precisa, com a opção **Desfazer**.
- Tarefa movida para um projeto compartilhado ou atribuída a outra pessoa: sua Machine para de alterá-la.
- Concluída no Todoist: a tarefa da sua Machine é concluída aqui, assim como acontece com suas próprias tarefas.

Quando vários apps de tarefas estão conectados (Todoist e Microsoft To Do, ou duas contas do Todoist), cada um recebe todas as tarefas. Concluir uma tarefa em um app também a conclui aqui e nas cópias dos outros apps.

Para parar isso, desative **Adicionar e concluir tarefas** em **Detalhes**. Suas tarefas ainda serão importadas. Quando você ativar a opção novamente, só o que decidir a partir daí será enviado ao Todoist.

## Conectar

1. No painel: **Conexões**, **+ Adicionar**, Todoist. Ou, na página de configuração de uma Machine hospedada, em app.themachine.computer/setup: **Mais fontes**, Todoist. No seu próprio computador, primeiro conecte sua conta.
2. Toque em **Entrar com o Todoist** e permita o acesso.
3. Ao voltar para The Machine, ela verifica o acesso imediatamente e mostra sua conta do Todoist.

Não é preciso escolher entre Trabalho e Pessoal: o cartão mostra **Trabalho e pessoal**.

## Colar um token de API

Em **Ou cole um token de API**, toque em **Criar seu token**. No Todoist, acesse **Configurações**, **Integrações**, **Desenvolvedor**. Copie seu token de API, cole-o e toque em **Conectar**. No seu próprio computador, `assistant connect todoist` também solicita o token.

## Remover

- No painel: **Conexões**, abra o Todoist, toque em **Detalhes** e depois em **Desconectar**. O que já foi importado continua aqui, e nada muda no Todoist. Sua Machine esquece o acesso.
- Em uma Machine hospedada, você também pode tocar em **Remover** ao lado do Todoist na página de configuração.

## Revogar o acesso no Todoist

No Todoist, acesse **Configurações**, **Integrações**, **Conectado** e remova The Machine. Se você colou um token, redefina-o em **Desenvolvedor**.
