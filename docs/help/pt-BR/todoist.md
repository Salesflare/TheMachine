---
title: Todoist
area: connections
summary: As tarefas do Todoist que importam agora viram tarefas na sua Machine, e as tarefas da sua Machine também aparecem no Todoist. Feito em um lado significa feito nos dois.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 81f036bf9ce3e83f
---
## O que ela lê

Suas próprias tarefas no Todoist. Uma tarefa vira uma tarefa da sua Machine quando chega a hora:

- Vence hoje ou venceu nas últimas duas semanas.
- Foi adicionada na última semana.

O restante da sua lista fica em segundo plano: ajuda a responder perguntas e a preencher seu [Graph](graph.md), sem virar tarefa da sua Machine. Uma tarefa vira tarefa da sua Machine quando vence.

O título continua sendo seu, assim como o prazo. A Machine preenche o restante, como faz com qualquer tarefa que você adiciona.

Projetos compartilhados ficam de fora, assim como tarefas adicionadas por outra pessoa ou atribuídas a você.

## Feito em qualquer lado

- Feita no Todoist: a tarefa correspondente da sua Machine é concluída automaticamente. **Desfazer** abre a tarefa de novo. Se uma tarefa recorrente for concluída no Todoist, a tarefa da sua Machine é concluída só para aquela ocorrência. Se ela for movida para outro dia, a tarefa da sua Machine também muda de dia.
- Reaberta no Todoist: a tarefa da sua Machine é aberta de novo.
- Título ou prazo alterado no Todoist: a tarefa da sua Machine é atualizada.
- Excluída no Todoist: a tarefa da sua Machine continua aqui, mas deixa de estar vinculada à tarefa.

## Suas tarefas no Todoist

Suas tarefas em **Para você** também aparecem no Todoist, com o rótulo **Machine** e o prazo: as pessoais ficam em um projeto chamado **Pessoal - The Machine**, e as de trabalho, em **Trabalho - The Machine**. Você pode renomear esses projetos. Uma tarefa cuja área ainda não está definida vai para Trabalho e é movida quando a área é identificada.

No plano gratuito do Todoist, se não houver espaço para outro projeto, as tarefas vão para a Caixa de entrada. O mesmo acontece quando você compartilha esse projeto. Cada tarefa tem um link para a própria tarefa da sua Machine e para o chat correspondente.

Quando uma tarefa sai de **Para você** (fica aguardando outras pessoas ou você a adia), a cópia no Todoist é marcada como feita. Ela é reaberta quando a tarefa volta. As mensagens da tarefa continuam aqui. Um projeto chamado **The Machine**, criado anteriormente, passa a se chamar **Trabalho - The Machine**, junto com as tarefas dele.

- Feita ou marcada como Não precisa aqui: a tarefa também é concluída no Todoist, inclusive se for uma das suas próprias tarefas. **Desfazer** a reabre no Todoist. Nada é excluído de lá.
- Cópia excluída no Todoist: a tarefa da sua Machine é encerrada como Não precisa, com a opção **Desfazer**.
- Tarefa movida para um projeto compartilhado ou atribuída a outra pessoa: sua Machine deixa de alterá-la.
- Feita no Todoist: a tarefa da sua Machine é encerrada aqui, como acontece com suas próprias tarefas.

Quando vários apps de tarefas estão conectados (Todoist e Microsoft To Do, ou duas contas do Todoist), todos recebem todas as tarefas da sua Machine. Se uma tarefa for concluída em um app, ela é encerrada aqui e também nas cópias dos outros apps.

Para parar isso, desative **Pode fazer coisas** em **Detalhes**. Suas tarefas ainda serão importadas. Quando você ativar de novo, só o que decidir a partir daí será enviado ao Todoist.

## Conectar

1. No painel: **Conexões**, **+ Adicionar**, Todoist. Ou, na página de configuração de uma Machine hospedada, em app.themachine.computer/setup: **Mais fontes**, Todoist. No seu próprio computador, primeiro conecte sua Machine à sua conta.
2. Pressione **Entrar com Todoist** e permita o acesso.
3. Ao voltar para The Machine, ela verifica o login na hora e mostra sua conta do Todoist.

Escolha **Trabalho** ou **Pessoal**, como em qualquer conexão. As tarefas do Todoist viram tarefas da sua Machine nessa área.

## Cole um token de API

Em **Ou cole um token de API**, pressione **Criar seu token**. O Todoist abre **Configurações**, **Integrações**, **Desenvolvedor**. Copie seu token de API, cole-o e pressione **Conectar**. No seu próprio computador, `assistant connect todoist` também pede o token.

## Remover

- No painel: **Conexões**, abra Todoist, **Detalhes** e depois **Desconectar**. O que já foi importado continua aqui, e nada muda no Todoist. Sua Machine deixa de lembrar o login.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado da conexão na página de configuração.

## Revogar o acesso no Todoist

No Todoist: **Configurações**, **Integrações**, **Conectado** e remova The Machine. Se você colou um token, redefina-o em **Desenvolvedor**.
