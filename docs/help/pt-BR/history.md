---
title: Histórico
area: connections
summary: Por padrão, um ano de e-mails, reuniões, chats e páginas do Notion mais antigos, ou tudo, para pesquisar, ler e conhecer as pessoas. Nunca cria uma tarefa.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: b6e949f4a44a7452
---
## O que ele guarda

Sua Machine importa cerca de um ano de e-mails, reuniões, páginas do [Notion](notion.md) e mensagens do WhatsApp, Slack e Teams, ou mais, se você escolher essa opção (veja Como escolher o período, abaixo). A pesquisa encontra esse conteúdo, inclusive por significado, as conversas mostram as mensagens e o [Calendário](calendar.md) mostra reuniões passadas.

Cada conexão em **Conexões** informa até quando ela chega, por exemplo, **Histórico: desde** novembro de 2025.

## O que ele adiciona ao seu Graph

Seu [Graph](graph.md) leva esse conteúdo em conta: o quanto você é próximo das pessoas, quando conversou com elas pela última vez, quem conhece quem e as próprias pessoas e organizações. A linha do tempo de uma pessoa ou organização também mostra esse conteúdo, para que o último contato esteja sempre lá. As respostas do seu Fleet para "quem conhece alguém" usam esse conteúdo das contas de trabalho, seguindo as mesmas [regras de compartilhamento](sharing-rules.md) que valem para e-mails novos.

Ele leva em conta cerca dos últimos 13 meses. O histórico mais antigo fica disponível para pesquisa e leitura.

## O que ele nunca faz

O histórico, por si só, nunca cria uma tarefa nem uma promessa, nunca conta como algo novo, nunca inicia uma verificação e nunca adiciona nada a um projeto. O histórico pessoal continua pessoal, como os e-mails pessoais.

Uma mensagem com mais de um mês que só aparece agora também conta como histórico, por exemplo, um e-mail antigo que você arquiva ou move para outra pasta. Tarefas criadas antes a partir desses e-mails, que você não alterou, são encerradas uma vez como Não precisa, com a opção **Desfazer** disponível por um dia.

Além da pesquisa por significado, seu modelo de IA lê esse conteúdo nestes casos:

