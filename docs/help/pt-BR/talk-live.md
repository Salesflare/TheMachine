---
title: Converse ao vivo
area: cards
summary: Uma conversa por voz com The Machine sobre uma tarefa, usando a voz da OpenAI. Ela acontece no chat da tarefa e só envia um rascunho depois que você confirma.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 2a4d5d30276a673f
---
## Comece uma conversa

No chat de uma tarefa, toque na onda ao lado do microfone e permita o acesso ao microfone, se solicitado. Quando a barra mostrar **Ao vivo**, fale como se estivesse em uma ligação. The Machine responde em voz alta. Fale por cima para interrompê-la.

Ela conhece esta tarefa: as mensagens, o rascunho e o chat, e também pode consultar suas outras tarefas. Diga “marque como feito”, “adie até amanhã às 9h” ou “não precisa” para que ela faça isso. Diga “não, não era isso” logo em seguida para desfazer. Os horários seguem o fuso horário definido em [Horário de trabalho](work-hours.md).

Ela ouve no idioma do app e nos idiomas listados pelo navegador. Em uma Machine hospedada que usa a voz mais recente, ela fala um único idioma: o definido em **Entrada por voz** ou, se não houver, o idioma do app. Se você pedir outro idioma, ela muda. Tosse, ruído e outros idiomas não recebem resposta nem entram na transcrição.

A barra tem **Silenciar** e **Encerrar**. Diga tchau para encerrar a conversa automaticamente. Uma conversa dura até 10 minutos, com uma contagem regressiva no último minuto. Comece de novo para continuar.

## Converse sobre todas as suas tarefas

Toque em **Conversa** na barra lateral (no menu, no celular). The Machine informa quantas tarefas estão pendentes e percorre, uma por uma, as que estão em **Para você**, na ordem em que aparecem na lista. Ela avisa quando uma tarefa marcada como **Preparando…** fica pronta.

A conversa tem uma página própria: a tarefa em andamento fica no topo, com o rascunho e **Abrir o chat**. Enquanto sua Machine trabalha nessa tarefa, a assistente aparece na parte inferior, com uma indicação do que está fazendo logo abaixo, como “Escrevendo o rascunho”.

Peça para ler um rascunho, alterá-lo, adiá-lo, marcá-lo como feito ou ir para a próxima tarefa. O que você disser sobre uma tarefa vai para o chat dela. A assistente menciona as novas tarefas quando há uma pausa. Diga “adicione uma tarefa para...” para incluir uma sem perder seu lugar.

Ao limpar spam ou newsletters, ela identifica cada e-mail com poucas palavras e pergunta o que fazer. Responda como responderia a uma pessoa: “todo o spam”, “mantenha o segundo” ou “pular” para deixá-lo de lado. Ela repete suas escolhas e só as salva depois de um sim claro, como **Salvar escolhas**. Nada muda antes disso.

Se uma etapa não puder ser feita por voz, como escolher Manter ou Cancelar em assinaturas, fazer login ou copiar um rascunho, ela avisa que é preciso usar a tela e segue em frente. Ainda é possível marcar como feito e adiar por voz.

Pergunte sobre uma pessoa, organização, projeto, reunião ou promessa. Ela pesquisa e mostra as informações. Pode ler o que veio antes e depois de uma mensagem, ou listar mensagens por remetente e horário. Também pode descartar, renomear ou reabrir tarefas, inclusive as que estão em **Feito / descartado**. Para qualquer outra coisa, ela encaminha a pergunta para o chat de uma nova tarefa e conta a resposta.

Ela se lembra das conversas anteriores com você. Pergunte “o que decidi sobre o encontro fora do escritório?” para saber a resposta e quando você disse isso. Só a Conversa na barra lateral faz isso.

Você pode usar outras páginas enquanto isso: a barra continua na parte inferior, e **Conversa** leva você de volta. Essa conversa dura até 30 minutos. Em computadores e Android, ela continua em segundo plano. No iPhone, para quando o app sai da tela.

Recarregar ou fechar a página encerra a conversa. Se ela ainda estiver aberta em outro dispositivo, escolha **Encerrar e começar aqui**.

## No relógio

