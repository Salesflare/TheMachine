---
title: Conversa ao vivo
area: cards
summary: Uma conversa por voz com The Machine sobre uma tarefa, usando a voz da OpenAI. Ela acontece no chat da tarefa e só envia um rascunho depois que você confirma.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: cfbde93b139101d7
---
## Inicie uma conversa

No chat de uma tarefa, toque na onda ao lado do microfone e permita o acesso ao microfone, se solicitado. Quando a barra mostrar **Ao vivo**, fale como se estivesse em uma ligação. The Machine responde em voz alta. Fale por cima para interrompê-la.

Ela conhece esta tarefa: as mensagens, o rascunho e o chat dela. Também pode consultar suas outras tarefas. Diga "marque como feita", "adie para amanhã às 9" ou "não precisa" para que ela faça isso. Diga "não, não era isso" logo em seguida para desfazer. Os horários seguem o fuso horário definido em [Horário de trabalho](work-hours.md).

Ela ouve no idioma do app e nos idiomas listados pelo navegador. Tosse, ruídos e outros idiomas não recebem resposta nem aparecem na transcrição.

A barra tem **Silenciar** e **Encerrar**. Diga tchau para encerrar a conversa automaticamente. A conversa dura até 10 minutos, com uma contagem regressiva no último minuto. Comece de novo para continuar.

## Converse sobre todas as suas tarefas

Toque em **Conversa** na barra lateral (no menu, no celular). The Machine diz quantas tarefas estão pendentes e percorre uma por uma as que estão em **Para você**, na ordem em que aparecem na lista. Ela avisa quando uma tarefa marcada como **Preparando…** estiver pronta.

A conversa tem uma página própria: a tarefa em andamento aparece no topo, com o rascunho e **Abrir o chat**.

Peça para ela ler um rascunho, alterá-lo, adiá-lo, marcá-lo como feito ou passar para a próxima tarefa. O que você disser sobre uma tarefa vai para o chat dela. Ela menciona as novas tarefas durante uma pausa. Diga "adicione uma tarefa para..." para criar uma sem perder seu lugar.

Ao limpar spam ou newsletters, ela diz o nome de cada e-mail em poucas palavras e pergunta o que fazer. Responda como faria com uma pessoa: "todo o spam", "mantenha o segundo" ou "pule" para deixá-lo de lado. Ela repete suas escolhas e só as salva depois de um sim claro, como **Salvar escolhas**. Nada muda antes disso.

Quando não consegue fazer algo por voz, como escolher Manter ou Cancelar em assinaturas, entrar em uma conta ou copiar um rascunho, ela diz que isso precisa ser feito na tela e passa para a próxima tarefa. Marcar como feito e adiar continuam funcionando.

Pergunte sobre uma pessoa, organização, projeto, reunião ou promessa. Ela pesquisa e mostra o resultado. Também pode ler o que veio logo antes e depois de uma mensagem ou listar mensagens por remetente e data. Ela também pode descartar, renomear ou reabrir tarefas, inclusive as que estão em **Feito / descartado**. Para qualquer outra coisa, ela encaminha a pergunta para o chat de uma nova tarefa e diz a resposta.

Ela se lembra das conversas anteriores com você. Pergunte "o que decidi sobre o encontro fora do escritório?" e ela responde, dizendo quando você decidiu. Só a Conversa na barra lateral faz isso.

Enquanto isso, você pode usar outras páginas: a barra continua na parte de baixo, e **Conversa** leva você de volta. Essa conversa dura até 30 minutos. Ela continua em segundo plano em computadores e Android. No iPhone, para quando o app sai da tela.

## No relógio

