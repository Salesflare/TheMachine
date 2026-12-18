---
title: Histórico
area: connections
summary: Por padrão, um ano de e-mails, reuniões, chats e páginas do Notion mais antigos, ou tudo, para pesquisar, ler e conhecer as pessoas da sua rede. Nunca vira uma tarefa.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 3bf6c3e240485640
---
## O que é incluído

Sua Machine importa cerca de um ano de e-mails, reuniões, páginas do [Notion](notion.md) e mensagens do WhatsApp, Slack e Teams, ou mais, se você escolher essa opção (veja Até quando, abaixo). A busca encontra esse conteúdo, inclusive por significado, as conversas mostram as mensagens e o [Calendário](calendar.md) mostra reuniões passadas.

Cada conexão em **Conexões** informa até quando ela volta, por exemplo, **Histórico: até** novembro de 2025.

## O que isso acrescenta ao seu Graph

Seu [Graph](graph.md) leva esse conteúdo em conta: o grau de proximidade com as pessoas, quando você falou com elas pela última vez, quem conhece quem e as próprias pessoas e organizações. A Linha do tempo de uma pessoa ou organização também mostra esse conteúdo, para que o último contato esteja sempre lá. As respostas do seu Fleet para “quem conhece alguém” usam esse conteúdo das contas de trabalho, seguindo as mesmas [regras de compartilhamento](sharing-rules.md) das mensagens novas.

Isso vale para cerca dos últimos 13 meses. O histórico mais antigo fica disponível para pesquisar e ler.

## O que isso nunca faz

Nunca cria uma tarefa ou uma promessa, nunca conta como algo novo, nunca inicia uma verificação e nunca é adicionado a um projeto. O histórico pessoal continua pessoal, assim como os e-mails pessoais.

E-mails com mais de um mês que só aparecem agora também contam como histórico, por exemplo, mensagens antigas que você arquiva ou move para outra pasta. Tarefas criadas anteriormente com base nesses e-mails e que você não alterou são encerradas uma vez como Não precisa, com a opção de **Desfazer** por um dia.

Além da busca por significado, seu modelo de IA só lê esse conteúdo em quatro situações:

