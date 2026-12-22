---
title: Histórico
area: connections
summary: Por padrão, um ano de e-mails, reuniões, chats e páginas antigas do Notion, ou todo o histórico, para pesquisar, ler e conhecer as pessoas. Nunca vira uma tarefa.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 0c5e663896b16554
---
## O que ele guarda

Sua Machine importa cerca de um ano de e-mails, reuniões, páginas do [Notion](notion.md) e mensagens do WhatsApp, Slack e Teams, ou mais se você escolher essa opção (veja Até onde voltar, abaixo). A Busca encontra esse conteúdo, inclusive por significado, as conversas mostram as mensagens, e o [Calendário](calendar.md) mostra reuniões passadas.

Cada conexão em **Conexões** informa até onde vai, como em **Histórico: desde** novembro de 2025.

## O que isso acrescenta ao seu Graph

Seu [Graph](graph.md) usa esse histórico para mostrar a proximidade entre você e as pessoas, quando vocês conversaram pela última vez, quem conhece quem e as próprias pessoas e organizações. A Linha do tempo de uma pessoa ou organização também mostra esse histórico, para que o último contato esteja sempre visível. As respostas do seu Fleet para "quem conhece quem" usam esse histórico das contas de trabalho, seguindo as mesmas [regras de compartilhamento](sharing-rules.md) das mensagens novas.

O sistema considera cerca dos últimos 13 meses. O histórico mais antigo fica disponível para pesquisar e ler.

## O que ele nunca faz

O histórico, por si só, nunca cria uma tarefa ou uma promessa, nunca conta como novidade, nunca inicia uma verificação e nunca é adicionado a um projeto. O histórico pessoal continua pessoal, como os e-mails pessoais.

Uma mensagem com mais de um mês que só aparece agora também conta como histórico, por exemplo, um e-mail antigo que você arquiva ou move para outra pasta. Tarefas criadas antes a partir desses e-mails e que você não atualizou são encerradas uma vez como Não precisa, com a opção **Desfazer** disponível por um dia.

Além da Busca por significado, seu modelo de IA lê esse conteúdo nestas situações:

