---
title: Conversa ao vivo
area: cards
summary: Uma conversa por voz com a The Machine sobre uma tarefa, usando a voz da OpenAI. Ela acontece no chat da tarefa e só envia um rascunho depois que você confirma.
covers: talk-live
code: talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 73673ff2f439578c
---
## Iniciar uma conversa

No chat de uma tarefa, toque na onda ao lado do microfone e permita o acesso ao microfone, se solicitado. Quando a barra mostrar **Ao vivo**, fale como em uma ligação. A The Machine responde em voz alta. Fale por cima dela para interromper.

Ela conhece esta tarefa: as mensagens, o rascunho e o chat dela. Também pode consultar suas outras tarefas. Diga “marque como feita”, “adie até amanhã às 9” ou “não precisa”, e ela fará isso. Diga “não, não era isso” logo depois para desfazer. Os horários seguem o fuso horário do seu [Horário de trabalho](work-hours.md).

Ela escuta no idioma do app e nos idiomas listados pelo navegador. Tosse, ruído e outros idiomas não recebem resposta nem aparecem na transcrição.

A barra tem **Silenciar** e **Encerrar**. Diga tchau para encerrar a conversa. Cada conversa dura até 10 minutos, com uma contagem regressiva no último minuto. Comece de novo para continuar.

## Converse sobre todas as suas tarefas

Toque em **Conversar** na barra lateral (ou no menu, no celular). A The Machine informa quantas tarefas estão esperando e percorre uma a uma as tarefas em **Para você**, na ordem em que aparecem na lista. Ela avisa quando uma tarefa marcada como **Preparando…** fica pronta.

A conversa tem uma página própria: a tarefa em andamento fica no topo, junto com o rascunho e a opção **Abrir o chat**.

Peça para ela ler um rascunho, alterá-lo, adiá-lo, marcá-lo como feito ou passar para a próxima tarefa. O que você disser sobre uma tarefa vai para o chat dela. A The Machine menciona novas tarefas quando há uma pausa. Diga “adicione uma tarefa para...” para incluir uma sem perder seu lugar.

Ao organizar spam ou newsletters, ela descreve cada e-mail em poucas palavras e pergunta o que fazer. Responda como faria com uma pessoa: “marque tudo como spam”, “mantenha o segundo” ou “pule” para deixar como está. Ela repete suas escolhas e só as salva depois de um sim claro, como **Salvar escolhas**. Nada muda antes disso.

Se uma etapa não puder ser feita por voz, como Manter ou Cancelar em assinaturas, fazer login ou copiar um rascunho, ela avisa que você precisa usar a tela e passa para a próxima. Marcar como feito e adiar continuam funcionando.

Pergunte sobre uma pessoa, organização, projeto, reunião ou promessa. Ela faz uma busca e mostra o resultado. Também pode ler o que veio antes e depois de uma mensagem ou listar mensagens por remetente e horário. Além disso, pode descartar, renomear ou reabrir tarefas, inclusive as que estão em **Feito / descartado**. Para qualquer outra coisa, ela encaminha a pergunta para o chat de uma nova tarefa e conta a resposta.

Ela se lembra das conversas anteriores com você. Pergunte “o que decidi sobre o encontro da equipe fora do escritório?” e ela conta, incluindo quando você disse isso. Só a opção Conversar na barra lateral faz isso.

Enquanto isso, você pode usar outras páginas: a barra continua na parte inferior, e **Conversar** leva você de volta. Essa conversa dura até 30 minutos. Ela continua em segundo plano em computadores e Android. No iPhone, para quando o app sai da tela.

## No relógio

