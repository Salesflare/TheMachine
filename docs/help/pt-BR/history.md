---
title: Histórico
area: connections
summary: Por padrão, um ano de e-mails, reuniões, chats e páginas do Notion antigos, ou tudo, para pesquisar, ler e conhecer as pessoas. Nunca vira uma tarefa.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 18f25c02a31809b0
---
## O que ele inclui

Sua Machine importa cerca de um ano de e-mails, reuniões, páginas do [Notion](notion.md) e mensagens do WhatsApp, Slack e Teams, ou mais se você escolher (veja Até quando, abaixo). A Busca encontra esses itens, inclusive por significado, as conversas mostram o contexto, e o [Calendário](calendar.md) mostra reuniões passadas.

Em **Conexões**, cada conexão informa até quando ela volta, por exemplo, **Histórico: até** novembro de 2025.

## O que ele adiciona ao seu Graph

Seu [Graph](graph.md) leva isso em conta: o quanto você é próximo das pessoas, quando conversou com elas pela última vez, quem conhece quem e as próprias pessoas e organizações. A Linha do tempo de cada pessoa ou organização também mostra isso, para que o último contato esteja sempre disponível. As respostas do seu Fleet para "quem conhece alguém" usam esses dados das contas de trabalho, seguindo as mesmas [regras de compartilhamento](sharing-rules.md) que os e-mails novos.

Ele leva em conta cerca dos últimos 13 meses. O histórico mais antigo fica disponível para pesquisar e ler.

## O que ele nunca faz

Ele nunca cria uma tarefa nem uma promessa, nunca considera o histórico como novidade, nunca inicia uma verificação e nunca adiciona nada a um projeto. O histórico pessoal continua pessoal, como os e-mails pessoais.

E-mails com mais de um mês que só aparecem agora também contam como histórico, por exemplo, mensagens antigas que você arquiva ou move para outra pasta.

Além da Busca por significado, seu modelo de IA só lê esse conteúdo em quatro situações:

- o que aparece em uma busca, por exemplo, para responder a uma pergunta sua ou trabalhar em uma tarefa
- e-mails com detalhes de reservas, para [viagens e eventos](calendar.md#trips-and-events)
- um [resumo para a reunião](calendar.md#ready-for-your-meetings): anotações de reuniões anteriores e algumas mensagens antigas com as pessoas que você vai encontrar
- os e-mails que você mesmo escreveu, para aprender como trabalha (veja Anotações das suas próprias mensagens, abaixo)

## Quando ele funciona

Ele começa depois da primeira análise das suas mensagens e, para cada conexão, só depois que a primeira semana de dados for importada. Isso também vale para conexões que você adicionar depois. Ele funciona devagar em segundo plano e pausa enquanto uma verificação ou sincronização está em andamento, quando um serviço pede para reduzir o ritmo ou quando falta espaço na sua Machine. As mensagens novas sempre vêm primeiro.

Depois que o histórico de uma caixa de e-mail é importado, sua Machine lê mais uma vez os e-mails que guarda para encontrar detalhes de reservas e passagens. Assim, reservas antigas também aparecem em [viagens e eventos](calendar.md#trips-and-events). A leitura acontece no mesmo ritmo lento e pausa pelos mesmos motivos.

Ele usa o acesso que cada conexão já tem. Não é preciso aprovar nada.

## Anotações das suas próprias mensagens

Depois que o histórico e as mensagens novas de uma caixa do Gmail são importados, sua Machine lê uma vez os e-mails que você escreveu e guarda informações sobre como você trabalha: seus preços e termos, como prefere que as coisas sejam feitas e do que você cuida.

A leitura de mensagens do Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X e outros serviços, além do que você escreve conforme chega, cerca de uma vez por dia, está em fase de testes: `history_notes_channels` no [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) ativa esse recurso.

Essas informações aparecem em **Aprendizado**, em **O que aprendi**, cada uma com o local e a data em que você escreveu, além das suas próprias palavras. Você pode **Editar** ou **Remover** qualquer uma. O que for removido não volta, mesmo que você diga a mesma coisa novamente.

- Só contam as suas próprias palavras. O que alguém pediu não diz como você trabalha, assim como uma reação, uma citação ou uma mensagem encaminhada.
- Só fica o que continua valendo: "Nunca aceito ligações antes das 10" fica guardado; "envie amanhã" não.
- O que você contou a um cliente fica só com esse cliente. Só o que você contou aos seus próprios colegas, e a mais ninguém, vale para todos.
- O que você diz sobre si, seu produto ou sua Casa fica guardado como informação sua, em O que aprendi, nunca na página da pessoa a quem você contou. A página dessa pessoa só lista o que diz respeito a ela, como o preço ou o pedido dela, mencionado pelo nome.
- A leitura usa o que sua Machine já tem. Nenhuma informação é solicitada ao Slack, WhatsApp ou a qualquer outro serviço.
- O que você contou a um cliente fica na página dele no Graph. Só vale para todos quando você contou apenas aos seus próprios colegas, por e-mail ou mensagem direta. Chats em grupo e canais do Slack nunca criam uma regra para todos. Várias pessoas do mesmo cliente ainda contam como um só cliente. Um negócio de um cliente continua sendo dele mesmo quando você conta a um colega. Em outros chats em grupo, só fica guardado o que diz respeito a uma pessoa, como quem cuida de uma tarefa.
- Quando uma mensagem sua mais recente muda alguma coisa, ela prevalece, e o que substitui sai de O que aprendi, com **Desfazer** em **Alterações**. Uma mensagem antiga que chega depois nunca substitui algo mais recente.
- Cada conexão é analisada separadamente, em qualquer idioma que você escrever.
- Uma regra que você escreveu duas vezes, com outras palavras ou de dois pontos de vista, ou em partes (um objetivo e sua meta), é guardada uma só vez.
- Se uma anotação só disser "ele" ou "ela", o sistema identifica de quem se trata pela sua mensagem ou deixa a anotação de fora.
- O contexto, de trabalho ou pessoal, depende do motivo: reservar uma noite para o seu coral é algo pessoal, mesmo que você tenha contado a um cliente. Uma anotação pessoal não aparece no trabalho.
- Nunca vira uma tarefa, uma promessa ou uma resposta. O que já passou fica no passado.

O recurso funciona em segundo plano depois da primeira análise, espera enquanto uma verificação ou tarefa está sendo preparada, respeita os limites do seu plano como os outros processos em segundo plano e usa no máximo 8 interações pequenas por análise. `history_notes: false` no arquivo de configurações desativa o recurso.

## Até quando

Cerca de um ano. Para mudar o período de uma conexão, abra o cartão dela em **Conexões**, depois **Detalhes**, e escolha **Histórico**: **Desativado**, **1 ano**, **2 anos** ou **Todos**. Para períodos mais longos, a importação continua de onde parou; para períodos mais curtos, o que já foi importado é mantido. No seu próprio computador, `history_days` no arquivo de configurações define o período para todas as conexões (0 desativa o recurso, ou `"all"`). Telegram e outras fontes não importam histórico antigo.

**Todos** importa tudo o que a fonte tiver, no mesmo ritmo lento, depois das mensagens novas e do primeiro ano ou dos dois primeiros anos de todas as outras conexões. Uma caixa com 100,000 e-mails leva cerca de um dia e meio e ocupa de 0.3 a 1.5 GB em disco.

As mensagens do LinkedIn e do X voltam 90 dias e são lidas muito devagar: algumas leituras pequenas por hora, só durante o dia, e nenhuma por um dia se o site bloquear o acesso, para manter sua conta segura (`social_history_days`, 0 desativa o recurso).
