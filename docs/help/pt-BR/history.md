---
title: Histórico
area: connections
summary: Por padrão, um ano de e-mails, reuniões, chats e páginas do Notion, ou tudo, para pesquisar, ler e conhecer as pessoas. Nunca vira uma tarefa.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 84c4557052fc89d5
---
## O que ela guarda

Sua Machine importa cerca de um ano de e-mails, reuniões, páginas do [Notion](notion.md) e mensagens do WhatsApp, Slack e Teams, ou mais, se você escolher (veja Até quando, abaixo). A pesquisa encontra esse conteúdo, inclusive por significado, as conversas mostram esse conteúdo e o [Calendário](calendar.md) mostra reuniões passadas.

Cada conexão em **Conexões** informa até quando o histórico vai, como **Histórico: até** novembro de 2025.

## O que ela adiciona ao seu Graph

Seu [Graph](graph.md) leva isso em conta: o quanto você é próximo das pessoas, quando conversou com elas pela última vez, quem conhece quem e as próprias pessoas e organizações. A linha do tempo de uma pessoa ou organização também mostra essas informações, para que o último contato esteja sempre lá. As respostas do Fleet sobre "quem conhece alguém" usam essas informações das contas de trabalho, com as mesmas [regras de compartilhamento](sharing-rules.md) que valem para novos e-mails.

Ela leva em conta cerca dos últimos 13 meses. O histórico mais antigo fica disponível para pesquisar e ler.

## O que ela nunca faz

Ela nunca cria uma tarefa nem uma promessa, nunca conta como algo novo, nunca inicia uma verificação e nunca adiciona nada a um projeto. O histórico pessoal continua pessoal, assim como os e-mails pessoais.

Além da pesquisa por significado, seu modelo de IA lê esse conteúdo somente em quatro situações:

- o que aparece nos resultados de uma pesquisa, por exemplo, para responder a uma pergunta sua ou trabalhar em uma tarefa
- e-mails com detalhes de reservas, para [viagens e eventos](calendar.md#trips-and-events)
- um [resumo para a reunião](calendar.md#ready-for-your-meetings): anotações de reuniões anteriores e algumas mensagens antigas com as pessoas que você vai encontrar
- os e-mails que você mesma escreveu, para aprender como você trabalha (veja Anotações das suas próprias mensagens, abaixo)

## Quando ela é executada

A importação começa depois da primeira análise das suas mensagens. Para cada conexão, ela só começa depois que a primeira semana de mensagens é importada, inclusive para conexões adicionadas depois. Ela é executada lentamente em segundo plano e pausa enquanto uma verificação ou sincronização está em andamento, quando um serviço pede para diminuir o ritmo ou quando falta espaço na sua Machine. As mensagens novas sempre vêm primeiro.

Depois que o histórico de uma caixa de e-mail é importado, sua Machine lê novamente os e-mails que mantém para encontrar detalhes de reservas e ingressos. Assim, reservas antigas também aparecem em [viagens e eventos](calendar.md#trips-and-events). Essa leitura acontece no mesmo ritmo lento e pausa pelos mesmos motivos.

Ela usa o acesso que cada conexão já tem. Você não precisa aprovar nada novo.

## Anotações das suas próprias mensagens

Depois que o histórico e as mensagens novas de uma caixa do Gmail são importados, sua Machine lê uma vez os e-mails que você mesma escreveu e guarda informações sobre como você trabalha: seus preços e condições, como prefere que as coisas sejam feitas e do que você cuida.

A leitura também de mensagens do Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X e outros e-mails, além do que você escreve à medida que chega, cerca de uma vez por dia, está em fase de testes: `history_notes_channels` no [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) ativa esse recurso.

As anotações aparecem em **Aprendizado**, em **O que aprendi**, cada uma com o lugar e a data em que você escreveu e as suas próprias palavras. Você pode **Editar** ou **Remover** qualquer uma delas. Uma anotação removida nunca volta, mesmo que você diga a mesma coisa novamente.

- Só contam as suas próprias palavras. O que outra pessoa pediu não mostra como você trabalha, assim como uma reação, uma citação ou um encaminhamento.
- Só o que continua valendo: "Nunca atendo ligações antes das 10" fica salvo, mas "mande amanhã" não.
- O que você disse a um cliente fica associado a esse cliente. Só o que você disse apenas aos seus colegas vale para todo mundo.
- O que você diz sobre si mesma, seu produto ou sua Casa fica salvo como informação sua, em O que aprendi, nunca na página da pessoa com quem você falou. A página dela só mostra informações sobre ela, como o preço ou o pedido dela, mencionados pelo nome.
- Ela lê o que sua Machine já tem. Não pede nada ao Slack, WhatsApp nem a nenhum outro serviço.
- Algo que você disse a um cliente fica na página Graph dele. Só vale para todo mundo quando você contou apenas aos seus colegas: por e-mail ou mensagem direta. Chats em grupo e canais do Slack nunca criam uma regra para todo mundo. Várias pessoas do mesmo cliente continuam sendo um só cliente. Um acordo com um cliente continua associado a ele, mesmo quando você o contou a um colega. Em outros chats em grupo, só fica salvo o que diz respeito a uma pessoa, como quem faz uma tarefa.
- Quando uma mensagem sua mais recente muda alguma informação, a mais recente prevalece, e o que ela substitui sai de O que aprendi, com **Desfazer** em **Alterações**. Uma mensagem mais antiga que chega depois nunca substitui uma informação mais recente.
- Cada conexão é analisada separadamente, em qualquer idioma que você escreva.
- Uma regra que você escreveu duas vezes, com outras palavras ou de dois pontos de vista, ou em partes (um objetivo e sua meta), fica salva uma só vez.
- Se uma anotação disser apenas "ele" ou "ela", ela identifica a pessoa com base na sua mensagem ou não é salva.
- O contexto de Trabalho ou Pessoal depende do motivo: uma noite reservada para o ensaio do seu coral é Pessoal, mesmo que você tenha contado a um cliente. Uma anotação Pessoal não aparece no trabalho.
- Nunca cria uma tarefa, uma promessa ou uma resposta. O que já passou continua no passado.

Ela é executada em segundo plano depois da primeira análise, aguarda enquanto uma verificação ou tarefa está sendo preparada, respeita os limites do seu plano como outros processos em segundo plano e usa no máximo 8 etapas curtas por execução. `history_notes: false` no arquivo de configurações desativa esse recurso.

## Até quando

Cerca de um ano. Para alterar esse período em uma conexão, abra o cartão dela em **Conexões**, depois **Detalhes**, e escolha **Histórico**: **Desativado**, **1 ano**, **2 anos** ou **Todos**. Para importar um período maior, ela continua de onde parou. Para um período menor, mantém o que já foi importado. No seu próprio computador, `history_days` no arquivo de configurações define o período para todas as conexões (0 desativa o recurso, ou `"all"`). O Telegram e outras fontes não importam históricos antigos.

**Todos** importa o máximo que a fonte tiver, no mesmo ritmo lento, depois das mensagens novas e depois do primeiro ou segundo ano de histórico de cada outra conexão. Uma caixa de e-mail com 100,000 e-mails leva cerca de um dia e meio e ocupa de 0.3 a 1.5 GB em disco.

As mensagens do LinkedIn e do X voltam 90 dias e são lidas bem devagar: algumas leituras pequenas por hora, só durante o dia, e nenhuma leitura por um dia se o site limitar o acesso, para manter sua conta segura (`social_history_days`, 0 desativa esse recurso).
