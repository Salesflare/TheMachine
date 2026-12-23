---
title: Conversar ao vivo
area: cards
summary: Uma conversa por voz com The Machine sobre uma tarefa, usando a voz da OpenAI. Ela funciona no chat da tarefa e só envia um rascunho depois que você confirma.
covers: talk-live
code: talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 78ab1884e9dba467
---
## Comece uma conversa

No chat de uma tarefa, toque na onda ao lado do microfone e permita o acesso ao microfone, se solicitado. Quando a barra mostrar **Ao vivo**, fale como se estivesse em uma ligação. The Machine responde em voz alta. Fale por cima para interromper.

Ela conhece esta tarefa: as mensagens, o rascunho e o chat. Também pode consultar suas outras tarefas. Diga “marque como feito”, “adie até amanhã às 9” ou “não precisa” para que ela faça isso. Diga “não, não isso” logo depois para desfazer. Os horários seguem o fuso horário do seu [Horário de trabalho](work-hours.md).

Ela ouve no idioma do app e nos idiomas listados pelo navegador. Tosse, ruído e outros idiomas não recebem resposta nem aparecem na transcrição.

A barra tem as opções **Silenciar** e **Encerrar**. Diga tchau para encerrar a conversa automaticamente. Cada conversa dura até 10 minutos, com uma contagem regressiva no último minuto. Comece de novo para continuar.

## Converse sobre todas as suas tarefas

Toque em **Conversar** na barra lateral, ou no menu, no celular. The Machine diz quantas tarefas estão pendentes e percorre uma por uma as tarefas em **Para você**, na ordem em que aparecem na sua lista. Ela avisa quando uma tarefa marcada como **Preparando…** estiver pronta.

A conversa tem uma página própria: a tarefa em andamento fica no topo, com o rascunho e a opção **Abrir o chat**.

Peça para ela ler um rascunho, alterá-lo, adiá-lo, marcá-lo como feito ou passar para a próxima tarefa. O que você disser sobre uma tarefa vai para o chat dela. The Machine menciona novas tarefas quando há uma pausa. Diga “adicione uma tarefa para...” para incluir uma sem perder seu lugar.

Ao limpar spam ou newsletters, ela resume cada e-mail em poucas palavras e pergunta o que fazer. Responda como responderia a uma pessoa: “todo spam”, “mantenha o segundo” ou “pule” para deixar como está. Ela repete suas escolhas e só as salva depois de um sim claro, por exemplo, ao tocar em **Salvar escolhas**. Nada muda antes disso.

Se uma etapa não puder ser feita por voz, como Manter ou Cancelar em assinaturas, fazer login ou copiar um rascunho, ela avisa que você precisa usar a tela e segue em frente. Ainda é possível marcar tarefas como feitas ou adiá-las.

Pergunte sobre uma pessoa, organização, projeto, reunião ou promessa para que ela pesquise e mostre as informações. Ela pode ler o que veio antes e depois de uma mensagem ou listar mensagens por remetente e horário. Também pode descartar, renomear ou reabrir tarefas, inclusive as que estão em **Feito / descartado**. Para qualquer outra coisa, ela encaminha a pergunta para o chat de uma nova tarefa e informa a resposta.

Ela se lembra das conversas anteriores com você. Pergunte “o que decidi sobre o encontro fora do escritório?” e ela diz o que você decidiu e quando. Só a opção Conversar na barra lateral faz isso.

Enquanto isso, você pode usar outras páginas: a barra fica na parte de baixo e **Conversar** leva você de volta. Essa conversa dura até 30 minutos. Ela continua em segundo plano em computadores e no Android. No iPhone, para quando o app sai da tela.

Atualizar ou fechar a página encerra a conversa. Se ela ainda estiver aberta em outro dispositivo, escolha **Encerrar e começar aqui**.

## No relógio