- quando uma busca encontra algo, por exemplo, ao responder a uma pergunta sua ou ao trabalhar em uma tarefa
- e-mails com detalhes de reservas, para [viagens e eventos](calendar.md#trips-and-events)
- uma [preparação para reunião](calendar.md#ready-for-your-meetings): notas de reuniões anteriores e algumas mensagens antigas com as pessoas que você vai encontrar
- as mensagens que você mesmo escreveu, para aprender como você trabalha, incluindo decisões duradouras, motivos, alternativas e suposições que você apresentou
- quando você adiciona **O que mudou?** em [Rotinas](routines.md), e-mails e mensagens de chat antigos que correspondem aos novos do mesmo lado, Trabalho ou Pessoal

## Quando isso acontece

O processo começa depois da primeira análise das suas mensagens. Para cada conexão, começa somente depois que ela completar a primeira semana, inclusive se você adicioná-la mais tarde. Ele acontece devagar, em segundo plano, e pausa enquanto uma verificação ou sincronização está em andamento, quando um serviço pede para reduzir a velocidade ou quando falta espaço na sua Machine. As mensagens novas sempre têm prioridade.

Depois que o histórico de uma caixa de e-mail é importado, sua Machine lê mais uma vez os e-mails que guarda para encontrar detalhes de reservas e passagens. Assim, as reservas antigas também aparecem em [viagens e eventos](calendar.md#trips-and-events). A leitura acontece no mesmo ritmo lento e pausa pelos mesmos motivos.

O processo usa o acesso que cada conexão já tem. Você não precisa aprovar nada.

## Depois de um tempo sem conexão

Se uma conexão não pôde ser lida por mais de uma semana, por exemplo, porque o computador ficou desligado nas férias, a última semana é importada primeiro. Depois, sua Machine volta até onde parou, até 90 dias, pouco a pouco. Mensagens com menos de um mês ainda podem virar tarefas; as mais antigas são guardadas como histórico.

## Notas das mensagens que você escreveu

Depois que o histórico e as mensagens novas de uma caixa de e-mail do Gmail são importados, sua Machine lê uma vez os e-mails que você mesmo escreveu e guarda informações sobre como você trabalha: suas tarifas e condições, como prefere que as coisas sejam feitas e do que você cuida.

A leitura de mensagens do Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X e outros e-mails, além do que você escreve conforme chega, cerca de uma vez por dia, está em fase de testes: `history_notes_channels` no [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) ativa esse recurso.

Essas informações aparecem em **Aprendizado**, **O que aprendi**, cada uma com o local e a data em que você escreveu e suas próprias palavras. Você pode **Editar** ou **Remover** qualquer uma delas. Uma informação removida não volta, mesmo que você diga isso de novo.

- Só contam as palavras que você escreveu. O que outra pessoa pediu não mostra como você trabalha, assim como uma reação, uma citação ou uma mensagem encaminhada.
- Só ficam as informações duradouras: "Nunca atendo ligações antes das 10" fica; "mande amanhã" não.
- O que você contou a um cliente fica associado a esse cliente. Só o que você contou aos seus próprios colegas, e a mais ninguém, vale para todos.
- O que você diz sobre si mesmo, seu produto ou sua casa fica como informação sua, em O que aprendi, nunca na página da pessoa a quem você contou. A página dela só mostra informações sobre ela, como o preço dela ou o pedido dela, mencionados pelo nome.
- A leitura usa o que sua Machine já tem. Nenhuma informação é solicitada ao Slack, WhatsApp ou outro serviço.
- O que você contou a um cliente fica na página dele no Graph. Só vale para todos quando você contou apenas aos seus próprios colegas, por e-mail ou mensagem direta. Chats em grupo e canais do Slack nunca criam uma regra para todos. Várias pessoas de um mesmo cliente ainda contam como um único cliente. Um acordo para um cliente continua associado a ele, mesmo que você tenha contado a um colega. De outros chats em grupo, só fica o que diz respeito a uma pessoa, como quem realiza uma tarefa.
- Quando uma mensagem sua mais recente muda alguma informação, a mais nova prevalece, e o que ela substitui sai de O que aprendi, com a opção **Desfazer** em **Alterações**. Uma mensagem antiga que chega depois nunca substitui uma mais recente.
- Cada conexão é analisada separadamente, em qualquer idioma que você use.
- Uma regra que você escreveu duas vezes, com outras palavras ou de dois pontos de vista, ou em partes (um objetivo e sua meta), fica registrada uma só vez.
- Uma nota que só diria "ele" ou "ela" identifica a pessoa com base na sua mensagem ou é descartada.
- O conteúdo é classificado como Trabalho ou Pessoal de acordo com o motivo: reservar a noite para o coral é algo Pessoal, mesmo que você tenha contado a um cliente. Uma nota Pessoal não aparece no trabalho.
- Nunca vira uma tarefa, uma promessa ou uma resposta. O que já passou continua no passado.

O processo acontece em segundo plano depois da primeira análise, aguarda enquanto uma verificação ou tarefa está sendo preparada, respeita os limites do seu plano como outros processos em segundo plano e usa no máximo 8 etapas curtas por execução. `history_notes: false` no arquivo de configurações desativa esse recurso.

## Até onde voltar

Cerca de um ano. Para alterar o período de uma conexão, abra o cartão dela em **Conexões**, toque em **Detalhes** e escolha **Histórico**: **Desativado**, **1 ano**, **2 anos** ou **Todos**. Se escolher um período maior, a importação continua de onde parou; se escolher um menor, o conteúdo já importado é mantido. No seu próprio computador, `history_days` no arquivo de configurações define o período para todas as conexões (0 desativa o recurso, ou `"all"`). O Telegram e outras fontes não importam histórico antigo.

A opção **Todos** busca todo o histórico disponível na fonte, no mesmo ritmo lento, depois das mensagens novas e do primeiro ou segundo ano de cada uma das outras conexões. Uma caixa de e-mail com 100.000 e-mails leva cerca de um dia e meio e ocupa de 0,3 a 1,5 GB em disco.

As mensagens do LinkedIn e do X abrangem 90 dias e são lidas muito lentamente: algumas leituras curtas por hora, apenas durante o dia, e nenhuma leitura por um dia se o site limitar o acesso, para manter sua conta segura (`social_history_days`, 0 desativa esse recurso).
