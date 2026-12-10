---
title: Todoist
area: connections
summary: As tarefas do Todoist que importam agora viram tarefas na sua Machine, e as tarefas da sua Machine também aparecem no Todoist. Se você concluir uma em um dos dois, ela fica concluída nos dois.
covers: connector:todoist
code: connectors/todoist.py, task_sync.py, machine/app/task_sync.py
site: Sign in with Todoist, Connect, More sources, Remove
translated: c76253a3d285f53b
---
## O que ela lê

Suas próprias tarefas no Todoist. Uma tarefa vira uma tarefa na sua Machine quando importa agora:

- Vence hoje ou venceu nas últimas duas semanas.
- Foi adicionada na última semana.

O restante da sua lista fica em segundo plano: ajuda a responder perguntas e preencher seu [Graph](graph.md), sem virar uma tarefa na sua Machine. Uma tarefa vira uma tarefa na sua Machine quando chega a data de vencimento.

O título continua sendo seu, assim como a data de vencimento. A Machine preenche o restante, como faz com qualquer tarefa que você adiciona.

Projetos compartilhados ficam de fora, assim como tarefas adicionadas por outra pessoa ou atribuídas a você.

O Todoist reúne trabalho e vida pessoal, então cada tarefa vai para Trabalho ou Pessoal, de acordo com o assunto, como acontece com uma tarefa que você adiciona. Uma tarefa colocada em **Trabalho - The Machine** ou **Pessoal - The Machine** vai para esse lado. Mova-a para o outro projeto e a tarefa correspondente também muda. O Todoist nunca é compartilhado com um Fleet de Trabalho.

## Conclua em qualquer um dos dois

- Concluída no Todoist: a tarefa correspondente é fechada automaticamente. **Desfazer** abre a tarefa novamente. Se você concluir uma tarefa recorrente no Todoist, a tarefa correspondente é fechada só daquela vez. Se a tarefa for movida para outro dia, a tarefa correspondente também muda de dia.
- Reaberta no Todoist: a tarefa correspondente é aberta novamente.
- Novo título ou data de vencimento no Todoist: a tarefa correspondente recebe a alteração.
- Movida para um dia posterior no Todoist: a tarefa correspondente é adiada até esse dia. Se for movida para hoje ou para uma data anterior, a tarefa adiada volta. Uma tarefa com **Enviar mais tarde** mantém o horário.
- Excluída no Todoist: a tarefa correspondente continua aqui, mas deixa de estar vinculada à tarefa do Todoist.

## Suas tarefas no Todoist

Suas tarefas abertas também aparecem no Todoist, inclusive as adiadas e as que estão aguardando, com o título e a data de vencimento: as pessoais em um projeto chamado **Pessoal - The Machine**, e as de trabalho em **Trabalho - The Machine**. Você pode renomear esses projetos. Uma tarefa cuja área ainda não está definida vai para Trabalho e muda de projeto quando a área é conhecida.

No plano gratuito do Todoist, se não houver espaço para outro projeto, as tarefas vão para a Caixa de entrada. O mesmo acontece quando você compartilha esse projeto. Cada tarefa tem um link **Abrir na The Machine** na descrição. Uma cópia feita sem esse link recebe o rótulo **machine**.

Quando você adia uma tarefa, a cópia continua aberta e muda para o dia em que ela volta. Quando ela está aguardando outras pessoas, a cópia muda para o dia de fazer o acompanhamento. O prazo original continua na The Machine e no campo de prazo do Todoist nos planos Pro e Business, a menos que você já tenha definido um prazo lá.

Em cada projeto, sua Machine adiciona três seções, na mesma ordem das tarefas na sua Machine: **Precisa de você** no início, depois **Aguardando** e, por fim, **Depois** (adiadas), cada uma com a data em que as tarefas voltam. Elas são criadas uma vez e nunca são excluídas, e suas próprias seções continuam como estão. Se você arrastar uma cópia para outro lugar, ela fica lá até a tarefa correspondente mudar para outra seção.

Uma tarefa que parece concluída é marcada como concluída no Todoist e é aberta novamente se voltar. Um novo título definido aqui também é aplicado à cópia, a menos que você tenha alterado o título no Todoist desde então. Nesse caso, o título do Todoist prevalece.

As mensagens da tarefa continuam aqui. Um projeto chamado **The Machine** criado antes vira **Trabalho - The Machine**, com suas tarefas.

- Cópia movida para um dia posterior no Todoist: a tarefa correspondente é adiada até esse dia, e a data de vencimento não muda.
- Concluída ou marcada como **Não precisa** aqui: a tarefa também é concluída no Todoist, inclusive se for uma das suas próprias tarefas. **Desfazer** abre a tarefa novamente no Todoist. Nada é excluído no Todoist.
- Cópia excluída no Todoist: a tarefa correspondente é fechada como **Não precisa**, com a opção **Desfazer**.
- Tarefa movida para um projeto compartilhado ou atribuída a outra pessoa: sua Machine para de alterá-la.
- Concluída no Todoist: a tarefa correspondente é fechada aqui, assim como acontece com suas próprias tarefas.

Quando vários apps de tarefas estão conectados (Todoist e Microsoft To Do, ou duas contas do Todoist), cada um recebe todas as tarefas. Se você concluir uma em um app, a tarefa correspondente é fechada aqui e também nas cópias dos outros apps.

Para parar isso, desative **Adicionar e concluir tarefas** em **Detalhes**. Suas tarefas continuarão chegando. Quando você ativar a opção novamente, só o que decidir a partir daí será enviado ao Todoist.

## Conectar

1. No painel: **Conexões**, **+ Adicionar**, Todoist. Ou, na página de configuração de uma Machine hospedada, em app.themachine.computer/setup: **Mais fontes**, Todoist. No seu próprio computador, primeiro conecte a Machine à sua conta.
2. Pressione **Entrar com o Todoist** e permita o acesso.
3. Ao voltar para a The Machine, ela verifica o acesso imediatamente e mostra sua conta do Todoist.

Ela não pergunta se é Trabalho ou Pessoal: o cartão mostra **Trabalho e pessoal**.

## Colar um token de API

Em **Ou cole um token de API**, pressione **Criar seu token**. O Todoist abre **Configurações**, **Integrações**, **Desenvolvedor**. Copie seu token de API, cole-o e pressione **Conectar**. No seu próprio computador, `assistant connect todoist` também solicita o token.

## Remover

- No painel: **Conexões**, abra o Todoist, escolha **Detalhes** e depois **Desconectar**. O que já foi importado continua aqui, e nada muda no Todoist. Sua Machine esquece o acesso.
- Em uma Machine hospedada, você também pode pressionar **Remover** ao lado do Todoist na página de configuração.

## Revogar o acesso no Todoist

No Todoist: **Configurações**, **Integrações**, **Conectado** e depois remova The Machine. Se você colou um token, redefina-o em **Desenvolvedor**.
