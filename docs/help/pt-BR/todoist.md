---
title: Todoist
area: connections
summary: As tarefas do Todoist que importam agora viram tarefas na sua Machine, e as tarefas da sua Machine também aparecem no Todoist. Concluir em um lado conclui nos dois.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 8c4c8b693b463b2e
---
## O que ela lê

Suas tarefas no Todoist. Uma tarefa entra em **Para você** quando importa agora:

- Vence hoje ou venceu nas últimas duas semanas.
- Foi adicionada na última semana.

O restante da sua lista fica em segundo plano: ajuda a responder perguntas e preencher seu [Graph](graph.md), sem virar tarefa. Uma tarefa entra em **Para você** quando chega o prazo.

O título e o prazo continuam como você definiu. A The Machine preenche o restante, como faz com qualquer tarefa que você adiciona.

Projetos compartilhados ficam de fora, assim como tarefas adicionadas por outra pessoa ou atribuídas a você.

## Concluída em qualquer um dos lados

- Concluída no Todoist: a tarefa correspondente na sua Machine é concluída automaticamente. **Desfazer** reabre a tarefa. Se uma tarefa recorrente for concluída por lá, a tarefa correspondente na sua Machine é concluída só naquela ocorrência. Se ela for transferida para outro dia, a tarefa correspondente também muda de dia.
- Reaberta no Todoist: a tarefa correspondente na sua Machine é reaberta.
- Título ou prazo alterado no Todoist: a tarefa correspondente na sua Machine é atualizada.
- Excluída no Todoist: a tarefa correspondente continua aqui, mas deixa de estar vinculada à tarefa do Todoist.

## Suas tarefas no Todoist

As tarefas em **Para você** também aparecem no Todoist, com o rótulo **machine** e o prazo: as pessoais ficam em um projeto chamado **Pessoal - The Machine** e as de trabalho, em **Trabalho - The Machine**. Você pode renomear esses projetos. Uma tarefa cuja área ainda não está definida vai para Trabalho e muda de projeto quando a área é definida.

No plano gratuito do Todoist, se não houver espaço para outro projeto, as tarefas vão para a Caixa de entrada. O mesmo acontece quando você compartilha esse projeto. Cada tarefa tem um link para a tarefa correspondente na sua Machine e para o chat.

Quando uma tarefa sai de **Para você** (porque fica aguardando outras pessoas ou porque você a adia), a cópia dela é marcada como concluída no Todoist e volta a ser aberta quando a tarefa retorna. As mensagens da tarefa continuam aqui. Um projeto chamado **The Machine**, criado antes, passa a se chamar **Trabalho - The Machine**, junto com as tarefas dele.

- Concluída ou marcada como **Não precisa** aqui: a tarefa também é concluída no Todoist, inclusive se for uma das suas próprias tarefas. **Desfazer** reabre a tarefa por lá. Nada é excluído no Todoist.
- Cópia excluída no Todoist: a tarefa correspondente na sua Machine é encerrada como **Não precisa**, com a opção **Desfazer**.
- Tarefa movida para um projeto compartilhado ou atribuída a outra pessoa: sua Machine para de alterá-la.
- Concluída no Todoist: a tarefa correspondente é encerrada aqui, assim como acontece com suas próprias tarefas.

Para interromper essa sincronização, desative **Pode fazer coisas** em **Detalhes**. Suas tarefas ainda serão importadas. Quando você ativar a opção novamente, só o que decidir a partir daí será enviado ao Todoist. Com um app de tarefas conectado, ele recebe todas as suas tarefas. Com vários (Todoist e Microsoft To Do, ou duas contas do Todoist), cada um recebe as tarefas da própria área. Se houver dois na mesma área, só o primeiro recebe as tarefas.

## Conectar

1. No painel: **Conexões**, **+ Adicionar**, Todoist. Ou, na página de configuração de uma Machine hospedada em app.themachine.computer/setup: **Mais fontes**, Todoist. No seu computador, primeiro vincule a Machine à sua conta.
2. Clique em **Entrar com Todoist** e autorize o acesso.
3. Ao voltar para The Machine, ela verifica o acesso na hora e mostra sua conta do Todoist.

Escolha **Trabalho** ou **Pessoal**, como em qualquer conexão. As tarefas dela viram tarefas nessa área.

## Cole um token de API

Em **Ou cole um token de API**, clique em **Criar seu token**. O Todoist abre **Configurações**, **Integrações**, **Desenvolvedor**. Copie seu token de API, cole-o e clique em **Conectar**. No seu computador, `assistant connect todoist` também solicita o token.

## Remover

- No painel: **Conexões**, abra o Todoist e selecione **Detalhes** e **Desconectar**. O que já foi importado permanece, e nada muda no Todoist. Sua Machine esquece o acesso.
- Em uma Machine hospedada, você também pode clicar em **Remover** ao lado do Todoist na página de configuração.

## Revogar o acesso no Todoist

No Todoist: **Configurações**, **Integrações**, **Conectado** e remova The Machine. Se você colou um token, redefina-o em **Desenvolvedor**.
