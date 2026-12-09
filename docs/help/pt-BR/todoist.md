---
title: Todoist
area: connections
summary: As tarefas do Todoist que importam agora viram tarefas na sua Machine, e as tarefas da sua Machine também aparecem no Todoist. O que você conclui em um lado fica concluído nos dois.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: 145c570782bd4727
---
## O que ela lê

Suas próprias tarefas no Todoist. Uma tarefa vira uma tarefa na sua Machine quando passa a importar agora:

- Vence hoje ou venceu nas últimas duas semanas.
- Foi adicionada na última semana.

O restante da sua lista fica em segundo plano: ajuda a responder perguntas e preencher seu [Graph](graph.md), sem virar tarefa na sua Machine. Uma tarefa vira uma tarefa na sua Machine quando vence.

O título e o prazo continuam sendo seus. A The Machine preenche o restante, como faz com qualquer tarefa que você adiciona.

Projetos compartilhados ficam de fora, assim como as tarefas adicionadas por outra pessoa ou atribuídas a você.

O Todoist reúne Trabalho e pessoal, então cada tarefa vai para Trabalho ou Pessoal, de acordo com o assunto, como uma tarefa que você adiciona. Uma tarefa que você colocar em **Trabalho - The Machine** ou **Pessoal - The Machine** vai para essa área. Mova-a para a outra área e a tarefa correspondente também será movida. O Todoist nunca é compartilhado com um Fleet de Trabalho.

## Concluída em um lado, concluída nos dois

- Concluída no Todoist: a tarefa correspondente é encerrada automaticamente. **Desfazer** reabre a tarefa. Se você concluir uma tarefa recorrente lá, a tarefa correspondente é encerrada só naquela ocorrência; se ela for movida para outro dia, a tarefa correspondente também será movida.
- Reaberta no Todoist: a tarefa correspondente é reaberta.
- Título ou prazo alterado no Todoist: a tarefa correspondente recebe a alteração.
- Movida para um dia mais tarde no Todoist: a tarefa correspondente é adiada até essa data. Se for movida para hoje ou para uma data anterior, uma tarefa adiada volta. Uma tarefa com um horário de Enviar mais tarde mantém esse horário.
- Excluída no Todoist: a tarefa correspondente continua aqui, sem estar mais vinculada à tarefa do Todoist.

## Suas tarefas no Todoist

Suas tarefas em aberto também aparecem no Todoist, inclusive as adiadas e as que estão aguardando, com o título e o prazo: as pessoais em um projeto chamado **Pessoal - The Machine** e as de trabalho em **Trabalho - The Machine**. Você pode renomear esses projetos. Uma tarefa cuja área ainda não está clara vai para Trabalho e muda de área quando isso for definido.

No plano gratuito do Todoist, se não houver espaço para outro projeto, as tarefas vão para a Caixa de entrada. Isso também acontece quando você compartilha o projeto. Cada tarefa tem um link **Abrir na The Machine** na descrição. Uma cópia feita sem esse link recebe o rótulo **machine**.

Quando você adia uma tarefa, a cópia continua aberta e vai para o dia em que ela volta. Quando ela está aguardando outras pessoas, a cópia vai para a data em que é hora de acompanhar. O prazo da tarefa continua sendo o prazo da tarefa no Todoist (nos planos Todoist Pro e Business, a menos que ela tenha um dos seus prazos) ou aparece como uma linha “Vence” na descrição. Na seção **Para você**, só aparecem as tarefas adicionadas pela sua Machine.

Em cada projeto, sua Machine cria três seções, na mesma ordem das suas tarefas na The Machine: **Precisa de você** no topo, depois **Aguardando** e, por fim, **Depois** (adiadas), cada uma com a data em que as tarefas voltam. Elas são criadas uma vez e nunca são excluídas. Suas próprias seções continuam como estão. Arraste uma cópia para outro lugar e ela ficará lá até a tarefa correspondente mudar de seção.

Uma tarefa que parece concluída é marcada como concluída no Todoist e reaberta se voltar. Um novo título definido aqui também é atualizado na cópia, a menos que você tenha alterado o título no Todoist desde então. Nesse caso, vale o título que você definiu lá.

As mensagens da tarefa continuam aqui. Um projeto chamado **The Machine** criado anteriormente passa a se chamar **Trabalho - The Machine**, com as tarefas que já estavam nele.

- Cópia movida para um dia mais tarde no Todoist: a tarefa correspondente é adiada até essa data, e o prazo continua igual.
- Concluída ou marcada como **Não precisa** aqui: a tarefa correspondente também é concluída no Todoist, inclusive se for uma das suas próprias tarefas. **Desfazer** reabre a tarefa lá. Nada é excluído no Todoist.
- Cópia excluída no Todoist: a tarefa correspondente é encerrada como Não precisa, com **Desfazer**.
- Tarefa movida para um projeto compartilhado ou atribuída a outra pessoa: sua Machine deixa de alterá-la.
- Concluída no Todoist: a tarefa correspondente é encerrada aqui, como acontece com suas próprias tarefas.

Quando vários apps de tarefas estão conectados (Todoist e Microsoft To Do, ou duas contas do Todoist), cada um recebe todas as tarefas. Concluir uma tarefa em um app encerra a tarefa aqui e também as cópias nos outros apps.

Para interromper isso, desative **Adicionar e concluir tarefas** em **Detalhes**. Suas tarefas ainda serão importadas. Quando você ativar essa opção novamente, só o que decidir a partir daí será enviado ao Todoist.

## Conectar

1. No painel: **Conexões**, **+ Adicionar**, Todoist. Ou, na página de configuração de uma Machine hospedada em app.themachine.computer/setup: **Mais fontes**, Todoist. No seu próprio computador, primeiro pareie a Machine com sua conta.
2. Pressione **Fazer login com Todoist** e autorize o acesso.
3. De volta à The Machine, a conexão é verificada na hora e sua conta do Todoist é exibida.

Não é preciso escolher Trabalho ou Pessoal: o cartão mostra **Trabalho e pessoal**.

## Cole um token de API

Em **Ou cole um token de API**, pressione **Criar seu token**. O Todoist abre **Configurações**, **Integrações**, **Desenvolvedor**. Copie seu token de API, cole-o e pressione **Conectar**. No seu próprio computador, `assistant connect todoist` também solicita o token.

## Remover

- No painel: **Conexões**, abra o Todoist e selecione **Detalhes** e **Desconectar**. O que já foi importado continua aqui e nada muda no Todoist. Sua Machine esquece a conexão.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado do Todoist na página de configuração.

## Revogar o acesso no Todoist

No Todoist: **Configurações**, **Integrações**, **Conectado** e remova a The Machine. Se você colou um token, redefina-o em **Desenvolvedor**.
