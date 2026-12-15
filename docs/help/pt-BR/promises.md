---
title: Promessas
area: cards
summary: O que você prometeu fazer e o que outras pessoas prometeram a você. O acompanhamento é automático.
covers: promises
code: dashboard.html, assistant.py, refunds.py
order: 6
translated: 48a2a0715e5edde3
---
Acompanhe o que você prometeu e o que outras pessoas prometeram a você. Sua Machine identifica automaticamente promessas nas suas mensagens.

## Onde encontrar

Na seção **Promessas**, na página de tarefas:

- O que você disse que faria e para quem: **Você prometeu**.
- O que outras pessoas disseram que fariam: **Prometido a você**.

Cada promessa tem um menu **⋯**:

- **Fazer** nas suas promessas: ela vira uma tarefa na hora, e sua Machine já a prepara. **Lembrar** nas promessas de outras pessoas: sua Machine cria um rascunho de follow-up para enviar no mesmo lugar onde a promessa foi feita, enquanto você continua na lista. Uma nota curta informa que o rascunho está pronto, com a opção **Abrir tarefa**, e a promessa passa a mostrar "uma tarefa agora". Nada é enviado até você enviar. Se ela já for uma tarefa, essa tarefa será aberta.
- **Marcar como feito**: a promessa foi cumprida.
- **Não vai acontecer**: ela não será cumprida, então sua Machine para de acompanhá-la, sem criar uma tarefa.

Uma promessa em aberto também vira uma tarefa automaticamente perto da data dela: as suas, na manhã anterior, para você ter um dia para fazer; as de outras pessoas, na manhã seguinte, se ainda estiverem em aberto. Ela também aparece no dia correspondente no [Calendário](calendar.md). Se já for uma tarefa, a promessa terá um link para ela. **Marcar como feito** ou **Não vai acontecer** também encerra essa tarefa. Quando sua Machine percebe que ela foi concluída, a promessa e a tarefa são encerradas, com uma nota informando isso.

Uma resposta que apenas promete fazer o trabalho, como "Vou enviar os arquivos até terça-feira", não conclui a tarefa. Ela continua em aberto com essa data, e a promessa tem um link para ela. A revisão do envio informa isso antes de você enviar. Se você editar a resposta antes, a promessa e a data anteriores serão removidas no envio. Depois, sua Machine verifica o que você enviou e restaura qualquer promessa e data que ainda constem na mensagem.

Prometeu algo em troca, como um mês grátis depois que a outra pessoa enviar os comentários? Isso vira uma tarefa só: ela fica aguardando a parte da outra pessoa e informa que a sua vem depois. Quando a parte dela chega, a sua é a próxima.

Se a promessa já tiver sido cumprida, como uma resposta que você enviou ou uma reunião que resolveu a questão, ela é encerrada automaticamente, sem criar uma tarefa.

Quando alguém responde a uma promessa que fez, ela continua em aberto até a resposta mostrar que foi cumprida. Um "Claro" ou o cumprimento de apenas parte da promessa não conta como cumprimento. Se havia um lembrete prestes a ser enviado, ele é cancelado, e a tarefa continua em aberto com a indicação "A pessoa escreveu novamente". Uma resposta automática de ausência não muda nada.

Se a pessoa der uma nova data, como "melhor deixar para a semana que vem", a mesma promessa é atualizada, junto com a tarefa, sem criar outra. A página da promessa mostra a nova data e a mensagem mais recente.

Uma promessa sem data recebe um dia de **follow-up**: três dias depois de você fazê-la ou uma semana depois de outra pessoa fazê-la. Se ainda estiver em aberto nessa data, vira uma tarefa.

As promessas do Slack mostram o nome da pessoa.

Uma promessa por e-mail de alguém para quem você nunca escreveu também é registrada, marcada como **remetente não verificado**: vale apenas a palavra dessa pessoa. A tarefa começa com "Não verificado: você nunca escreveu para essa pessoa antes."

## Reembolsos

Quando uma loja, companhia aérea, proprietário ou seguradora promete devolver seu dinheiro, como um reembolso por um pedido cancelado ou uma solicitação aprovada, sua Machine registra o valor, quem vai pagar e a data prevista. A promessa aparece em **Prometido a você**. Isso só acontece quando a mensagem deixa os três pontos claros.

Se o dinheiro chegar primeiro, como em um e-mail dizendo que o "reembolso foi processado", uma notificação de um serviço de pagamentos ou uma notificação do app do banco no seu celular, a promessa é encerrada automaticamente, sem criar uma tarefa.

O dinheiro não chegou até essa data? Uma tarefa discreta é criada: "Cobrar o reembolso de €42 de …", com um e-mail curto para a pessoa que menciona o número do pedido ou do caso. Nada é enviado até você enviar. Se o dinheiro chegar depois, a tarefa é encerrada automaticamente. **Desfazer** restaura a tarefa por um dia.

O [resumo semanal](weekly-recap.md) contabiliza as promessas cumpridas e em aberto. No seu computador, `assistant promises` lista as promessas em um terminal.