- o que aparece nos resultados de uma busca, por exemplo, para responder a uma pergunta sua ou para trabalhar em uma tarefa
- e-mails com detalhes de reservas, para [viagens e eventos](calendar.md#trips-and-events)
- um [resumo para a reunião](calendar.md#ready-for-your-meetings): notas de reuniões anteriores e algumas mensagens antigas com as pessoas que você vai encontrar
- os e-mails que você mesmo escreveu, para aprender como trabalha (veja Notas das suas próprias mensagens, abaixo)

## Quando isso acontece

O processo começa depois da primeira análise das suas mensagens. Para cada conexão, só começa depois que a primeira semana de mensagens é importada, inclusive no caso de uma conexão adicionada depois. Ele é executado lentamente em segundo plano e pausa enquanto uma verificação ou sincronização está em andamento, quando um serviço pede para reduzir a velocidade ou quando falta espaço na sua Machine. As mensagens novas sempre têm prioridade.

Depois que o histórico de uma caixa de e-mail é importado, sua Machine lê mais uma vez os e-mails para encontrar detalhes de reservas e ingressos. Assim, reservas antigas também aparecem em [viagens e eventos](calendar.md#trips-and-events). Essa leitura acontece na mesma velocidade lenta e pausa pelos mesmos motivos.

O processo usa o acesso que cada conexão já tem. Você não precisa aprovar nada.

## Notas das suas próprias mensagens

Depois que o histórico e as mensagens novas de uma caixa do Gmail são importados, sua Machine lê uma vez os e-mails que você mesmo escreveu e registra como você trabalha: seus preços e condições, como prefere que as coisas sejam feitas e do que cuida.

A leitura de mensagens do Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X e outros e-mails, além do que você escreve conforme chega, cerca de uma vez por dia, está em fase de testes: `history_notes_channels` no [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) ativa esse recurso.

As notas aparecem em **Aprendizado**, em **O que aprendi**, cada uma com o local e a data em que você escreveu e suas próprias palavras. Você pode **Editar** ou **Remover** qualquer uma delas. Uma nota removida não volta, mesmo que você diga a mesma coisa de novo.

- Só contam as suas próprias palavras. O que outra pessoa pediu não mostra como você trabalha, assim como uma reação, uma citação ou uma mensagem encaminhada.
- Só fica o que continua valendo: “Nunca atendo ligações antes das 10h” é mantido; “mande amanhã” não.
- O que você disse a um cliente fica com esse cliente. Só o que você disse apenas aos seus colegas vale para todo mundo.
- O que você diz sobre si mesmo, seu produto ou sua casa é mantido como algo seu, em O que aprendi, nunca no perfil da pessoa com quem você falou. O perfil dela lista apenas o que diz respeito a ela, como o preço ou o pedido dela, mencionado pelo nome.
- A leitura usa o que sua Machine já tem. Nenhuma informação é solicitada ao Slack, WhatsApp ou qualquer outro serviço.
- Algo que você contou a um cliente fica no Graph dele. Só vale para todo mundo quando você contou apenas aos seus colegas, por e-mail ou mensagem direta. Chats em grupo e canais do Slack nunca criam uma regra para todo mundo. Várias pessoas do mesmo cliente continuam sendo um único cliente. Um acordo com um cliente continua sendo dele, mesmo que você tenha contado a um colega. Em outros chats em grupo, só é mantido o que diz respeito a uma pessoa, como quem realiza uma tarefa.
- Quando uma mensagem sua mais recente muda alguma coisa, a mais nova prevalece, e o que ela substitui sai de O que aprendi, com a opção **Desfazer** em **Alterações**. Uma mensagem mais antiga que chega depois nunca substitui uma mais nova.
- Cada conexão é analisada separadamente, em qualquer idioma em que você escreva.
- Uma regra escrita duas vezes, com outras palavras ou de dois pontos de vista, ou em partes (um objetivo e seu alvo), é mantida uma única vez.
- Se uma nota só disser “ele” ou “ela”, o sistema identifica de quem se trata pela sua mensagem ou deixa a nota de fora.
- O contexto é definido pelo motivo: reservar uma noite para o ensaio do seu coral é algo pessoal, mesmo que você tenha contado a um cliente. Uma nota pessoal não aparece no trabalho.
- Nunca cria uma tarefa, uma promessa ou uma resposta. O que já passou continua no passado.

O processo é executado em segundo plano depois da primeira análise e aguarda enquanto uma verificação ou tarefa está sendo preparada. Também respeita os limites do seu plano, como outros processos em segundo plano, e usa no máximo 8 pequenas etapas por execução. `history_notes: false` no arquivo de configurações desativa esse recurso.

## Até quando

Cerca de um ano. Para alterar o período de uma conexão, abra o cartão dela em **Conexões**, depois **Detalhes**, e escolha **Histórico**: **Desativado**, **1 ano**, **2 anos** ou **Todos**. Se escolher um período maior, a importação continua de onde parou; se escolher um período menor, o que já foi importado é mantido. No seu próprio computador, `history_days` no arquivo de configurações define o período para todas as conexões (0 desativa o recurso; também é possível usar `"all"`). Telegram e outras fontes não importam histórico antigo.

**Todos** importa tudo o que a fonte tiver, no mesmo ritmo lento, depois das mensagens novas e do primeiro ano ou dos primeiros dois anos de todas as outras conexões. Uma caixa de e-mail com 100,000 e-mails leva cerca de um dia e meio e ocupa de 0.3 a 1.5 GB em disco.

As mensagens do LinkedIn e do X voltam 90 dias e são lidas bem lentamente: algumas leituras pequenas por hora, somente durante o dia, e nenhuma leitura por um dia se o site limitar o acesso, para manter sua conta segura (`social_history_days`; 0 desativa esse recurso).
