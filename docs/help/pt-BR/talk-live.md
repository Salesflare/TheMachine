---
title: Converse ao vivo
area: cards
summary: Uma conversa por voz com The Machine sobre uma tarefa, usando a voz da OpenAI. Ela funciona no chat da tarefa e só envia um rascunho depois que você confirma.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 107ec0366c3a16a5
---
## Comece uma conversa

No chat de uma tarefa, toque na onda ao lado do microfone e permita o acesso ao microfone, se solicitado. Quando a barra mostrar **Ao vivo**, fale como se estivesse em uma ligação. The Machine responde em voz alta. Fale por cima para interrompê-la.

Ela conhece esta tarefa: as mensagens, o rascunho e o chat dela. Também pode consultar suas outras tarefas. Diga "marque como feito", "adie até amanhã às 9" ou "não precisa" para que ela faça isso. Diga "não, não era isso" logo depois para desfazer. Os horários seguem o fuso horário definido em [Horário de trabalho](work-hours.md).

Ela escuta no idioma do app e nos idiomas listados pelo navegador. Tosse, ruído e outros idiomas não recebem resposta nem aparecem na transcrição.

A barra tem **Silenciar** e **Encerrar**. Diga tchau para encerrar a conversa. Cada conversa dura até 10 minutos, com uma contagem regressiva no último minuto. Comece outra para continuar.

## Converse sobre todas as suas tarefas

Toque em **Conversa** na barra lateral (ou no menu, no celular). The Machine diz quantas tarefas estão pendentes e percorre as tarefas em **Para você** uma por uma, na ordem em que aparecem na lista. Ela avisa quando uma tarefa marcada como **Preparando…** fica pronta.

A conversa tem uma página própria: a tarefa atual fica no topo, com o rascunho e a opção **Abrir o chat**.

Peça para ela ler um rascunho, alterá-lo, adiá-lo, marcá-lo como feito ou passar para a próxima tarefa. O que você disser sobre uma tarefa vai para o chat dela. Durante uma pausa, ela menciona as novas tarefas. Diga "adicione uma tarefa para..." para incluir uma sem perder seu lugar.

Ao limpar spam ou newsletters, ela resume cada e-mail em poucas palavras e pergunta o que fazer. Responda como faria com uma pessoa: "todo o spam", "mantenha o segundo" ou "pule" para deixá-lo de lado. Ela repete suas escolhas e só as salva depois de uma confirmação clara, como **Salvar escolhas**. Nada muda antes disso.

Se ela não puder fazer algo por voz, como tocar em Manter ou Cancelar em assinaturas, fazer login ou copiar um rascunho, ela avisa que é preciso usar a tela e passa para a próxima tarefa. Marcar como feito e adiar continuam funcionando.

Pergunte sobre uma pessoa, organização, projeto, reunião ou promessa para que ela pesquise e mostre o resultado. Ela pode ler o que veio antes e depois de uma mensagem ou listar mensagens por remetente e horário. Também pode descartar, renomear ou reabrir tarefas, inclusive as que estão em **Feito / descartado**. Para qualquer outra coisa, ela encaminha a pergunta para o chat de uma nova tarefa e conta a resposta.

Ela se lembra das conversas anteriores com você. Pergunte "o que decidi sobre o encontro da equipe?" para saber o que decidiu e quando disse isso. Só a opção Conversa na barra lateral faz isso.

Enquanto isso, você pode abrir outras páginas: a barra continua na parte inferior, e **Conversa** leva você de volta. Essa conversa dura até 30 minutos. Ela continua em segundo plano em computadores e Android. No iPhone, para quando o app sai da tela.

## No relógio

Em um relógio Wear OS pareado, **Conversa** na tela principal, o bloco **Conversa** ou o botão do assistente, pressionado por alguns segundos, inicia a Conversa completa da barra lateral. Ela percorre **Para você** tarefa por tarefa e cuida de rascunhos, consultas, conversas anteriores, pedidos para "fazer" e para "relatar um bug". Ao abrir uma tarefa no relógio, você também pode escolher **Conversa** para falar apenas sobre ela.

O áudio usa o microfone e o alto-falante do relógio ou, se estiverem conectados, fones de ouvido Bluetooth. A sessão ao vivo acontece no app do celular pareado. Se o celular não estiver conectado, o relógio mostra **Celular não conectado** e não inicia a conversa.

Conversar pelo relógio não conta como visualizar um rascunho na tela. Para ler um rascunho, abra-o no celular ou computador.

