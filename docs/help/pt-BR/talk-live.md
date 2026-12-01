---
title: Conversar ao vivo
area: cards
summary: Uma conversa por voz com The Machine sobre uma tarefa, usando a voz da OpenAI. Funciona no chat da tarefa e só envia um rascunho depois que você confirma.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: eff30f82125089cc
---
## Começar uma conversa

No chat de uma tarefa, toque na onda ao lado do microfone e permita o acesso ao microfone, se solicitado. Quando a barra mostrar **Ao vivo**, fale como se estivesse em uma ligação. The Machine responde em voz alta. Fale por cima para interromper.

The Machine conhece esta tarefa: as mensagens, o rascunho e o chat dela. Também pode consultar suas outras tarefas. Diga "marque como feito", "adie até amanhã às 9" ou "não precisa" e ela faz isso. Diga "não, não isso" logo depois para desfazer. Os horários seguem o fuso horário do seu [Horário de trabalho](work-hours.md).

Ela entende o idioma do app e os idiomas listados no navegador. Tosse, ruído e outros idiomas não recebem resposta nem aparecem na transcrição.

A barra tem **Silenciar** e **Encerrar**. Diga tchau e a conversa termina sozinha. Cada conversa dura até 10 minutos, com uma contagem regressiva no último minuto. Comece outra para continuar.

## Conversar sobre todas as suas tarefas

Toque em **Conversar** na barra lateral (no menu, no celular). The Machine diz quantas tarefas estão esperando e percorre as que estão em **Para você**, uma por uma, na ordem em que aparecem na lista. Ela avisa quando uma tarefa marcada como **Preparando…** fica pronta.

A conversa tem uma página própria: a tarefa atual fica no topo, com o rascunho e **Abrir o chat**.

Peça para ela ler um rascunho, alterá-lo, adiá-lo, marcá-lo como feito ou passar para a próxima tarefa. O que você disser sobre uma tarefa vai para o chat dela. The Machine menciona tarefas novas quando há uma pausa. Diga "adicione uma tarefa para..." para incluir uma sem perder o ponto em que estava.

Pergunte sobre uma pessoa, organização, projeto, reunião ou promessa. The Machine pesquisa e mostra o que encontrar. Ela também pode descartar, renomear ou reabrir tarefas, inclusive as que estão em **Feito / descartado**. Para qualquer outra coisa, ela encaminha a pergunta para o chat de uma nova tarefa e conta a resposta.

Ela se lembra das conversas anteriores com você. Pergunte "o que decidi sobre o encontro fora do escritório?" e ela responde, inclusive dizendo quando você falou isso. Só a opção Conversar na barra lateral faz isso.

Enquanto isso, você pode acessar outras páginas: a barra continua na parte inferior, e **Conversar** leva você de volta. Essa conversa dura até 30 minutos. Ela continua em segundo plano em computadores e no Android. No iPhone, para quando o app sai da tela.

## Peça algo e confirme antes de enviar

Peça algo, como "escreva uma resposta dizendo que quinta-feira funciona", e The Machine encaminha o pedido para o chat da tarefa como se você tivesse digitado. O chat segue as regras habituais.

O chat também pode pesquisar informações, como o horário de funcionamento de uma loja. Ele mostra que está trabalhando, e você pode continuar conversando. Quando a resposta estiver pronta, The Machine avisa você e diz onde encontrou a informação.

Para enviar um rascunho, peça isso. The Machine lê o rascunho em voz alta (para quem vai, o assunto e o texto) e pergunta algo como "Enviar esta resposta por e-mail para Sam?". Você pode deixar o celular no bolso. Diga um sim claro, como "sim, envie", e o rascunho será enviado.

- Ela envia exatamente o rascunho que leu. Se o rascunho mudar, ela lê e pergunta de novo. Uma pergunta expira se você não responder em até 3 minutos.
- Qualquer resposta que não seja um sim claro não envia nada.
- Um rascunho que você já viu ou ouviu não é lido novamente. The Machine só pergunta, por exemplo: "Enviar para Pat?".
- Diga "envie todos os que estão prontos" e ela menciona todos em uma só pergunta. Um sim envia todos.
- Depois que você confirma, Conversar mostra **Desfazer** com uma contagem regressiva. Toque nessa opção ou diga "desfazer" ou "espera".
- Depois do envio, Conversar diz "Enviado." e a tarefa mostra **Enviado para** aquela pessoa, com o horário. Se o envio falhar, Conversar explica o motivo. Pergunte "foi enviado?" a qualquer momento: ela verifica e nunca adivinha.

Você também pode tocar em **Aprovar**.

Diga "faça" para iniciar a tarefa na The Machine, como em **Fazer**. Diga "relate um bug" para enviar um relatório de bug, como em **Relatar um bug** na Ajuda.

## Escolher uma voz

Em **Configurações**, **Geral**, na opção **Entrada por voz**, escolha uma **Voz** e toque em reproduzir para ouvi-la. **Cedar** é a voz padrão. A voz Cove do ChatGPT não está disponível.

## Um registro no chat

Tudo o que for dito aparece no chat da tarefa, abaixo de uma linha **Conversa ao vivo**, para você consultar depois.

## O que você precisa

A conversa ao vivo usa a voz da OpenAI, então sua Machine precisa de uma destas opções:

- Uma conta do ChatGPT: incluída nos planos que oferecem esse recurso.
- Uma chave de API da OpenAI: a OpenAI cobra por minuto, e a barra informa isso. Se você tiver as duas opções, sua Machine usa a chave.

Em **Configurações**, **Geral**, **Entrada por voz**, você pode conferir se a conversa ao vivo está pronta. Sem a OpenAI, o ícone de onda não aparece. O áudio vai direto do navegador para a OpenAI.

## Quando não funciona

- **O microfone está bloqueado**: permita o acesso ao microfone nas configurações do navegador para este site.
- **O microfone está desligado para The Machine**: no app para computador, ative-o nas configurações do computador. No Mac: Ajustes do Sistema, Privacidade e Segurança, Microfone.
- **Não foi possível iniciar o microfone**: talvez outro app esteja usando o microfone. Feche esse app e tente novamente.
- **Não foi possível iniciar a conversa ao vivo**: confira seu login do ChatGPT ou sua chave da OpenAI e tente novamente.
- **A conversa demorou demais para começar** ou a IA na sua Machine **não está respondendo**: tente novamente em um minuto.
- **A conversa ao vivo perdeu a conexão**: comece novamente. O que foi dito continua no chat.
- A conversa diz que não consegue entender o que você falou: confira o microfone ou digite no chat.