- o que aparece nos resultados de uma pesquisa, por exemplo, para responder a uma pergunta sua ou trabalhar em uma tarefa
- e-mails com detalhes de reservas, para [viagens e eventos](calendar.md#trips-and-events)
- um [resumo para a reunião](calendar.md#ready-for-your-meetings): anotações de reuniões anteriores e algumas mensagens mais antigas com as pessoas que você vai encontrar
- as mensagens que você mesmo escreveu, para aprender como trabalha, incluindo decisões duradouras, os motivos, as alternativas e as suposições que você mencionou
- se você adicionar **O que mudou?** em [Rotinas](routines.md), e-mails e mensagens de chat antigos que correspondam a mensagens novas do mesmo tipo, Trabalho ou Pessoal

## Quando ele funciona

Ele começa depois de analisar suas mensagens pela primeira vez e, para cada conexão, só depois que os dados da primeira semana estiverem disponíveis. Isso também vale para conexões que você adicionar mais tarde. Ele funciona devagar em segundo plano e pausa enquanto uma verificação ou sincronização está em andamento, quando um serviço pede que ele diminua o ritmo ou quando falta espaço na sua Machine. As mensagens novas sempre vêm primeiro.

Depois que o histórico de uma caixa de e-mail é importado, sua Machine lê mais uma vez os e-mails que guarda para encontrar detalhes de reservas e passagens. Assim, as reservas antigas também aparecem em [viagens e eventos](calendar.md#trips-and-events). A leitura acontece no mesmo ritmo lento e pausa pelos mesmos motivos.

Ele usa o acesso que cada conexão já tem. Não é preciso aprovar nada novo.

## Depois de um período sem uso

Quando não foi possível ler uma conexão por mais de uma semana, como um computador que ficou desligado durante as férias, a última semana é importada primeiro. Depois, sua Machine volta até o ponto em que parou, até um limite de 90 dias, aos poucos. Mensagens com menos de um mês ainda podem virar uma tarefa. As mais antigas ficam guardadas como histórico.

## Anotações das suas próprias mensagens

Depois que o histórico e as mensagens novas de uma caixa do Gmail são importados, sua Machine lê uma vez os e-mails que você mesmo escreveu e guarda informações sobre como você trabalha: seus preços e condições, como prefere que as coisas sejam feitas e do que cuida.

A leitura de mensagens do Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X e outros e-mails, além do que você escreve, conforme chega, cerca de uma vez por dia, está em fase de testes: `history_notes_channels` no [guia de configuração](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) ativa esse recurso.

As informações aparecem em **Aprendizado**, em **O que aprendi**, cada uma com o local e a data em que você escreveu e suas próprias palavras. Use **Editar** ou **Remover** em qualquer uma delas. Uma informação removida nunca volta, mesmo que você a mencione novamente.

- Só contam as suas próprias palavras. O que outra pessoa pediu não mostra como você trabalha, assim como uma reação, uma citação ou um encaminhamento.
- Só ficam as informações duradouras: "Nunca atendo ligações antes das 10" fica guardado; "mande amanhã" não.
- O que você disse a um cliente fica associado a esse cliente. Só o que você disse aos seus próprios colegas, e a mais ninguém, vale para todos.
- O que você diz sobre si mesmo, seu produto ou sua casa fica guardado como informação sua, em O que aprendi, nunca no perfil da pessoa com quem você falou. O perfil dela só mostra informações sobre ela, como o preço ou o pedido dela, mencionados pelo nome.
- Ele lê o que sua Machine já tem. Não pede nada ao Slack, ao WhatsApp nem a qualquer outro serviço.
- Algo que você disse a um cliente continua associado a ele, na página do Graph dele. Só vale para todos quando você disse algo apenas aos seus próprios colegas, por e-mail ou mensagem direta. Chats em grupo e canais do Slack nunca criam uma regra para todos. Várias pessoas de um cliente ainda contam como um só cliente. Uma negociação de um cliente continua associada a ele mesmo quando você falou dela com um colega. Em outros chats em grupo, só fica guardado o que diz respeito a uma pessoa, como quem cuida de uma tarefa.
- Quando uma mensagem sua mais recente muda alguma informação, vale a mais recente, e o que ela substitui sai de O que aprendi, com a opção **Desfazer** em **Alterações**. Uma mensagem mais antiga que chega depois nunca substitui algo mais recente.
- Cada conexão é analisada separadamente, em qualquer idioma que você escreva.
- A mesma regra escrita duas vezes, com outras palavras ou de dois pontos de vista, ou em partes, como um objetivo e sua meta, fica guardada uma só vez.
- Uma anotação que só diria "ele" ou "ela" identifica a pessoa com base na sua mensagem ou é deixada de fora.
- A classificação como Trabalho ou Pessoal depende do motivo: uma noite reservada para o seu coral é Pessoal, mesmo que você tenha contado isso a um cliente. Uma anotação Pessoal não aparece no trabalho.
- Informações privadas nunca são guardadas: saúde, vida amorosa, fé, política, salário, economias ou dívidas, senhas e códigos, ou o que for dito em confiança. Se alguma tiver sido guardada antes, ela será removida uma vez. **Alterações** mostra quantas, com a opção **Desfazer**.
- Nunca cria uma tarefa, uma promessa ou uma resposta. O que já terminou continua terminado.

Ele funciona em segundo plano depois da primeira análise, espera enquanto uma verificação ou tarefa está sendo preparada, respeita os limites do seu plano como outros processos em segundo plano e usa no máximo 9 etapas curtas por análise. `history_notes: false` no arquivo de configurações desativa esse recurso.

## Como escolher o período

Cerca de um ano. Para mudar o período de uma conexão, abra o cartão dela em **Conexões**, depois **Detalhes**, e escolha **Histórico**: **Desativado**, **1 ano**, **2 anos** ou **Todos**. Para buscar um período maior, ele continua de onde parou; para um período menor, mantém o que já foi importado. No seu próprio computador, `history_days` no arquivo de configurações define o período para todas as conexões (0 desativa o recurso, ou `"all"`). O Telegram e outras fontes não importam histórico mais antigo.

**Todos** busca o máximo que a fonte tiver, no mesmo ritmo lento, depois das mensagens novas e depois do primeiro ou dos primeiros dois anos de todas as outras conexões. Uma caixa com 100,000 e-mails leva cerca de um dia e meio e ocupa de 0.3 a 1.5 GB em disco.

As mensagens do LinkedIn e do X voltam até 90 dias e são lidas bem devagar: algumas leituras pequenas por hora, somente durante o dia, e nenhuma por um dia se o site dificultar o acesso, para manter sua conta segura (`social_history_days`, 0 desativa esse recurso).
