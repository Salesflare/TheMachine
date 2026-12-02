---
title: Converse ao vivo
area: cards
summary: Converse por voz com The Machine sobre uma tarefa usando a voz da OpenAI. A conversa acontece no chat da tarefa, e um rascunho só é enviado depois que você autoriza.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 42f5b9dd6bfcfcf7
---
## Comece uma conversa

No chat de uma tarefa, toque na onda ao lado do microfone e permita o acesso ao microfone, se solicitado. Quando a barra mostrar **Ao vivo**, fale como se estivesse em uma ligação. The Machine responde em voz alta. Fale por cima para interromper.

Ela conhece esta tarefa: as mensagens, o rascunho e o chat. Também pode consultar suas outras tarefas. Diga “marque como feito”, “adie até amanhã às 9” ou “não precisa” para que ela faça isso. Diga “não, não era isso” logo em seguida para desfazer. Os horários seguem o fuso horário do seu [Horário de trabalho](work-hours.md).

Ela escuta no idioma do app e nos idiomas listados pelo navegador. Tosse, ruído e outros idiomas não recebem resposta e não aparecem na transcrição.

A barra tem as opções **Silenciar** e **Encerrar**. Diga tchau para encerrar a conversa. Cada conversa dura até 10 minutos, com uma contagem regressiva no último minuto. Comece de novo para continuar.

## Converse sobre todas as suas tarefas

Toque em **Conversa** na barra lateral (ou no menu, no celular). The Machine diz quantas tarefas estão pendentes e percorre, uma por uma, as tarefas em **Para você**, na ordem em que aparecem na lista. Ela avisa quando uma tarefa marcada como **Preparando…** estiver pronta.

A conversa tem uma página própria: a tarefa atual aparece no topo, com o rascunho e a opção **Abrir o chat**.

Peça para ela ler um rascunho, alterá-lo, adiá-lo, marcá-lo como feito ou passar para a próxima tarefa. O que você disser sobre uma tarefa vai para o chat dela. The Machine menciona novas tarefas quando há uma pausa. Diga “adicione uma tarefa para...” para criar uma sem perder seu lugar.

Pergunte sobre uma pessoa, organização, projeto, reunião ou promessa. The Machine pesquisa e mostra o que encontrar. Ela pode ler o que veio logo antes e depois de uma mensagem ou listar mensagens por remetente e horário. Também pode descartar, renomear ou reabrir tarefas, inclusive as que estão em **Feito / descartado**. Para qualquer outra coisa, ela encaminha a pergunta para o chat de uma nova tarefa e conta a resposta.

Ela se lembra das conversas anteriores. Pergunte “o que decidi sobre o encontro da equipe fora do escritório?” para saber o que você decidiu e quando disse isso. Só a opção Conversa na barra lateral faz isso.

Enquanto isso, você pode usar outras páginas: a barra continua na parte inferior, e **Conversa** leva você de volta. A conversa dura até 30 minutos. Em computadores e no Android, ela continua em segundo plano. No iPhone, para quando o app sai da tela.

## Peça o que quiser e autorize o envio

Peça algo, como “escreva uma resposta dizendo que quinta-feira funciona”, e The Machine envia o pedido ao chat da tarefa como se você tivesse digitado. O chat segue as regras de sempre.

O chat também pode consultar informações, como o horário de funcionamento de uma loja. Ele mostra que está trabalhando, e você pode continuar conversando. Quando a resposta estiver pronta, The Machine avisa você e diz onde encontrou a informação.

Para enviar um rascunho, diga isso. The Machine lê o conteúdo em voz alta (destinatário, todos os Cc e Bcc, assunto, arquivos e texto) e pergunta algo como “Quer enviar esta resposta por e-mail para Sam?”. Você pode estar com o celular no bolso. Diga um sim claro, como “sim, envie”, para enviar o rascunho.

- Ela envia exatamente o rascunho que leu. Se deixar de fora uma pessoa, um Cc ou Bcc, um arquivo, um valor, um “não” ou o destino de um link, nada será enviado e ela dirá o que faltou. Se isso acontecer duas vezes, o rascunho ficará aguardando na tela. Se o rascunho mudar, ela lê e pergunta de novo.
- Um rascunho longo demais para ler em voz alta (mais de 4.000 caracteres ou mais de 20 pessoas) fica aguardando na tela. Uma pergunta expira se você não responder em até 3 minutos.
- Sem um sim claro, nada é enviado.
- Um rascunho que você já viu ou ouviu não é lido de novo. The Machine só pergunta algo como “Quer enviar para Pat?”.
- Diga “envie todos os prontos” e ela menciona todos em uma única pergunta. Um sim envia todos.
- Depois que você autorizar, a Conversa mostra **Desfazer** com uma contagem regressiva. Toque nessa opção ou diga “desfazer” ou “espere”.
- Depois do envio, a Conversa diz “Enviado.” e a tarefa mostra **Enviado para** a pessoa e o horário. Se o envio falhar, a Conversa explica o motivo. Pergunte “foi enviado?” quando quiser: ela confere e nunca adivinha.

Você também pode tocar em **Aprovar**.

Diga “faça” para iniciar a tarefa com The Machine, como ao tocar em **Fazer**. Diga “relate um bug” para enviar um relatório de bug, como ao tocar em **Relatar um bug** na Ajuda.

## Escolha uma voz

Em **Configurações**, toque em **Geral** e, na seção **Entrada por voz**, escolha uma **Voz**. Toque em reproduzir para ouvir. **Cedar** é a voz padrão. A voz Cove do ChatGPT não está disponível.

## Um registro no chat

Tudo o que for dito aparece no chat da tarefa, abaixo de uma linha **Conversa ao vivo**, para você consultar depois.

## Requisitos

A conversa ao vivo usa a voz da OpenAI, então sua Machine precisa de uma destas opções:

- Uma conta do ChatGPT: incluída nos planos que oferecem esse recurso.
- Uma chave de API da OpenAI: a OpenAI cobra por minuto, e a barra informa isso. Se você tiver as duas opções, sua Machine usará a chave.

**Configurações**, **Geral** e **Entrada por voz** mostram se a conversa ao vivo está pronta. Sem a OpenAI, a onda não aparece. O áudio vai do navegador direto para a OpenAI.

## Quando não funciona

- **O microfone está bloqueado**: permita o acesso ao microfone para este site nas configurações do navegador.
- **O microfone está desativado para The Machine**: no app para computador, ative-o nas configurações do computador. No Mac: Ajustes do Sistema, Privacidade e Segurança, Microfone.
- **Não foi possível iniciar o microfone**: outro app pode estar usando-o. Feche esse app e tente de novo.
- **Não foi possível iniciar a conversa ao vivo**: confira sua conta do ChatGPT ou sua chave da OpenAI e tente de novo.
- **A conversa demorou demais para começar** ou a IA da sua Machine **não está respondendo**: tente de novo em um minuto.
- **A conversa ao vivo perdeu a conexão**: comece de novo. O que foi dito continua no chat.
- Se ela disser que não entendeu o que você falou, confira o microfone ou digite no chat.
