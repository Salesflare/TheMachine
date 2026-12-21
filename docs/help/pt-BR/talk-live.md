---
title: Conversa ao vivo
area: cards
summary: Converse por voz com a The Machine sobre uma tarefa usando a voz da OpenAI. A conversa acontece no chat da tarefa, e um rascunho só é enviado depois que você confirma.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: b71a90ec653e27e0
---
## Começar uma conversa

No chat de uma tarefa, toque na onda ao lado do microfone e permita o acesso ao microfone, se solicitado. Quando a barra mostrar **Ao vivo**, fale como se estivesse em uma ligação. A The Machine responde em voz alta. Fale por cima dela para interromper.

Ela conhece esta tarefa: as mensagens, o rascunho e o chat. Também pode consultar suas outras tarefas. Diga "marque como feito", "adie até amanhã às 9" ou "não precisa" para que ela faça isso. Diga "não, não era isso" logo depois para desfazer. Os horários seguem o fuso horário do seu [Horário de trabalho](work-hours.md).

Ela escuta no idioma do app e nos idiomas listados pelo navegador. Tosse, ruídos e outros idiomas não recebem resposta e não aparecem na transcrição.

A barra tem **Silenciar** e **Encerrar**. Diga tchau para encerrar a conversa automaticamente. Cada conversa dura até 10 minutos, com uma contagem regressiva no último minuto. Comece de novo para continuar.

## Conversar sobre todas as suas tarefas

Toque em **Conversar** na barra lateral, ou no menu do celular. A The Machine diz quantas tarefas estão aguardando e percorre, uma por uma, as tarefas em **Para você**, na ordem em que aparecem na lista. Ela avisa quando uma tarefa marcada como **Preparando…** fica pronta.

O recurso Conversar tem uma página própria. A tarefa aberta aparece no topo, com o rascunho e a opção **Abrir o chat**.

Peça para ela ler um rascunho, alterá-lo, adiá-lo, marcá-lo como feito ou ir para a próxima tarefa. O que você disser sobre uma tarefa vai para o chat dela. A The Machine menciona as novas tarefas quando houver uma pausa. Diga "adicione uma tarefa para..." para criar uma sem perder seu lugar.

Ao limpar spam ou newsletters, ela resume cada e-mail em poucas palavras e pergunta o que fazer. Responda como responderia a uma pessoa: "marque todos como spam", "mantenha o segundo" ou "pule" para deixá-lo de lado. Ela repete suas escolhas e só as salva depois de uma confirmação clara, como **Salvar escolhas**. Nada muda antes disso.

Se uma etapa não puder ser feita por voz, como escolher Manter ou Cancelar em assinaturas, fazer login ou copiar um rascunho, ela diz que você precisa fazer isso na tela e passa para a próxima. Marcar como feito e adiar continuam funcionando.

Pergunte sobre uma pessoa, organização, projeto, reunião ou promessa, e ela pesquisa e mostra as informações. Ela pode ler o que veio antes e depois de uma mensagem, ou listar mensagens por remetente e data. Também pode descartar, renomear ou reabrir tarefas, inclusive as que estão em **Feito / descartado**. Para qualquer outra coisa, ela encaminha a pergunta para o chat de uma nova tarefa e conta a resposta.

Ela se lembra das conversas anteriores com você. Pergunte "o que decidi sobre o encontro da equipe?" para saber a resposta e quando você disse isso. Só o recurso Conversar na barra lateral faz isso.

Enquanto isso, você pode usar outras páginas. A barra continua na parte inferior, e **Conversar** leva você de volta. Essa conversa dura até 30 minutos. Ela continua em segundo plano em computadores e Android. No iPhone, para quando o app sai da tela.

## No relógio

