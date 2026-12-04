---
title: Todoist
area: connections
summary: As tarefas do Todoist que importam agora viram tarefas na sua Machine, e as tarefas da sua Machine aparecem no Todoist. Conclua em um lado e elas ficam concluídas nos dois.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: c76846a55ac5e2b7
---
## O que a conexão lê

Suas próprias tarefas no Todoist. Uma tarefa vira uma tarefa na sua Machine quando importa agora:

- Vence hoje ou venceu nas últimas duas semanas.
- Foi adicionada na última semana.

O restante da sua lista fica em segundo plano: ajuda a responder perguntas e a preencher seu [Graph](graph.md), sem virar uma tarefa na sua Machine. Uma tarefa só vira uma tarefa na sua Machine quando vence.

O título continua sendo seu, assim como a data de vencimento. A Machine preenche o restante, como faz com qualquer tarefa que você adiciona.

Projetos compartilhados ficam de fora, assim como tarefas adicionadas por outra pessoa ou atribuídas a você.

## Concluído nos dois lados

- Concluída no Todoist: a tarefa da sua Machine é concluída automaticamente. **Desfazer** reabre a tarefa. Se uma tarefa recorrente for concluída no Todoist, a tarefa da sua Machine é concluída só para aquela ocorrência. Se ela for movida para outro dia, a tarefa da sua Machine também muda de dia.
- Reaberta no Todoist: a tarefa da sua Machine é reaberta.
- Novo título ou nova data de vencimento no Todoist: a tarefa da sua Machine é atualizada.
- Excluída no Todoist: a tarefa da sua Machine continua aqui, sem vínculo com a tarefa do Todoist.

## Suas tarefas da Machine no Todoist

Novas tarefas da sua Machine na área da conexão (Trabalho ou Pessoal) também aparecem no Todoist, em um projeto chamado **The Machine**, com o marcador **machine** e a data de vencimento. No plano gratuito do Todoist, se não houver espaço para outro projeto, elas vão para a Caixa de entrada. O mesmo acontece quando você compartilha esse projeto. Cada tarefa tem um link para ela e para o chat correspondente.

As mensagens da tarefa continuam aqui. Uma tarefa cuja área não está definida fica de fora.

- Concluída ou marcada como Não precisa aqui: a tarefa correspondente também é concluída no Todoist, inclusive se for uma das suas próprias tarefas. **Desfazer** reabre a tarefa lá. Nada é excluído do Todoist.
- Cópia excluída no Todoist: a tarefa da sua Machine é fechada como Não precisa, com a opção **Desfazer**.
- Se você mover uma tarefa para um projeto compartilhado ou atribuí-la a outra pessoa, sua Machine para de alterá-la.
- Concluída no Todoist: a tarefa da sua Machine é concluída aqui, assim como acontece com suas próprias tarefas.

Para interromper isso, desative **Pode fazer coisas** em **Detalhes**. Suas tarefas ainda serão importadas. Se ativar de novo, só o que você decidir a partir desse momento será enviado ao Todoist. Se houver duas conexões com o Todoist na mesma área, as cópias vão para a primeira.

## Conectar

1. No painel: **Conexões**, **+ Adicionar**, Todoist. Ou, na página de configuração de uma Machine hospedada, em app.themachine.computer/setup: **Mais fontes**, Todoist. No seu próprio computador, primeiro vincule sua conta.
2. Clique em **Entrar com o Todoist** e autorize o acesso.
3. Ao voltar para The Machine, a conexão verifica o login na hora e mostra sua conta do Todoist.

Escolha **Trabalho** ou **Pessoal**, como em qualquer conexão. As tarefas do Todoist viram tarefas da sua Machine nessa área.

## Colar um token de API

Em **Ou cole um token de API**, clique em **Criar seu token**. O Todoist abre **Configurações**, **Integrações**, **Desenvolvedor**. Copie seu token de API, cole-o e clique em **Conectar**. No seu próprio computador, `assistant connect todoist` também solicita o token.

## Remover a conexão

- No painel: **Conexões**, abra o Todoist e selecione **Detalhes** e **Desconectar**. O que já foi importado continua aqui, e nada muda no Todoist. Sua Machine esquece o login.
- Em uma Machine hospedada, você também pode clicar em **Remover** ao lado da conexão na página de configuração.

## Revogar o acesso no Todoist

No Todoist, acesse **Configurações**, **Integrações**, **Conectado** e remova The Machine. Se você colou um token, redefina-o em **Desenvolvedor**.
