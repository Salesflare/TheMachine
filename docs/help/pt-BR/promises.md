---
title: Promessas
area: cards
summary: O que você disse que faria e o que prometeram a você. Acompanhamento automático.
covers: promises
code: dashboard.html, assistant.py, refunds.py
order: 6
translated: 71fbee94b04d6244
---
Acompanhe o que você prometeu e o que prometeram a você. Sua Machine identifica promessas nas suas mensagens automaticamente.

## Onde encontrar

Na seção **Promessas**, na página de Tarefas:

- O que você disse que faria e para quem: **Você prometeu**.
- O que outras pessoas disseram que fariam: **Prometido a você**.

Cada promessa tem um menu **⋯**:

- **Fazer**, nas suas promessas: ela vira uma tarefa na hora, e sua Machine a prepara. **Lembrar**, nas promessas de outras pessoas: sua Machine prepara um follow-up curto no mesmo lugar onde a pessoa prometeu, enquanto você continua na lista. Uma nota curta avisa que ele está a caminho, com a opção **Abrir tarefa**, e a promessa passa a mostrar "uma tarefa agora". Nada é enviado até você enviar. Se ela já for uma tarefa, abre essa tarefa.
- **Marcar como feito**: a promessa foi cumprida.
- **Não vai acontecer**: a promessa não será cumprida, então sua Machine para de acompanhá-la, sem criar uma tarefa.

Uma promessa em aberto também vira uma tarefa automaticamente perto da data: as suas na manhã anterior, para você ter um dia para fazer; as de outras pessoas na manhã seguinte, se ainda estiverem em aberto. Ela também aparece no dia correspondente no [Calendário](calendar.md). Se já for uma tarefa, ela tem um link para essa tarefa, e **Marcar como feito** ou **Não vai acontecer** também encerra a tarefa. Quando sua Machine percebe que ela foi cumprida, encerra as duas e informa isso.

Uma resposta que só promete fazer o trabalho, como "Vou enviar os arquivos até terça-feira", não conclui a tarefa. Ela continua em aberto com essa data, e a promessa tem um link para ela. A revisão antes do envio avisa isso. Se você mudar o texto antes, a promessa antiga e a data desaparecem: a tarefa continua em aberto até sua Machine perceber que o trabalho foi feito, e uma promessa no que você enviou se vincula a ela.

Prometeu algo em troca, como um mês grátis quando enviarem os comentários? Isso vira uma única tarefa: ela fica aguardando a parte da outra pessoa e informa que a sua vem depois. Quando a parte dela chegar, a sua será a próxima.

Se a promessa já tiver sido cumprida, como uma resposta que você enviou ou uma reunião que resolveu a questão, ela é encerrada automaticamente, sem criar uma tarefa.

Quando alguém responde a uma promessa que fez, ela continua em aberto até a resposta mostrar que foi cumprida. Um "Claro" ou o cumprimento de apenas parte dela não conta como cumprimento. Se um lembrete estava prestes a ser enviado, ele é cancelado e a tarefa continua em aberto com a indicação "A pessoa respondeu". Uma resposta automática de ausência não muda nada.

Se a pessoa der uma nova data mais adiante, como "melhor na semana que vem", a mesma promessa e a tarefa vinculada são adiadas, sem criar outra tarefa. A página mostra a nova data e a mensagem mais recente.

Uma promessa sem data recebe um dia de follow-up: três dias depois de você fazê-la ou uma semana depois de outra pessoa fazê-la. Se ainda estiver em aberto nessa data, vira uma tarefa.

As promessas do Slack mostram o nome da pessoa.

Uma promessa por e-mail de alguém com quem você nunca escreveu também é acompanhada, com a indicação **remetente não verificado**: é só o que essa pessoa diz. A tarefa começa com "Não verificado: você nunca escreveu para essa pessoa antes."

## Reembolsos

Quando uma loja, companhia aérea, locador ou seguradora promete devolver seu dinheiro, como um reembolso por um pedido cancelado ou uma solicitação aprovada, sua Machine registra o valor, quem vai pagar e a data prevista para o pagamento. A promessa aparece em **Prometido a você**. Isso só acontece quando a mensagem deixa claros os três dados.

Se o dinheiro chegar primeiro, como em um e-mail dizendo "reembolso processado", uma notificação do serviço de pagamento ou uma notificação do app do seu banco no celular, a promessa é encerrada automaticamente, sem criar uma tarefa.

Se o dinheiro não chegar até essa data, você recebe uma tarefa discreta: "Cobrar o reembolso de €42 de …", com um e-mail curto para a pessoa que menciona o número do pedido ou do caso. Nada é enviado até você enviar. Se o dinheiro chegar depois, a tarefa é encerrada automaticamente. **Desfazer** restaura a tarefa por um dia.

O [resumo semanal](weekly-recap.md) contabiliza as promessas cumpridas e em aberto. No seu próprio computador, `assistant promises` as lista em um terminal.
