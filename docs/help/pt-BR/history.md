---
title: Histórico
area: connections
summary: Cerca de um ano de e-mails antigos, reuniões e mensagens do WhatsApp, Slack e Teams, para buscar, ler e conhecer as pessoas. Nunca vira tarefa.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails
translated: d3a8872155938421
---
## O que é armazenado

Sua Machine importa cerca de um ano de e-mails antigos, reuniões e mensagens do WhatsApp, Slack e Teams. A busca encontra esse conteúdo, inclusive por significado, as conversas mostram as mensagens e o [Calendário](calendar.md) mostra as reuniões passadas.

Em **Conexões**, cada conexão informa até quando vai o histórico, como **Histórico: desde** novembro de 2025.

## O que isso acrescenta ao seu Graph

Seu [Graph](graph.md) leva esse conteúdo em conta: o quanto você é próximo das pessoas, quando conversou com elas pela última vez, quem conhece quem e as próprias pessoas e organizações. A Linha do tempo de cada pessoa ou organização também mostra esse conteúdo, para que o último contato esteja sempre visível. As respostas do Fleet sobre “quem conhece alguém” usam esse conteúdo das contas de trabalho, seguindo as mesmas [regras de compartilhamento](sharing-rules.md) das mensagens novas.

## O que nunca faz

Nunca cria uma tarefa nem uma promessa, nunca conta como conteúdo novo, nunca inicia uma verificação e nunca é adicionado a um projeto. O histórico pessoal continua pessoal, como os e-mails pessoais.

Além da busca por significado, seu modelo de IA só lê esse conteúdo em quatro situações:

- no que uma busca encontra, por exemplo, para responder a uma pergunta sua ou trabalhar em uma tarefa
- em e-mails com detalhes de reservas, para [viagens e eventos](calendar.md#trips-and-events)
- em um [resumo de reunião](calendar.md#ready-for-your-meetings): notas de reuniões anteriores e algumas mensagens antigas das pessoas com quem você vai se reunir
- uma vez por caixa de entrada, nos e-mails que você mesmo escreveu, para aprender como trabalha (veja Notas dos seus e-mails antigos abaixo)

## Quando acontece

Começa depois da primeira análise das suas mensagens. Para cada conexão, só começa quando a primeira semana de conteúdo é importada, inclusive no caso de uma conexão adicionada depois. O processo é lento, acontece em segundo plano e é pausado enquanto uma verificação ou sincronização está em andamento, quando um serviço pede para reduzir o ritmo ou quando falta espaço na sua Machine. As mensagens novas sempre têm prioridade.

Depois que o histórico de uma caixa de entrada é importado, sua Machine lê mais uma vez os e-mails armazenados para encontrar detalhes de reservas e ingressos. Assim, reservas antigas também aparecem em [viagens e eventos](calendar.md#trips-and-events). O processo é igualmente lento e tem as mesmas pausas.

Usa as permissões que cada conexão já tem. Não é preciso aprovar nada de novo.

## Notas dos seus e-mails antigos

Depois que o histórico e os e-mails novos de uma caixa de entrada são importados, sua Machine lê uma vez os e-mails que você mesmo escreveu e guarda informações sobre como você trabalha: seus valores e condições, como gosta que as coisas sejam feitas e do que cuida. Elas aparecem em **Aprendizado**, em **O que aprendi**, com o dia em que você escreveu cada uma e as suas próprias palavras. Você pode **Editar** ou **Remover** qualquer uma delas. As que forem removidas não voltam.

- Só contam as suas próprias palavras. O que outra pessoa pediu não define como você trabalha.
- Algo que você disse a um cliente fica associado a ele, na página do Graph, a menos que o que você escreveu mostre que é assim que trabalha com todos ou que você tenha dito isso apenas aos seus colegas. Várias pessoas da mesma empresa ainda contam como um único cliente. Um acordo para um cliente continua associado a ele mesmo que você o tenha mencionado a um colega.
- Quando um e-mail seu mais recente muda alguma coisa, vale o mais recente.
- Cada caixa de entrada tem sua própria análise, em qualquer idioma em que você escreva.
- Uma regra escrita duas vezes, com outras palavras ou de dois pontos de vista, ou em partes (um objetivo e sua meta), é guardada uma única vez.
- Uma nota que diria apenas “ele” ou “ela” identifica a pessoa com base na sua mensagem ou é deixada de fora.
- A classificação como Trabalho ou Pessoal depende do motivo. Uma noite reservada para o seu coral é Pessoal, mesmo que você tenha contado isso a um cliente. Uma nota Pessoal não aparece no trabalho.
- Nunca cria uma tarefa, uma promessa ou uma resposta. O que já acabou continua no passado.

A análise acontece em segundo plano depois da primeira análise das mensagens, respeita os limites do seu plano como outros processos em segundo plano e usa no máximo 8 interações curtas por caixa de entrada. `history_notes: false` no arquivo de configurações desativa esse recurso.

## Até quando volta

Cerca de um ano. No seu próprio computador, `history_days` no arquivo de configurações altera esse período (0 desativa o recurso; o máximo é 730). O Telegram e outras fontes não importam o histórico antigo.

As mensagens do LinkedIn e do X abrangem os últimos 90 dias e são lidas bem devagar: algumas leituras curtas por hora, apenas durante o dia, e nenhuma leitura por um dia se o site reagir, para manter sua conta segura (`social_history_days`, 0 desativa esse recurso).