O envio segue exatamente as mesmas regras: os rascunhos são lidos na íntegra, incluindo todos os campos Cc e Bcc, o assunto, os anexos e o texto. É preciso confirmar claramente. A contagem regressiva de **Desfazer** aparece na tela do relógio e também pode ser controlada por voz. Rascunhos longos demais ficam disponíveis na tela. O relógio mostra **Ao vivo**, a tarefa atual, **Silenciar**, **Encerrar** e a contagem regressiva do último minuto. A conversa continua com a tela apagada e termina quando você se despede. Consulte o [Aplicativo para relógios Wear OS](wear-os.md).

## Peça algo e confirme antes de enviar

Peça algo, como "escreva uma resposta dizendo que quinta-feira funciona", e The Machine envia o pedido ao chat da tarefa como se você tivesse digitado. O chat segue as regras de sempre.

O chat também pode pesquisar informações, como o horário de funcionamento de uma loja. Ele mostra que está trabalhando, e você pode continuar conversando. Quando a resposta estiver pronta, The Machine conta o resultado e onde encontrou a informação.

Para enviar um rascunho, peça o envio. The Machine lê o conteúdo em voz alta, incluindo o destinatário, todos os campos Cc e Bcc, o assunto, os anexos e o texto, e pergunta algo como "Enviar esta resposta por e-mail para Sam?". Funciona mesmo com o celular no bolso. Diga claramente que sim, por exemplo, "sim, envie", e o rascunho será enviado.

- Ela envia exatamente o rascunho que leu. Se deixar de fora uma pessoa, um campo Cc ou Bcc, um anexo, um valor, um "não" ou o destino de um link, nada será enviado e ela dirá o que faltou. Se isso acontecer duas vezes, o rascunho ficará disponível na tela. Se o rascunho mudar, ela o lê e pede confirmação novamente.
- Rascunhos longos demais para ler em voz alta, com mais de 4.000 caracteres ou mais de 20 pessoas, ficam disponíveis na tela. Uma pergunta expira se você não responder em até 3 minutos.
- Sem uma confirmação clara, nada é enviado.
- Se você já viu ou ouviu um rascunho, ela não o lê de novo. Apenas pergunta algo como "Enviar para Pat?".
- Diga "envie todos os que estão prontos" para que ela mencione todos em uma pergunta. Uma confirmação envia todos.
- Depois da confirmação, a Conversa mostra **Desfazer** com uma contagem regressiva. Toque na opção ou diga "desfazer" ou "espera".
- Depois do envio, a Conversa diz "Enviado." e a tarefa mostra **Enviado para** essa pessoa, com o horário. Se o envio falhar, a Conversa explica o motivo. Pergunte "foi enviado?" a qualquer momento: ela verifica, nunca adivinha.

Você também pode tocar em **Aprovar**.

Diga "faça" para iniciar The Machine na tarefa, como ao tocar em **Fazer**. Diga "relate um bug" para enviar um relatório de bug, como ao tocar em **Relatar um bug** na Ajuda.

## Escolha uma voz

Em **Configurações**, toque em **Geral** e, em **Entrada por voz**, escolha uma **Voz**. Toque em reproduzir para ouvi-la. Cedar é a voz padrão. A voz Cove do ChatGPT não está disponível.

## Um registro no chat

Tudo o que for dito aparece no chat da tarefa, abaixo de uma linha **Conversa ao vivo**, para você consultar depois.

## O que você precisa

A conversa ao vivo usa a voz da OpenAI. Por isso, sua Machine precisa de uma destas opções:

- Uma conta do ChatGPT: incluída nos planos que oferecem esse recurso.
- Uma chave de API da OpenAI: a OpenAI cobra por minuto, e a barra informa isso. Se você tiver as duas opções, sua Machine usará a chave.

Em **Configurações**, **Geral**, **Entrada por voz**, você vê se a conversa ao vivo está pronta. Sem a OpenAI, a onda não aparece. O áudio vai do navegador diretamente para a OpenAI.

## Quando não funciona

- **O microfone está bloqueado**: permita o acesso ao microfone nas configurações do navegador para este site.
- **O microfone está desativado para The Machine**: no app para computador, ative-o nas configurações do computador. No Mac: Ajustes do Sistema, Privacidade e Segurança, Microfone.
- **Não foi possível iniciar o microfone**: outro app pode estar usando-o. Feche esse app e tente novamente.
- **Não foi possível iniciar a conversa ao vivo**: confira se você entrou na sua conta do ChatGPT ou se a chave da OpenAI está correta e tente novamente.
- **A conversa demorou demais para começar** ou a IA na sua Machine **não está respondendo**: tente novamente em um minuto.
- **A conversa ao vivo perdeu a conexão**: comece de novo. O que foi dito continua no chat.
- Se ela disser que não entendeu o que você falou, confira o microfone ou digite no chat.
