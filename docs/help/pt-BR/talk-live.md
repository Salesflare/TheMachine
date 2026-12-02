---
title: Conversar ao vivo
area: cards
summary: Uma conversa por voz com The Machine sobre uma tarefa, usando a voz da OpenAI. Funciona no chat da tarefa e só envia um rascunho depois que você confirma.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: c29de216450f0302
---
## Começar uma conversa

No chat de uma tarefa, toque na onda ao lado do microfone e permita o acesso ao microfone, se solicitado. Quando a barra mostrar **Ao vivo**, fale como em uma ligação. The Machine responde em voz alta. Fale por cima para interromper.

Ela conhece esta tarefa: as mensagens, o rascunho e o chat. Também pode consultar suas outras tarefas. Diga “marque como feita”, “adie até amanhã às 9” ou “não precisa” para que ela faça isso. Diga “não, não isso” logo em seguida para desfazer. Os horários seguem o fuso horário definido em [Horário de trabalho](work-hours.md).

Ela escuta no idioma do app e nos idiomas listados pelo seu navegador. Tosse, ruídos e outros idiomas não recebem resposta nem aparecem na transcrição.

A barra tem as opções **Silenciar** e **Encerrar**. Diga tchau para encerrar a conversa. Cada conversa dura até 10 minutos, com uma contagem regressiva no último minuto. Comece de novo para continuar.

## Conversar sobre todas as suas tarefas

Toque em **Conversar** na barra lateral, ou no menu, se estiver no celular. The Machine informa quantas tarefas estão aguardando e percorre, uma por uma, as tarefas em **Para você**, na ordem em que aparecem na lista. Ela avisa quando uma tarefa marcada como **Preparando…** estiver pronta.

A conversa tem uma página própria: a tarefa atual aparece no topo, com o rascunho e a opção **Abrir o chat**.

Peça para ela ler um rascunho, alterá-lo, adiá-lo, marcá-lo como feito ou passar para a próxima tarefa. O que você disser sobre uma tarefa vai para o chat dela. Quando houver uma pausa, ela menciona as tarefas novas. Diga “adicione uma tarefa para...” para incluir uma sem perder o lugar.

Pergunte sobre uma pessoa, organização, projeto, reunião ou promessa. Ela pesquisa e mostra o que encontrar. Também pode descartar, renomear ou reabrir tarefas, inclusive as que estão em **Feito / descartado**. Para qualquer outra coisa, ela encaminha a pergunta para o chat de uma nova tarefa e informa a resposta.

Ela se lembra das conversas anteriores com você. Pergunte “o que decidi sobre o encontro fora do escritório?” para saber o que decidiu e quando. Só **Conversar**, na barra lateral, faz isso.

Você pode acessar outras páginas enquanto isso: a barra continua na parte inferior, e **Conversar** leva você de volta. Esta conversa dura até 30 minutos. Ela continua em segundo plano em computadores e no Android. No iPhone, para quando o app sai da tela.

## Peça algo e confirme antes de enviar

Peça algo, como “escreva uma resposta dizendo que quinta-feira funciona”, e The Machine encaminha o pedido para o chat da tarefa, como se você tivesse digitado. O chat segue as regras de sempre.

O chat também pode pesquisar informações, como o horário de funcionamento de uma loja. Ele mostra que está trabalhando, e você pode continuar conversando. Quando a resposta estiver pronta, The Machine avisa você e informa onde encontrou a resposta.

Para enviar um rascunho, diga isso. The Machine lê o conteúdo em voz alta, incluindo o destinatário, todos os campos Cc e Cco, o assunto, os arquivos e o texto, e pergunta algo como “Enviar esta resposta por e-mail para Sam?”. Você pode deixar o celular no bolso. Diga claramente que sim, como “sim, envie”, e o rascunho será enviado.

- Ela envia exatamente o rascunho que leu. Se deixar de fora uma pessoa, um campo Cc ou Cco, um arquivo, um valor, um “não” ou o destino de um link, nada será enviado e ela dirá o que faltou. Se isso acontecer duas vezes, o rascunho ficará aguardando na tela. Se o rascunho mudar, ela o lê e pergunta de novo.
- Um rascunho longo demais para ler em voz alta, com mais de 4.000 caracteres ou mais de 20 pessoas, ficará aguardando na tela. Uma pergunta sem resposta por mais de 3 minutos expira.
- Sem uma confirmação clara, nada é enviado.
- Um rascunho que você já viu ou ouviu não será lido de novo. Ela só pergunta algo como “Enviar para Pat?”.
- Diga “envie todos os que estão prontos” para ela mencionar todos em uma só pergunta. Uma confirmação envia todos.
- Depois da confirmação, **Conversar** mostra a opção **Desfazer** com uma contagem regressiva. Toque nela ou diga “desfazer” ou “espere”.
- Depois do envio, **Conversar** diz “Enviado.”, e a tarefa mostra **Enviado para** a pessoa, com o horário. Se o envio falhar, **Conversar** explica o motivo. Pergunte “foi enviado?” a qualquer momento: ela confere, sem adivinhar.

Você também pode tocar em **Aprovar**.

Diga “faça” para iniciar a execução da tarefa por The Machine, como ao tocar em **Fazer**. Diga “relate um bug” para enviar um relatório de bug, como ao tocar em **Relatar um bug** na Ajuda.

## Escolher uma voz

Em **Configurações**, **Geral**, em **Entrada por voz**, escolha uma **Voz** e toque em reproduzir para ouvi-la. **Cedar** é a voz padrão. A voz Cove do ChatGPT não está disponível.

## Um registro no chat

Tudo o que for dito aparece no chat da tarefa, abaixo de uma linha **Conversa ao vivo**, para você consultar depois.

## O que você precisa

Conversar ao vivo usa a voz da OpenAI. Por isso, sua Machine precisa de uma destas opções:

- Uma conta do ChatGPT: incluída nos planos que oferecem esse recurso.
- Uma chave de API da OpenAI: a OpenAI cobra por minuto, e a barra informa isso. Se você tiver as duas opções, sua Machine usa a chave.

Em **Configurações**, **Geral**, **Entrada por voz** mostra se Conversar ao vivo está pronto. Sem a OpenAI, a onda não aparece. O áudio vai do seu navegador diretamente para a OpenAI.

## Se não funcionar

- **O microfone está bloqueado**: permita o acesso ao microfone para este site nas configurações do navegador.
- **O microfone está desativado para The Machine**: no app para computador, ative-o nas configurações do computador. No Mac: Ajustes do Sistema, Privacidade e Segurança, Microfone.
- **Não foi possível iniciar o microfone**: outro app pode estar usando o microfone. Feche esse app e tente de novo.
- **Não foi possível iniciar Conversar ao vivo**: confira se você está conectado à sua conta do ChatGPT ou se a chave da OpenAI está correta e tente de novo.
- **A conversa demorou demais para começar** ou a IA na sua Machine **não está respondendo**: tente de novo em um minuto.
- **A conexão com Conversar ao vivo foi perdida**: comece de novo. O que foi dito continua no chat.
- Se ela disser que não entendeu o que você falou, confira o microfone ou digite no chat.