Em um relógio Wear OS pareado, **Conversar** na tela principal, o bloco **Conversar** ou o botão do assistente do relógio, pressionado por alguns segundos, inicia o recurso Conversar completo da barra lateral, depois das [respostas instantâneas](wear-os.md#instant-answers). Ele percorre **Para você** tarefa por tarefa, lida com rascunhos, pesquisas, conversas anteriores, "fazer" e "relatar um bug". Ao abrir qualquer tarefa no relógio, você também pode tocar em **Conversar** para falar apenas sobre ela.

O áudio usa o microfone e o alto-falante do relógio, ou fones Bluetooth conectados, se houver. A sessão ao vivo funciona no app do celular pareado. Se o celular não estiver conectado, o relógio mostra **Celular não conectado** e não inicia a conversa.

Conversar no relógio não conta como visualizar um rascunho na tela. Para ler um rascunho, abra-o no celular ou computador.

O envio segue exatamente as mesmas regras: os rascunhos são lidos por completo, incluindo cada Cc, Bcc, assunto, arquivo e texto. É preciso confirmar claramente. **Desfazer** aparece com uma contagem regressiva na tela do relógio e também pode ser usado por voz. Rascunhos longos demais ficam aguardando na tela. O relógio mostra **Ao vivo**, a tarefa atual, **Silenciar**, **Encerrar** e a contagem regressiva do último minuto. A conversa continua com a tela desligada e termina quando você diz tchau. Consulte o [App da The Machine para relógios Wear OS](wear-os.md).

## Fazer pedidos e enviar com uma confirmação

Peça algo, como "escreva uma resposta dizendo que quinta-feira funciona", e a The Machine encaminha o pedido para o chat da tarefa como se você tivesse digitado. O chat segue as regras de sempre.

O chat também pode pesquisar informações, como o horário de funcionamento de uma loja. Ele mostra que está trabalhando, e você pode continuar conversando. Quando a resposta estiver pronta, a The Machine conta o que encontrou e onde.

Para enviar um rascunho, diga isso. A The Machine lê o rascunho em voz alta, incluindo os destinatários, cada Cc e Bcc, o assunto, os arquivos e o texto, e pergunta algo como "Enviar esta resposta por e-mail para Sam?". Você pode estar com o celular no bolso. Diga claramente que sim, como "sim, envie", para enviar o rascunho.

- Ela envia exatamente o rascunho que leu. Se deixar de fora uma pessoa, um Cc ou Bcc, um arquivo, um valor, um "não" ou o destino de um link, nada será enviado e ela dirá o que faltou. Se isso acontecer duas vezes, o rascunho ficará aguardando na tela. Se o rascunho mudar, ela o lê e pergunta de novo.
- Rascunhos longos demais para ler em voz alta, com mais de 4.000 caracteres ou mais de 20 pessoas, ficam aguardando na tela. Uma pergunta sem resposta expira após 3 minutos.
- Sem uma confirmação clara, nada é enviado.
- Um rascunho que você já viu ou ouviu não é lido de novo. Ela só pergunta algo como "Enviar para Pat?".
- Diga "envie todos os que estão prontos" para que ela mencione todos em uma só pergunta. Uma confirmação envia todos.
- Depois da confirmação, o recurso Conversar mostra **Desfazer** com uma contagem regressiva. Toque na opção ou diga "desfazer" ou "espere".
- Depois do envio, o recurso Conversar diz "Enviado" e a tarefa mostra **Enviado para** aquela pessoa, com o horário. Se o envio falhar, o recurso Conversar explica o motivo. Pergunte "foi enviado?" a qualquer momento. Ela verifica, sem adivinhar.

Você também pode tocar em **Aprovar**.

Diga "fazer" para iniciar a The Machine na tarefa, como em **Fazer**. Diga "relatar um bug" para enviar um relatório de bug, como em **Relatar um bug** na Ajuda.

## Escolher uma voz

Em **Configurações**, em **Geral**, abra **Entrada por voz**, escolha uma **Voz** e toque em reproduzir para ouvi-la. **Cedar** é a voz padrão. A voz Cove do ChatGPT não está disponível.

## Um registro no chat

Tudo o que for dito aparece no chat da tarefa, abaixo de uma linha **Conversa ao vivo**, para você consultar depois.

**Pratique por voz** em um resumo de reunião, uma prévia antecipada desativada por padrão, é uma exceção. Ela permite ensaiar com uma outra parte simulada, não guarda nada e não pode pesquisar nem enviar ([Calendário](calendar.md)).

## O que você precisa

O recurso Conversa ao vivo usa a voz da OpenAI, então sua Machine precisa de uma destas opções:

- Uma conta do ChatGPT: incluída nos planos que oferecem esse recurso.
- Uma chave de API da OpenAI: a OpenAI cobra por minuto, e a barra informa isso. Se você tiver as duas opções, sua Machine usa a chave.

Em **Configurações**, **Geral**, **Entrada por voz** mostra se o recurso Conversa ao vivo está pronto. Sem a OpenAI, a onda não aparece. O áudio vai do navegador diretamente para a OpenAI.

## Quando não funciona

- **O microfone está bloqueado**: permita o acesso ao microfone para este site nas configurações do navegador.
- **O microfone está desativado para a The Machine**: no app para computador, ative-o nas configurações do computador. Em um Mac: Ajustes do Sistema, Privacidade e Segurança, Microfone.
- **Não foi possível iniciar o microfone**: outro app pode estar usando-o. Feche esse app e tente de novo.
- **Não foi possível iniciar a conversa ao vivo**: confira se você entrou na sua conta do ChatGPT ou se a chave da OpenAI está correta e tente de novo.
- **A conversa demorou demais para começar** ou a IA da sua Machine **não está respondendo**: tente de novo em um minuto.
- **A conversa ao vivo perdeu a conexão**: comece de novo. O que foi dito continua no chat.
- Se ela disser que não entendeu o que você falou, confira o microfone ou digite no chat.
