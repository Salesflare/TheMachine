---
title: Histórico
area: connections
summary: Um ano de e-mails, reuniões, chats e páginas do Notion antigas por padrão, ou tudo, para pesquisar, ler e conhecer as pessoas. Nunca uma tarefa.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: feadb24218b6c38a
---
## O que ele mantém

Sua Machine importa cerca de um ano de e-mails, reuniões, páginas do [Notion](notion.md) e mensagens do WhatsApp, Slack e Teams, ou mais, se você escolher (veja Até quando, abaixo). A Busca encontra esse conteúdo, inclusive por significado, as conversas mostram as mensagens e o [Calendário](calendar.md) mostra reuniões passadas.

Em **Conexões**, cada conexão informa até quando vai, por exemplo, **Histórico: desde** novembro de 2025.

## O que isso acrescenta ao seu Graph

Seu [Graph](graph.md) leva isso em conta: o quanto você é próximo das pessoas, quando conversou com elas pela última vez, quem conhece quem e as próprias pessoas e organizações. A Linha do tempo de uma pessoa ou organização também mostra esse histórico, para que o último contato esteja sempre disponível. As respostas do Fleet para "quem conhece alguém" usam esse histórico de contas de trabalho, seguindo as mesmas [regras de compartilhamento](sharing-rules.md) dos novos e-mails.

Ele considera cerca dos últimos 13 meses. O histórico mais antigo continua disponível para pesquisar e ler.

## O que ele nunca faz

Ele nunca cria uma tarefa ou uma promessa, nunca considera o histórico como novo, nunca inicia uma verificação e nunca o adiciona a um projeto. O histórico pessoal continua pessoal, como os e-mails pessoais.

Além da Busca por significado, seu modelo de IA só lê esse conteúdo em quatro situações:

- o que uma busca encontra, por exemplo, para responder a uma pergunta sua ou durante a execução de uma tarefa
- e-mails com detalhes de reservas, para [viagens e eventos](calendar.md#trips-and-events)
- um [resumo para suas reuniões](calendar.md#ready-for-your-meetings): notas de reuniões anteriores e algumas mensagens antigas das pessoas com quem você vai se reunir
- os e-mails que você mesmo escreveu, para aprender como trabalha (veja Notas das suas próprias mensagens, abaixo)

## Quando ele funciona

Ele começa depois da primeira análise das suas mensagens. Para cada conexão, só começa quando a primeira semana de mensagens tiver sido carregada, inclusive nas conexões que você adicionar mais tarde. Ele funciona devagar em segundo plano e faz uma pausa enquanto uma verificação ou sincronização está em andamento, quando um serviço pede para reduzir a velocidade ou quando falta espaço na sua Machine. As mensagens novas sempre têm prioridade.

Depois que o histórico de uma caixa de e-mail é carregado, sua Machine lê mais uma vez os e-mails que mantém para encontrar detalhes de reservas e ingressos. Assim, reservas antigas também aparecem em [viagens e eventos](calendar.md#trips-and-events). A leitura é igualmente lenta e faz pausas pelos mesmos motivos.

Ele usa o acesso que cada conexão já tem. Não é preciso aprovar nada novo.

## Notas das suas próprias mensagens

Depois que o histórico e as mensagens novas de uma caixa do Gmail forem carregados, sua Machine lê uma vez os e-mails que você mesmo escreveu e guarda informações sobre como você trabalha: seus preços e termos, como prefere que as coisas sejam feitas e do que você cuida.

A leitura de mensagens do Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X e outros e-mails, além do que você escreve conforme as mensagens chegam, cerca de uma vez por dia, está em fase de testes: `history_notes_channels` no [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) ativa esse recurso.

As informações aparecem em **Aprendizado**, **O que aprendi**, com o local e a data em que você escreveu cada uma, além das suas próprias palavras. Use **Editar** ou **Remover** em qualquer uma delas. Uma informação removida nunca volta, mesmo que você diga a mesma coisa novamente.

- Só contam as suas próprias palavras. O que outra pessoa pediu não mostra como você trabalha, assim como uma reação, uma citação ou uma mensagem encaminhada.
- Só o que continua valendo: "Nunca atendo ligações antes das 10" é guardado, mas "envie amanhã" não.
- O que você contou a um cliente fica com esse cliente. Só o que contou apenas aos seus próprios colegas vale para todos.
- Ele lê o que sua Machine já tem. Não pede nada ao Slack, WhatsApp ou a qualquer outro serviço para isso.
- Algo que você contou a um cliente fica na página do Graph desse cliente. Só vale para todos quando você contou apenas aos seus próprios colegas, por e-mail ou mensagem direta. Conversas em grupo e canais do Slack nunca criam uma regra para todos. Várias pessoas de um cliente ainda são um só cliente. Um negócio de um cliente continua sendo desse cliente, mesmo quando você conta a um colega. De outras conversas em grupo, só é guardado o que diz respeito a uma pessoa, como quem realiza uma tarefa.
- Quando uma mensagem sua mais recente muda algo, a mais recente prevalece e o que ela substitui sai de O que aprendi. Você pode usar **Desfazer** em **Alterações**. Uma mensagem antiga que chega depois nunca substitui algo mais recente.
- Cada conexão é analisada separadamente, em qualquer idioma em que você escreva.
- Uma regra que você escreveu duas vezes, com outras palavras ou de dois pontos de vista, ou em partes (um objetivo e sua meta), é guardada uma só vez.
- Uma nota que só dissesse "ele" ou "ela" identifica a pessoa com base na sua mensagem ou é descartada.
- Trabalho ou Pessoal depende do motivo: uma noite reservada para o ensaio do seu coral é Pessoal, mesmo quando você contou isso a um cliente. Uma nota Pessoal não aparece no trabalho.
- Nunca é uma tarefa, uma promessa ou uma resposta. O que já passou fica no passado.

Ele funciona em segundo plano depois da primeira análise, espera enquanto uma verificação ou tarefa está sendo preparada, respeita os limites do seu plano como outros processos em segundo plano e usa no máximo 8 interações curtas por rodada. `history_notes: false` no arquivo de configurações desativa esse recurso.

## Até quando

Cerca de um ano. Para mudar isso em uma conexão, abra o cartão dela em **Conexões**, toque em **Detalhes** e escolha **Histórico**: **Desativado**, **1 ano**, **2 anos** ou **Todos**. Se você escolher um período maior, a leitura continua de onde parou. Se escolher um período menor, o que já foi carregado é mantido. No seu próprio computador, `history_days` no arquivo de configurações define o período para todas as conexões (0 desativa o recurso, ou `"all"`). O Telegram e outras fontes não importam o histórico antigo.

**Todos** vai até onde a fonte permitir, no mesmo ritmo lento, depois das mensagens novas e depois do primeiro ou segundo ano de histórico de todas as outras conexões. Uma caixa com 100,000 e-mails leva cerca de um dia e meio e ocupa de 0.3 a 1.5 GB no disco.

As mensagens do LinkedIn e do X voltam 90 dias e são lidas muito devagar: algumas leituras pequenas por hora, só durante o dia, e nenhuma por um dia se o site impedir o acesso, para manter sua conta segura (`social_history_days`, 0 desativa esse recurso).