Em um relógio Wear OS pareado, **Conversa** na tela principal, o bloco **Conversa** ou o botão de assistente do relógio, mantido pressionado (depois das [respostas instantâneas](wear-os.md#instant-answers)), inicia a Conversa completa da barra lateral. Ela percorre **Para você** uma tarefa de cada vez e cuida de rascunhos, consultas, conversas anteriores, pedidos para “fazer” e para “relatar um bug”. Ao abrir qualquer tarefa no relógio, você também pode escolher **Conversa** para falar apenas sobre ela.

O áudio usa o microfone e o alto-falante do relógio ou, se houver, fones Bluetooth conectados. A sessão ao vivo acontece no app do celular pareado. Se o celular não estiver conectado, o relógio mostra **Celular não conectado** e não inicia a conversa.

Conversar no relógio não conta como visualizar um rascunho na tela. Para ler um rascunho, abra-o no celular ou computador.

As mesmas regras de envio se aplicam: os rascunhos são lidos na íntegra, incluindo todos os campos Cc e Bcc, o assunto, os arquivos e o texto; é necessário dar um sim claro; **Desfazer** aparece com uma contagem regressiva na tela do relógio e também funciona por voz; e rascunhos longos demais ficam aguardando na tela. O relógio mostra **Ao vivo**, a tarefa atual, **Silenciar**, **Encerrar** e a contagem regressiva do último minuto. A conversa continua com a tela apagada e termina quando você se despede. Consulte o [App de relógio para Wear OS](wear-os.md).

## Faça pedidos e envie com um sim

Peça algo, como “escreva uma resposta dizendo que quinta-feira funciona”, e The Machine envia o pedido ao chat da tarefa como se você tivesse digitado. O chat segue as regras de sempre.

O chat também pode pesquisar informações, como o horário de funcionamento de uma loja. Ele mostra que está trabalhando, e você pode continuar falando. Quando a resposta estiver pronta, The Machine conta o que encontrou e onde.

Para enviar um rascunho, peça para enviá-lo. The Machine lê o conteúdo em voz alta (para quem vai, incluindo todos os campos Cc e Bcc, o assunto, os arquivos e o texto) e pergunta algo como “Envio esta resposta por e-mail para Sam?”. Você pode estar com o celular no bolso. Diga um sim claro, como “sim, envie”, e o rascunho será enviado.

- Ela envia exatamente o rascunho que leu. Se deixar de fora uma pessoa, alguém em Cc ou Bcc, um arquivo, um valor, um “não” ou o destino de um link, nada será enviado e ela dirá o que faltou. Se isso acontecer duas vezes, o rascunho fica aguardando na tela. Se o rascunho mudar, ela o lê e pergunta de novo.
- Rascunhos longos demais para ler em voz alta, com mais de 4.000 caracteres ou mais de 20 pessoas, ficam aguardando na tela. Uma pergunta expira se você não responder em até 3 minutos.
- Sem um sim claro, nada é enviado.
- Um rascunho que você já viu ou ouviu não é lido de novo. Ela apenas pergunta algo como “Envio para Pat?”.
- O mesmo vale para outras etapas de uma tarefa, como adicionar eventos, convidar pessoas ou alterar uma issue do Linear. A Conversa diz o que vai acontecer, e um único sim pode confirmar várias ações.
- “O que eu enviei?” faz com que ela leia a mensagem enviada.
- Algumas coisas ainda precisam ser feitas na tela, como fazer login, enviar um formulário ou passar algo para um colega de equipe. A Conversa avisa antes, e o botão fica no cartão da tarefa.
- Diga “envie todos os que estão prontos” para que ela liste os destinatários em uma única pergunta. Um sim envia tudo.
- Depois do sim, a Conversa mostra **Desfazer** com uma contagem regressiva. Toque nele ou diga “desfazer” ou “espera”.
- Depois do envio, a Conversa diz “Enviado.”, e a tarefa mostra **Enviado para** aquela pessoa, com o horário. Se o envio falhar, a Conversa explica o motivo. Pergunte “foi enviado?” a qualquer momento. Ela confere, sem adivinhar.

Você também pode tocar em **Aprovar**.

Diga “faça” para iniciar The Machine na tarefa, como ao tocar em **Fazer**. Diga “relatar um bug” para enviar um relatório de bug, como ao tocar em **Relatar um bug** na Ajuda.

## Escolha uma voz

Em **Configurações**, **Geral**, na seção **Entrada por voz**, escolha uma **Voz** e toque em reproduzir para ouvi-la. **Cedar** é a voz padrão. A voz Cove do ChatGPT não está disponível.

## Um registro no chat

Tudo o que for dito aparece no chat da tarefa, abaixo de uma linha **Conversa ao vivo**, para você consultar depois.

**Pratique por voz** em um briefing de reunião (uma prévia inicial, desativada por padrão) é a exceção: você ensaia com uma outra parte simulada. Nada fica salvo, e não é possível pesquisar nem enviar nada ([Calendário](calendar.md)).

## O que você precisa

A Conversa ao vivo usa a voz da OpenAI, então sua Machine precisa de uma destas opções:

- Uma conta do ChatGPT: incluída nos planos que oferecem esse recurso.
- Uma chave de API da OpenAI: a OpenAI cobra por minuto, e a barra informa isso. Se sua Machine tiver as duas opções, ela usa a chave.

**Configurações**, **Geral**, **Entrada por voz** mostra se a Conversa ao vivo está pronta. Sem a OpenAI, a onda não aparece. O áudio vai direto do navegador para a OpenAI.

## Quando não funciona

- **O microfone está bloqueado**: permita o acesso ao microfone para este site nas configurações do navegador.
- **O microfone está desativado para The Machine**: no app para computador, ative-o nas configurações do computador. No Mac: Ajustes do Sistema, Privacidade e Segurança, Microfone.
- **Não foi possível iniciar o microfone**: talvez outro app esteja usando-o. Feche esse app e tente de novo.
- **Não foi possível iniciar a Conversa ao vivo**: confira sua conta do ChatGPT ou a chave da OpenAI e tente de novo.
- **A Conversa demorou demais para iniciar** ou a IA na sua Machine **não está respondendo**: tente de novo em um minuto.
- **A Conversa ao vivo perdeu a conexão**: comece de novo. O que foi dito continua no chat.
- Se ela disser que não entendeu o que você falou, confira o microfone ou digite no chat.
