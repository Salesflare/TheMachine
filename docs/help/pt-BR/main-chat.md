---
title: Chat
area: cards
summary: Um chat contínuo com The Machine para perguntar qualquer coisa ou delegar trabalho em todas as suas tarefas.
covers: main-chat
code: dashboard/main-chat.js, dashboard/main-chat-rows.js, machine/app/ask_connect.py, machine/app/answer_shown.py, machine/app/main_chat.py, machine/app/answer_parts.py, machine/app/chat_reactions.py, machine/app/main_chat_voice.py, machine/app/owner_turn.py, machine/store/main_chat.py
order: 4
translated: e45df4197fc0f9f5
---
## Abrir

Selecione **Chat** no menu. Ele abre de onde você parou, no celular e no computador. Para falar sobre uma única tarefa, use o [chat dela](card-chat.md).

## O que perguntar

Digite ou toque no microfone e fale. Você pode adicionar fotos e arquivos: veja [Adicionar arquivos](card-chat.md#add-files). Uma foto enviada durante uma conversa por voz ao vivo recebe uma resposta por escrito, e a conversa continua.

- “O que devo fazer agora?” ou “Quem ainda está esperando por mim?”: a resposta leva em conta suas tarefas, mensagens e agenda.
- “Quando é a inspeção da caldeira?” também encontra tarefas, negócios no CRM, comentários em documentos e eventos da sua agenda. “O que a Kim me escreveu no Teams?” busca no Teams. O iMessage funciona da mesma forma.
- “Adie até sexta-feira” ou “marque a segunda como feita”: a ação acontece na hora, com **Desfazer** logo abaixo.
- “Escreva para Sam que sexta-feira está ótimo”: isso vira uma tarefa, e The Machine começa a trabalhar nela. O resultado aparece no chat.

Enquanto prepara uma resposta, você vê o que ela está fazendo, como “Conferindo suas tarefas” ou “Lendo 14 mensagens”, e há quanto tempo está trabalhando nisso.

Envie só um emoji, como ❤️, 😂 ou 🎉, e o robô responde com uma figurinha. Quando ela estiver esperando uma resposta ou um rascunho estiver pronto, seu emoji vale como resposta, como se você tivesse escrito. Você também pode pedir: “Me mande uma figurinha”, “outra” ou “uma de festa”.

Ela se lembra do que você disse antes, então é só continuar. Quando duas tarefas podem ser o que você quer dizer, ela pergunta qual delas.

## Alterar uma resposta

Esse recurso está em teste e disponível para algumas pessoas. Pergunte “Quando posso encontrar o Sam na semana que vem?”, “O que devo fazer primeiro hoje?” ou “Compare esses três orçamentos”, e a resposta vem em uma lista curta com opções em linhas.

- Diga ou digite o que quer mudar: “remova a segunda”, “só de manhã”, “coloque a última primeiro”, “coloque de volta”. Ou toque em **Editar** acima das opções e use a seta e o **×**.
- Cada opção mantém seu número, mesmo quando outras são removidas.
- Toque em **Escolher** ou diga “fique com a primeira”. The Machine cria uma tarefa para ela. Nada é reservado, enviado ou pedido até você confirmar na tarefa. Para uma reunião, ela informa se a outra pessoa vai receber um convite por e-mail ou pergunta se você quer escrever para ela.
- **Desfazer** reverte a última alteração e também uma escolha, desde que nada tenha acontecido com a tarefa.

Pergunte “Como foram nossos custos de hospedagem este ano?” para ver um gráfico. Altere o período acima dele ou dizendo “os últimos seis meses”. Toque em uma barra para ver o valor exato. “Coloque em um gráfico”, “faça uma tabela” e “em euros” dão continuidade ao que você acabou de dizer. Pergunte “Onde Sam disse isso?” para ver a mensagem com as palavras destacadas, ou “O que mudou no contrato de aluguel?” para ver o que foi removido e o que é novo.

Os horários livres vêm da sua própria agenda, no seu fuso horário. The Machine não sabe quando a outra pessoa está livre. No Telegram e no Slack, as opções aparecem como texto e você pode alterá-las escrevendo.

## Conecte as fontes necessárias para responder

Esse recurso está em teste e disponível para algumas pessoas. Pergunte “Quando vou me reunir com Pieter?” sem conectar uma agenda, e a resposta vem em uma frase com um botão, como **Conectar Google Agenda**. Depois de conectar, sua pergunta é respondida automaticamente. Você não precisa perguntar de novo.

- Funciona da mesma forma quando você sai de uma fonte (**Entrar de novo**) ou a desativa (**Ativar**).
- Para um app que The Machine ainda não conhece, uma Machine hospedada pode oferecer criar a conexão.
- A primeira leitura pode levar alguns minutos. The Machine avisa e responde com o que já tem.
- Pressione **Agora não** para que The Machine pare de oferecer isso por um mês. Um pequeno link continua abaixo da resposta.
- Uma tarefa ou rotina que precisa de uma fonte mostra o mesmo botão e continua automaticamente depois.
- No Telegram e no Slack, você recebe um link para o app. A resposta aparece onde você perguntou.

Conectar só permite que The Machine leia ou use essa fonte. Qualquer coisa enviada ainda depende da sua confirmação.

## Reagir com emoji

Esse recurso está em teste e disponível para algumas pessoas. Clique em uma mensagem da The Machine ou toque nela no celular e escolha um emoji. Para removê-lo, toque no emoji abaixo da mensagem e pressione **Remover reação**. Se a mensagem fizer uma pergunta, sua reação vale como resposta uma única vez. Alterá-la depois não desfaz nada. A reação nunca envia nada.

A The Machine também reage às suas mensagens, às vezes em vez de responder por escrito, como com um coração quando você agradece. Isso não acontece durante a conversa por voz.

## Conversar por voz

Toque na onda na caixa de mensagem e permita o acesso ao microfone, se solicitado. Quando o microfone e **×** aparecerem ao lado da caixa de mensagem, fale como se estivesse em uma ligação e fale por cima para interromper. O que vocês disserem aparece no chat. Veja [Falar ao vivo](talk-live.md) para saber o que ela pode fazer.

- A conversa continua a partir do que você já digitou, e você pode continuar digitando: ela responde em voz alta.
- A tarefa em que ela está trabalhando aparece no chat, com o rascunho. Para enviar por voz, ouça o rascunho e diga “sim” em voz alta.
- No relógio ou com [Falar em qualquer app](mobile-app.md#talk-from-any-app-android) no Android, você usa o mesmo chat.
- O que você já falou em **Falar** aparece no início do chat.
- Enquanto isso, você pode usar outras páginas: uma barra pequena fica na parte inferior, e **Chat** leva você de volta. **×** encerra a conversa por voz, não o chat.

No seu próprio computador, a conversa por voz pode usar seu plano do ChatGPT. Veja [Conversa por voz com seu plano do ChatGPT](talk-live.md#talk-on-your-chatgpt-plan).

Não aparece a onda? Sua Machine ainda não tem voz. Digitar e usar o microfone funcionam da mesma forma, inclusive depois que os minutos mensais de **Falar** acabam.

## Também no Telegram e no Slack

Se você usa The Machine no [Telegram](telegram.md) ou escreve diretamente para ela no [Slack](slack.md#the-machine-in-slack), é o mesmo chat. Pergunte em um lugar e continue no outro. O app mostra tudo, com uma pequena marcação nas mensagens que você escreveu em outro lugar. O Telegram e o Slack mostram apenas o que você escreveu neles, e as respostas aparecem onde você perguntou. O que você perguntar em um canal do Slack não entra nesse chat.

Os administradores do Slack da sua empresa podem conseguir exportar as mensagens diretas.

## Rascunhos

Quando uma tarefa aparece, ela é mostrada como um cartão com o rascunho e um botão próprio. Leia o rascunho e toque no botão ou responda “envie”. Um “sim” só vale para um rascunho que já estava na tela antes de você escrever. Se o rascunho mudou nesse meio-tempo, The Machine mostra primeiro a versão nova.

O chat da tarefa mostra uma linha curta, como “Resumido, como você pediu no chat”. O que você conversou fica aqui: toque em **Falou sobre isso no chat** na tarefa para ver a conversa.

## O que fica salvo

Seu chat fica salvo até você excluí-lo. Ele é armazenado com criptografia na sua Machine e faz parte de uma [exportação](knowledge-export.md).

- Para copiar uma mensagem, toque ou clique nela e depois pressione **Copiar**.
- Para excluir uma mensagem, toque ou clique nela e depois pressione **Excluir**. Isso também vale para o que você disse em voz alta.
- Para excluir tudo, pressione **Excluir este chat** na parte de cima do chat. O que mudou nas suas tarefas continua salvo, assim como as próprias mensagens no Telegram e no Slack.