Em um relógio Wear OS pareado, **Conversa** na tela principal, o bloco **Conversa** ou o botão do assistente do relógio pressionado por mais tempo (depois das [respostas instantâneas](wear-os.md#instant-answers)) inicia a Conversa completa da barra lateral: ela percorre **Para você** uma tarefa de cada vez e cuida de rascunhos, pesquisas, conversas anteriores, "faça" e "relate um bug". Ao abrir qualquer tarefa no relógio, você também pode iniciar **Conversa** só para ela.

O áudio usa o microfone e o alto-falante do relógio ou, se houver, fones Bluetooth conectados. A sessão ao vivo acontece no app do celular pareado. Se o celular não estiver conectado, o relógio mostra **Celular não conectado** e não inicia a conversa.

Conversar pelo relógio não conta como visualizar um rascunho na tela. Para ler um rascunho, abra-o no celular ou computador.

O envio segue exatamente as mesmas regras: os rascunhos são lidos na íntegra, com cada Cc, Cco, assunto, arquivo e texto; é preciso dar um sim claro; **Desfazer** mostra uma contagem regressiva na tela do relógio e por voz; e rascunhos longos demais ficam para a tela. O relógio mostra **Ao vivo**, a tarefa atual, **Silenciar**, **Encerrar** e a contagem regressiva do último minuto. A conversa continua com a tela apagada e termina quando você diz tchau. Veja [App para relógios Wear OS](wear-os.md).

## Peça o que precisar e confirme antes de enviar

Peça algo, como "escreva uma resposta dizendo que quinta-feira funciona", e The Machine envia o pedido para o chat da tarefa como se você tivesse digitado. O chat segue as regras de sempre.

O chat também pode pesquisar informações, como o horário de funcionamento de uma loja. Ele mostra que está trabalhando, e você pode continuar conversando. Quando a resposta estiver pronta, The Machine conta a você e diz onde a encontrou.

Para enviar um rascunho, peça o envio. The Machine lê o rascunho em voz alta (para quem vai, com cada Cc e Cco, o assunto, os arquivos e o texto) e pergunta algo como "Enviar esta resposta por e-mail para Sam?". Você pode deixar o celular no bolso. Diga um sim claro, como "sim, envie", e o rascunho será enviado.

- Ela envia exatamente o rascunho que leu. Se deixar de fora alguém, um Cc ou Cco, um arquivo, um valor, um "não" ou o destino de um link, nada será enviado, e ela dirá o que faltou. Se deixar algo de fora duas vezes, o rascunho fica aguardando na tela. Se o rascunho mudar, ela lê e pergunta de novo.
- Rascunhos longos demais para ler em voz alta (mais de 4.000 caracteres ou mais de 20 pessoas) ficam aguardando na tela. Uma pergunta expira se você não responder em até 3 minutos.
- Sem um sim claro, nada é enviado.
- Um rascunho que você já viu ou ouviu não é lido de novo. Ela só pergunta algo como "Enviar para Pat?".
- Diga "envie todos os prontos" e ela menciona todos em uma única pergunta. Um sim envia todos.
- Depois do sim, a Conversa mostra **Desfazer** com uma contagem regressiva. Toque nele ou diga "desfazer" ou "espera".
- Depois do envio, a Conversa diz "Enviado." e a tarefa mostra **Enviado para** essa pessoa e o horário. Se o envio falhar, a Conversa explica o motivo. Pergunte "foi enviado?" quando quiser: ela verifica, sem adivinhar.

Você também pode tocar em **Aprovar**.

Diga "faça" para iniciar The Machine na tarefa, como em **Fazer**. Diga "relate um bug" para enviar um relatório de bug, como em **Relatar um bug**, na seção Ajuda.

## Escolha uma voz

Em **Configurações**, **Geral**, em **Entrada por voz**, escolha uma **Voz** e toque em reproduzir para ouvi-la. Cedar é a voz padrão. A voz Cove do ChatGPT não está disponível.

## Um registro no chat

Tudo o que for dito aparece no chat da tarefa, abaixo de uma linha **Conversa ao vivo**, para você consultar depois.

## O que é necessário

A conversa ao vivo usa a voz da OpenAI, então sua Machine precisa de uma destas opções:

- Uma conta do ChatGPT: incluída nos planos que oferecem esse recurso.
- Uma chave de API da OpenAI: a OpenAI cobra por minuto, e a barra informa isso. Se você tiver as duas opções, sua Machine usa a chave.

**Configurações**, **Geral**, **Entrada por voz** mostra se a conversa ao vivo está pronta. Sem a OpenAI, a onda não aparece. O áudio vai do navegador direto para a OpenAI.

## Quando não funciona

- **O microfone está bloqueado**: permita o acesso ao microfone para este site nas configurações do navegador.
- **O microfone está desligado para The Machine**: no app para computador, ative-o nas configurações do computador. No Mac: Ajustes do Sistema, Privacidade e Segurança, Microfone.
- **Não foi possível iniciar o microfone**: outro app pode estar usando-o. Feche esse app e tente de novo.
- **Não foi possível iniciar a conversa ao vivo**: confira sua conta do ChatGPT ou a chave da OpenAI e tente de novo.
- **A conversa demorou demais para começar** ou a IA da sua Machine **não está respondendo**: tente de novo em um minuto.
- **A conversa ao vivo perdeu a conexão**: comece de novo. O que foi dito continua no chat.
- Se ela disser que não entendeu o que você falou, confira o microfone ou digite no chat.
