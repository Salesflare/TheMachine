---
title: Falar ao vivo
area: cards
summary: Converse por voz com a The Machine sobre uma tarefa usando a voz da OpenAI. A conversa acontece no chat da tarefa, e um rascunho só é enviado depois que você confirma.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, machine/voice/codex_voice.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: c879fb8c2c9be8b5
---
## Começar uma conversa

No chat de uma tarefa, toque na onda ao lado do microfone e permita o acesso ao microfone, se solicitado. Quando o microfone e **×** aparecerem ao lado da caixa de mensagem, fale como em uma ligação. A The Machine responde em voz alta. Fale por cima dela para interrompê-la.

Ela conhece esta tarefa: as mensagens, o rascunho e o chat. Também pode consultar suas outras tarefas. Diga “marque como feito”, “adie até amanhã às 9” ou “não precisa” e ela faz isso. Diga “não, não era isso” logo depois para desfazer. “Amanhã” significa o dia seguinte, mesmo que seja fim de semana, e ela informa em que dia a tarefa volta. Os horários seguem o fuso horário do seu [Horário de trabalho](work-hours.md).

A The Machine entende o idioma do app, os idiomas listados no navegador e os idiomas em que você escreve suas mensagens, até três no máximo. Em uma Machine hospedada com a voz mais recente, ela fala um único idioma: o definido em Entrada por voz ou, se não houver, o do app. Peça outro idioma e ela muda. Tosse, ruído e outros idiomas não recebem resposta nem aparecem na transcrição.

Enquanto ela pesquisa, um pequeno indicador abaixo do robô mostra o que está fazendo, como “Pesquisando suas mensagens”. Ele desaparece quando a resposta chega. O mesmo indicador avisa quando ela está se conectando, aguardando seu sim ou quando o tempo está quase acabando.

O robô também mostra isso. Ele escuta enquanto você fala, fala quando a The Machine responde e lê ou pensa enquanto pesquisa algo. Ele faz sinal de positivo quando ouve seu sim, segura uma chave inglesa enquanto trabalha em uma tarefa que você pediu e mostra um sinal de confirmação quando termina. Ele fica parado se o dispositivo pedir menos movimento.

Ao lado da caixa de mensagem, o microfone silencia o áudio e **×** encerra a conversa. Se você encerrar enquanto ela ainda estiver pesquisando algo com seu plano do ChatGPT, a resposta aparecerá por escrito no chat. Diga tchau para encerrar automaticamente. A conversa dura até 10 minutos, com uma contagem regressiva no último minuto. Comece outra para continuar.

## Conversar sobre todas as suas tarefas