Em um relógio Wear OS pareado, **Conversar** na tela principal, o bloco **Conversar** ou o botão de assistente pressionado por alguns segundos no relógio (depois das [respostas instantâneas](wear-os.md#instant-answers)) inicia a conversa completa da barra lateral. Ela percorre **Para você** uma tarefa por vez e lida com rascunhos, pesquisas, conversas anteriores, “fazer” e “relatar um bug”. Ao abrir uma tarefa no relógio, também aparece a opção **Conversar** para falar apenas sobre ela.

O áudio usa o microfone e o alto-falante do relógio ou, se estiverem conectados, fones Bluetooth. A sessão ao vivo acontece no app do celular pareado. Se o celular não estiver conectado, o relógio mostra **Celular não conectado** e não inicia a conversa.

Conversar no relógio não conta como visualizar um rascunho na tela. Para ler um rascunho, abra-o no celular ou computador.

O envio segue exatamente as mesmas regras: os rascunhos são lidos na íntegra, incluindo todos os destinatários em Cc e Bcc, o assunto, os arquivos e o texto; é necessário confirmar com um sim claro; a contagem regressiva de **Desfazer** aparece na tela do relógio e pode ser acompanhada por voz; e rascunhos longos demais ficam aguardando na tela. O relógio mostra **Ao vivo**, a tarefa atual, **Silenciar**, **Encerrar** e a contagem regressiva do último minuto. A conversa continua com a tela apagada e termina quando você diz tchau. Consulte o [App da The Machine para Wear OS](wear-os.md).

## Peça o que precisa e confirme antes de enviar

Peça algo, como “escreva uma resposta dizendo que quinta-feira funciona”, e The Machine envia o pedido ao chat da tarefa como se você tivesse digitado. O chat segue as regras de sempre.

O chat também pode pesquisar informações, como o horário de funcionamento de uma loja. Ele mostra que está trabalhando, e você pode continuar conversando. Quando a resposta estiver pronta, The Machine conta o resultado e onde encontrou a informação.

Para enviar um rascunho, diga isso. The Machine lê o rascunho em voz alta (para quem vai, incluindo todos os destinatários em Cc e Bcc, o assunto, os arquivos e o texto) e pergunta algo como “Envio esta resposta por e-mail para Sam?”. Você pode deixar o celular no bolso. Diga um sim claro, como “sim, pode enviar”, para enviar o rascunho.

- Ela envia exatamente o rascunho que leu. Se deixar de fora uma pessoa, um destinatário em Cc ou Bcc, um arquivo, um valor, um “não” ou o destino de um link, nada é enviado e ela diz o que faltou. Se algo ficar de fora duas vezes, o rascunho aguarda você na tela. Se o rascunho mudar, ela lê e pede confirmação novamente.
- Se um rascunho for longo demais para ler em voz alta (mais de 4.000 caracteres ou mais de 20 pessoas), ele aguarda você na tela. Uma pergunta que você não responder em até 3 minutos expira.
- Sem um sim claro, nada é enviado.
- Um rascunho que você já viu ou ouviu não é lido novamente. Ela apenas pergunta algo como “Envio para Pat?”.
- O mesmo vale para outras etapas de uma tarefa, como adicionar eventos, convidar pessoas e enviar um formulário. A conversa diz o que vai acontecer, e um único sim pode confirmar várias ações.
- “O que eu enviei?” faz com que ela leia a mensagem enviada.
- Algumas ações ainda exigem a tela, como fazer login ou encaminhar algo para um colega de equipe. A conversa avisa antes, e o botão fica no cartão da tarefa.
- Diga “envie todos os que estão prontos” para que ela diga os nomes de todos em uma só pergunta. Um sim envia todos.
- Depois que você confirma, a conversa mostra **Desfazer** com uma contagem regressiva. Toque na opção ou diga “desfazer” ou “espere”.
- Depois do envio, a conversa diz “Enviado.” e a tarefa mostra **Enviado para** aquela pessoa, com o horário. Se o envio falhar, ela explica o motivo. Pergunte “foi enviado?” a qualquer momento: ela confere, sem adivinhar.

Tocar em **Aprovar** também funciona.

Diga “faça” para iniciar The Machine na tarefa, como ao tocar em **Fazer**. Diga “relatar um bug” para enviar um relatório de bug, como ao tocar em **Relatar um bug** na Ajuda.

## Escolha uma voz

Em **Configurações**, **Geral**, na opção **Entrada por voz**, escolha uma **Voz** e toque em reproduzir para ouvi-la. **Cedar** é a voz padrão. A voz Cove do ChatGPT não está disponível.

## Um registro no chat

Tudo o que é dito aparece no chat da tarefa, sob a linha **Conversa ao vivo**, para você consultar depois.

**Pratique por voz** em um briefing de reunião (uma prévia inicial, desativada por padrão) é uma exceção: ela simula a outra pessoa para você praticar, não guarda nada e não pode pesquisar informações nem enviar ([Calendário](calendar.md)).

## O que você precisa

Conversar ao vivo usa a voz da OpenAI, então sua Machine precisa de uma destas opções:

- Um login do ChatGPT: incluído nos planos que oferecem esse recurso.
- Uma chave de API da OpenAI: a OpenAI cobra por minuto, e a barra informa isso. Se você tiver as duas opções, sua Machine usa a chave.

**Configurações**, **Geral** e **Entrada por voz** mostram se Conversar ao vivo está pronta. Sem a OpenAI, a onda não aparece. O áudio vai diretamente do navegador para a OpenAI.

## Se não funcionar

- **O microfone está bloqueado**: permita o acesso ao microfone deste site nas configurações do navegador.
- **O microfone está desativado para The Machine**: no app para computador, ative-o nas configurações do computador. No Mac: Ajustes do Sistema, Privacidade e Segurança, Microfone.
- **Não foi possível iniciar o microfone**: outro app pode estar usando o microfone. Feche esse app e tente novamente.
- **Não foi possível iniciar a conversa ao vivo**: confira seu login do ChatGPT ou sua chave da OpenAI e tente novamente.
- **A conversa demorou demais para começar** ou a IA na sua Machine **não está respondendo**: tente novamente em um minuto.
- **A conversa ao vivo perdeu a conexão**: comece de novo. O que foi dito continua no chat.
- Se ela disser que não entendeu o que você falou, confira o microfone ou digite no chat.