Em um relógio Wear OS pareado, **Conversar** na tela principal, o bloco **Conversar** ou o botão do assistente do relógio, pressionado por alguns instantes (depois das [respostas instantâneas](wear-os.md#instant-answers)), inicia a conversa completa da barra lateral. Ela percorre **Para você** tarefa por tarefa e lida com rascunhos, buscas, conversas anteriores, “fazer” e “relatar um bug”. Ao abrir qualquer tarefa no relógio, você também pode escolher **Conversar** para falar apenas sobre ela.

O áudio usa o microfone e o alto-falante do relógio ou, se houver, fones Bluetooth conectados. A sessão ao vivo é executada no app do celular pareado. Se o celular não estiver conectado, o relógio mostra **Celular desconectado** e não inicia a conversa.

Conversar no relógio não conta como visualizar um rascunho na tela. Para ler um rascunho, abra-o no celular ou computador.

O envio segue exatamente as mesmas regras: os rascunhos são lidos na íntegra, incluindo cada Cc, Bcc, assunto, arquivo e texto. É preciso dar um sim claro. **Desfazer** aparece com uma contagem regressiva na tela do relógio e também pode ser acionado por voz. Rascunhos longos demais ficam aguardando na tela. O relógio mostra **Ao vivo**, a tarefa atual, **Silenciar**, **Encerrar** e a contagem regressiva do último minuto. A conversa continua com a tela desligada e termina quando você se despede. Consulte [App para relógios Wear OS](wear-os.md).

## Peça algo e confirme antes de enviar

Peça algo, como “escreva uma resposta dizendo que quinta-feira funciona”, e a The Machine envia o pedido para o chat da tarefa, como se você tivesse digitado. O chat segue as regras de sempre.

O chat também pode pesquisar informações, como o horário de funcionamento de uma loja. Ele mostra que está trabalhando, e você pode continuar conversando. Quando a resposta estiver pronta, a The Machine conta para você e diz onde a encontrou.

Para enviar um rascunho, peça o envio. A The Machine lê o conteúdo em voz alta (destinatário, cada Cc e Bcc, assunto, arquivos e texto) e pergunta algo como “Quer enviar esta resposta por e-mail para Sam?”. Você pode estar com o celular no bolso. Diga um sim claro, como “sim, pode enviar”, e o rascunho será enviado.

- Ela envia exatamente o rascunho que leu. Se algum destinatário, Cc ou Bcc, arquivo, valor, “não” ou destino de um link tiver ficado de fora, nada será enviado, e ela dirá o que faltou. Se isso acontecer duas vezes, o rascunho ficará aguardando na tela. Se o rascunho mudar, ela o lê e pergunta novamente.
- Rascunhos longos demais para ler em voz alta (mais de 4.000 caracteres ou mais de 20 pessoas) ficam aguardando na tela. Se você não responder a uma pergunta em até 3 minutos, ela expira.
- Sem um sim claro, nada é enviado.
- Se você já viu ou ouviu um rascunho, ele não será lido novamente. A The Machine apenas pergunta algo como “Quer enviar para Pat?”.
- Diga “envie todos os que estão prontos” e ela menciona todos em uma pergunta. Um sim envia todos.
- Depois do sim, a conversa mostra **Desfazer** com uma contagem regressiva. Toque na opção ou diga “desfazer” ou “espera”.
- Depois do envio, a conversa diz “Enviado.” e a tarefa mostra **Enviado para** aquela pessoa, com o horário. Se algo der errado, a conversa explica o motivo. Pergunte “foi enviado?” quando quiser: ela verifica, nunca adivinha.

Você também pode tocar em **Aprovar**.

Diga “faça” para iniciar a The Machine na tarefa, como com **Fazer**. Diga “relatar um bug” para enviar um relatório de bug, como em **Relatar um bug** na Ajuda.

## Escolher uma voz

Em **Configurações**, em **Geral**, abra **Entrada por voz**, escolha uma **Voz** e toque em reproduzir para ouvi-la. **Cedar** é a voz padrão. A voz Cove do ChatGPT não está disponível.

## Um registro no chat

Tudo o que for dito aparece no chat da tarefa, abaixo de uma linha **Conversa ao vivo**, para você consultar depois.

A opção **Pratique por voz** em um briefing de reunião (uma prévia antecipada, desativada por padrão) é uma exceção: ela simula uma conversa com outra pessoa, não guarda nada e não pode pesquisar nem enviar ([Calendário](calendar.md)).

## O que você precisa

A conversa ao vivo usa a voz da OpenAI. Por isso, sua Machine precisa de uma destas opções:

- Login no ChatGPT: incluído nos planos que oferecem esse recurso.
- Chave de API da OpenAI: a OpenAI cobra por minuto, e a barra informa isso. Se você tiver as duas opções, sua Machine usa a chave.

Em **Configurações**, **Geral**, **Entrada por voz** mostra se a conversa ao vivo está pronta. Sem a OpenAI, a onda não aparece. O áudio vai do navegador diretamente para a OpenAI.

## Quando não funciona

- **O microfone está bloqueado**: permita o uso do microfone para este site nas configurações do navegador.
- **O microfone está desativado para a The Machine**: no app para computador, ative-o nas configurações do computador. No Mac: Ajustes do Sistema, Privacidade e Segurança, Microfone.
- **Não foi possível iniciar o microfone**: outro app pode estar usando o microfone. Feche esse app e tente novamente.
- **Não foi possível iniciar a conversa ao vivo**: confira seu login no ChatGPT ou sua chave da OpenAI e tente novamente.
- **A conversa demorou demais para começar** ou a IA na sua Machine **não está respondendo**: tente novamente em um minuto.
- **A conversa ao vivo perdeu a conexão**: comece de novo. O que foi dito continua no chat.
- Se ela disser que não entendeu o que você falou, confira o microfone ou digite no chat.