Abra [Chat](main-chat.md#talk-with-it) no menu e toque na onda na caixa de mensagem. A The Machine diz quantas tarefas estão pendentes e percorre as de **Para você** uma por uma, na ordem em que aparecem na lista. Ela avisa quando uma tarefa marcada como **Preparando…** está pronta.

Tudo o que vocês dizem aparece no **Chat** e fica lá. A tarefa atual aparece em um cartão com o rascunho dela.

Peça para ela ler um rascunho, alterá-lo, adiá-lo, marcá-lo como feito ou passar para a próxima tarefa. O chat da própria tarefa só registra que vocês conversaram sobre ela. Ela menciona novas tarefas quando há uma pausa. Diga “adicione uma tarefa...” para incluir uma sem perder onde estava.

Ao limpar spam ou newsletters, ela resume cada e-mail em poucas palavras e pergunta o que deve fazer. Responda como faria com uma pessoa: “marque tudo como spam”, “mantenha o segundo” ou “pule” para deixar como está. Ela repete suas escolhas e só as salva depois de receber um sim claro, por exemplo, ao tocar em **Salvar escolhas**. Nada na tarefa muda antes disso.

Se uma etapa não puder ser feita por voz, como **Manter** ou **Cancelar** em assinaturas, uma entrada na conta ou um rascunho para copiar, ela avisa que é preciso fazer isso na tela e continua. Ainda dá para marcar tarefas como feitas ou adiá-las.

Pergunte sobre uma pessoa, organização, projeto, reunião ou promessa, e ela pesquisa e mostra o resultado. Ela pode ler o que veio imediatamente antes ou depois de uma mensagem, ou listar mensagens por remetente e horário. Também pode descartar, renomear ou reabrir tarefas, inclusive as que estão em **Feito / descartado**. Para qualquer outra coisa, ela encaminha a pergunta para o chat de uma nova tarefa e informa a resposta.

Quando a resposta for sobre uma das suas tarefas, essa tarefa será aberta. Você pode mudar de idioma a qualquer momento usando uma frase completa.

Ela se lembra das conversas anteriores. Pergunte “o que decidi sobre o encontro fora do escritório?” e ela conta o que você decidiu e quando disse isso. Só a conversa por voz no **Chat** faz isso.

Enquanto isso, você pode abrir outras páginas: a barra continua na parte inferior, e **Chat** leva você de volta. Esta conversa dura até 30 minutos. Ela continua em segundo plano em computadores e no Android. No iPhone, para quando o app sai da tela.

Recarregar ou fechar a página encerra a Conversa. Se ela ainda estiver aberta em outro dispositivo, escolha **Encerrar e começar aqui**.

## No relógio

Em um relógio Wear OS pareado, **Falar** na tela principal, o bloco **Falar** ou o botão do assistente do relógio, mantido pressionado (depois das [respostas instantâneas](wear-os.md#instant-answers)), inicia a mesma conversa: ela percorre as tarefas de **Para você** uma por uma e cuida de rascunhos, pesquisas, conversas anteriores, pedidos para “fazer” algo e para “relatar um bug”. Ao abrir qualquer tarefa no relógio, também aparece a opção **Falar** para conversar apenas sobre ela.

O áudio usa o microfone e o alto-falante do relógio ou, quando conectados, fones Bluetooth. A sessão ao vivo funciona pelo app do celular pareado. Se o celular não estiver conectado, o relógio mostra **Celular não conectado** e não inicia a conversa.

Conversar pelo relógio não conta como visualizar um rascunho na tela. Para ler um rascunho, abra-o no celular ou no computador.

O envio segue exatamente as mesmas regras: os rascunhos são lidos na íntegra, incluindo todos os campos Cc e Bcc, o assunto, os arquivos e o texto. É preciso dar um sim claro. A contagem regressiva de **Desfazer** aparece na tela do relógio e também é anunciada por voz. Rascunhos longos demais ficam esperando na tela. O relógio mostra **Ao vivo**, a tarefa atual, **Silenciar**, **Encerrar** e a contagem regressiva do último minuto. A conversa continua com a tela apagada e termina quando você se despede. Consulte [App de relógio para Wear OS](wear-os.md).

## Peça algo e confirme antes de enviar

Peça algo, como “escreva uma resposta dizendo que quinta-feira funciona”, e a The Machine envia o pedido ao chat da tarefa como se você tivesse digitado. O chat segue as regras de sempre.

O chat também pode pesquisar informações, como o horário de funcionamento de uma loja. Ele mostra que está trabalhando, e você pode continuar falando. Quando a resposta estiver pronta, a The Machine informa o resultado e onde o encontrou.

Para enviar um rascunho, diga isso. A The Machine lê o conteúdo em voz alta, incluindo os destinatários, todos os campos Cc e Bcc, o assunto, os arquivos e o texto. Em seguida, pergunta algo como “Quer enviar esta resposta por e-mail para Sam?”. Você pode deixar o celular no bolso. Dê um sim claro, como “sim, envie”, e o rascunho será enviado.

- Ela envia exatamente o rascunho que leu. Se deixar de fora uma pessoa, alguém em Cc ou Bcc, um arquivo, um valor, um “não” ou o destino de um link, nada é enviado, e ela diz o que faltou. Se isso acontecer duas vezes, o rascunho fica esperando na tela. Se o rascunho mudar, ela o lê e pergunta novamente.
- Rascunhos longos demais para ler em voz alta, com mais de 4.000 caracteres ou mais de 20 pessoas, ficam esperando na tela. Uma pergunta que você não responder em até 3 minutos expira.
- Sem um sim claro, nada é enviado. O sim precisa responder à pergunta sobre o envio, o evento ou a issue. Dizer sim a “Quer que eu leia de novo?” não faz nada.
- Um rascunho que você já viu ou ouviu não é lido novamente. Ela só pergunta algo como “Quer enviar para Pat?”.
- O mesmo vale para outras etapas de uma tarefa: adicionar eventos, convidar pessoas e alterar uma issue do Linear. A Conversa informa o que vai acontecer, e um único sim pode confirmar várias ações.
- Pergunte “o que eu enviei?” para ouvir a mensagem enviada.
- Estas ações precisam ser feitas na tela: a última etapa em um site, como enviar um formulário, fazer uma reserva, pagar ou aceitar os termos; entrar em uma conta; ou encaminhar algo para um colega de equipe. A Conversa avisa, e o botão aparece no cartão da tarefa. Pergunte o motivo para saber mais.
- Convidar pessoas com uma nota mais longa ou adicionar mais de seis eventos de uma vez exige conferir tudo na tela antes. Depois, basta um sim.
- Eventos e issues podem ser confirmados por voz com a voz mais recente. Um evento em um local com fuso horário próprio fica esperando na tela. Os demais são informados no seu horário.
- Para um evento ou uma issue, ela faz uma pergunta curta: o quê, quando e quem. Diga sim assim que souber do que se trata, com suas próprias palavras. Se algo ainda não tiver sido mencionado, como uma segunda pessoa convidada, ela pergunta só sobre isso. “Sim, mas até uma” altera isso primeiro. Se ela não entender um sim duas vezes, informa qual botão tocar e abre essa tela.
- Diga “envie todos os que estão prontos” e ela menciona todos em uma única pergunta. Um sim envia todos.
- Depois de um sim, a Conversa mostra **Desfazer** com uma contagem regressiva. Toque nele ou diga “desfaça”, “espere” ou “não envie, por favor”. Se houver dúvida, ela cancela o envio. Quando tiver certeza, ela diz “Cancelado” ou avisa que já era tarde demais.
- Se a ligação terminar antes que a Conversa saiba se algo foi enviado, ela avisa. A tarefa mostra o que aconteceu.
- Depois do envio, a Conversa diz “Enviado.”, e a tarefa mostra **Enviado para** aquela pessoa e o horário. Se o envio falhar, a Conversa explica o motivo. Pergunte “foi enviado?” quando quiser: ela verifica, sem adivinhar.

Você também pode tocar em **Aprovar**.

Diga “faça” para iniciar a The Machine na tarefa, como ao tocar em **Fazer**. Diga “relate um bug” para enviar um relatório de bug, como ao tocar em **Relatar um bug** na Ajuda.

## Escolher uma voz

Em **Configurações**, **Geral**, na opção **Entrada por voz**, escolha uma **Voz** e toque em reproduzir para ouvi-la. **Cedar** é a voz padrão. As vozes do próprio ChatGPT, como Cove, só estão disponíveis quando você [conversa com seu plano do ChatGPT](talk-live.md#talk-on-your-chatgpt-plan).

## Um registro no chat

Tudo o que for dito aparece no chat da tarefa, abaixo de uma linha **Conversa ao vivo**, para você consultar depois.

## O que você precisa

Em uma Machine hospedada por nós, a Conversa ao vivo funciona com qualquer IA, e você tem 60 minutos por mês incluídos.

- Na primeira vez, ela pergunta se pode enviar sua voz para o Microsoft Azure.
- Em **Configurações**, **Geral**, **Entrada por voz**, você vê quantos minutos restam. A Conversa avisa quando restarem 10.
- Os minutos são renovados no dia 1. Até lá, você ainda pode usar o microfone em um chat.
- Se você tiver sua própria chave de API da OpenAI, quando os minutos acabarem a Conversa continua usando sua chave. A OpenAI cobra por minuto, e a barra informa isso.

No seu próprio computador, sua Machine precisa de uma destas opções:

- Uma conta do ChatGPT: incluída nos planos que oferecem esse recurso.
- Uma chave de API da OpenAI: a OpenAI cobra por minuto, e a barra informa isso. Se tiver as duas opções, sua Machine usa a chave.

Em **Configurações**, **Geral**, **Entrada por voz**, você vê se a Conversa ao vivo está pronta. Sem a OpenAI, a onda não aparece. Depois de reiniciar ou entrar novamente, ela pode levar um ou dois minutos para voltar. O áudio vai diretamente do navegador para a OpenAI ou, durante os minutos incluídos, para o Microsoft Azure.

## Conversar com seu plano do ChatGPT

No seu próprio computador, a voz em [Chat](main-chat.md#talk-with-it) pode funcionar com seu plano pago do ChatGPT, pelo Codex da OpenAI, sem cobrança por minuto.

1. Toque na onda. Na primeira vez, toque em **Baixar** (cerca de 100 MB).
2. Toque em **Começar a falar** ou em **Abrir o ChatGPT** se você ainda não tiver entrado no Codex por lá.

Ela usa a voz que você escolheu no ChatGPT, como Cove. Para mudar, abra o ChatGPT e acesse as configurações, na opção Voz. A próxima conversa usará essa voz. A resposta demora alguns segundos a mais do que com uma chave da OpenAI. Quando o plano não tiver mais minutos para conversar, ela avisa, e você ainda pode digitar.

## Conversar no app Claude

Só usa Claude? Converse no app Claude com a The Machine conectada: veja [Converse com ela no app Claude](ai-connections.md#talk-to-it-in-the-claude-app).

## Quando não funciona

- **O microfone está bloqueado**: permita o acesso ao microfone para este site nas configurações do navegador.
- **O microfone está desativado para a The Machine**: no app para computador, ative-o nas configurações do computador. No Mac: Ajustes do Sistema, Privacidade e Segurança, Microfone.
- **Não foi possível iniciar o microfone**: outro app pode estar usando o microfone. Feche esse app e tente novamente.
- **A conversa ao vivo não conseguiu começar**: confira seu login no ChatGPT ou sua chave da OpenAI e tente novamente.
- **A conversa demorou demais para começar** ou a IA da sua Machine **não está respondendo**: tente novamente em um minuto.
- **A conversa terminou sozinha**: o serviço de voz encerrou a ligação, o que às vezes acontece com palavras inofensivas. Normalmente, a Conversa continua depois de um instante, na mesma tarefa, e o rascunho que ela estava lendo fica na tela, aguardando o envio. Se não puder continuar, você ouvirá dois tons curtos, e a Conversa dirá se algo ainda será enviado. Comece outra conversa para continuar.
- **Conversar exige um plano pago do ChatGPT**: a OpenAI não oferece essa voz no plano grátis. Você ainda pode digitar.
- **A conversa pelo Codex não está funcionando no momento**: a OpenAI pode ter mudado alguma coisa. Você ainda pode continuar digitando, e uma atualização da The Machine pode fazer a conversa voltar a funcionar.
- **A conversa ao vivo perdeu a conexão**: comece outra. O que foi dito continua no chat.
- Se ela disser que não entendeu o que você falou, confira o microfone ou digite no chat.
