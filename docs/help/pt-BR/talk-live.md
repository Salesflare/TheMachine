---
title: Conversa ao vivo
area: cards
summary: Uma conversa por voz com The Machine sobre uma tarefa, usando a voz da OpenAI. Ela acontece no chat da tarefa, e só envia um rascunho depois que você confirma.
covers: talk-live
code: talk_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 6c7c88a4d73e144d
---
## Inicie uma conversa

No chat de uma tarefa, toque na onda ao lado do microfone e permita o acesso ao microfone, se solicitado. Quando a barra mostrar **Ao vivo**, fale como se estivesse em uma ligação. The Machine responde em voz alta. Fale por cima para interromper.

Ela conhece esta tarefa: as mensagens, o rascunho e o chat. Também pode consultar suas outras tarefas. Diga "marque como feito", "adie para amanhã às 9" ou "não precisa" para que ela faça isso. Diga "não, não isso" logo em seguida para desfazer. Os horários seguem o fuso horário definido em [Horário de trabalho](work-hours.md).

Ela escuta no idioma do app e nos idiomas listados pelo seu navegador. Tosse, ruídos e outros idiomas não recebem resposta e não aparecem na transcrição.

A barra tem as opções **Silenciar** e **Encerrar**. Diga tchau para encerrar a conversa. Ela dura até 10 minutos, com uma contagem regressiva no último minuto. Comece outra conversa para continuar.

## Converse sobre todas as suas tarefas

Toque em **Conversar** na barra lateral, ou no menu, se estiver no celular. The Machine informa quantas tarefas estão pendentes e percorre as que estão em **Para você**, uma por uma, na ordem em que aparecem na lista. Ela avisa quando uma tarefa marcada como **Preparando…** estiver pronta.

A conversa tem uma página própria: a tarefa em questão aparece no topo, junto com o rascunho e a opção **Abrir o chat**.

Peça para ela ler um rascunho, alterá-lo, adiá-lo, marcá-lo como feito ou passar para a próxima tarefa. O que você disser sobre uma tarefa vai para o chat dela. The Machine menciona novas tarefas quando há uma pausa. Diga "adicione uma tarefa para..." para incluir uma sem perder seu lugar.

Ao limpar spam ou newsletters, ela resume cada e-mail em poucas palavras e pergunta o que fazer. Responda como faria com uma pessoa: "marque todos como spam", "mantenha o segundo" ou "pular" para deixar como está. Ela repete suas escolhas e só as salva depois de uma confirmação clara, como **Salvar escolhas**. Nada muda antes disso.

Se não puder fazer algo por voz, como escolher Manter ou Cancelar em assinaturas, fazer login ou copiar um rascunho, ela avisa que essa etapa precisa ser feita na tela e continua. Ainda é possível marcar tarefas como feitas ou adiá-las.

Pergunte sobre uma pessoa, organização, projeto, reunião ou promessa. The Machine pesquisa e mostra o que encontrou. Ela pode ler as mensagens anteriores e posteriores a uma mensagem, ou listar mensagens por remetente e horário. Também pode descartar, renomear ou reabrir tarefas, inclusive as que estão em **Feito / descartado**. Para qualquer outra coisa, ela encaminha a pergunta para o chat de uma nova tarefa e conta a resposta.

Ela se lembra das conversas anteriores. Pergunte "o que decidi sobre o encontro da equipe fora do escritório?" e ela conta o que você decidiu e quando. Só a opção Conversar na barra lateral faz isso.

Enquanto isso, você pode usar outras páginas: a barra continua na parte inferior e **Conversar** leva você de volta. Esta conversa dura até 30 minutos. Ela continua em segundo plano em computadores e Android. No iPhone, para quando o app sai da tela.

## No relógio

Em um relógio Wear OS pareado, **Conversar** na tela principal, o bloco **Conversar** ou o botão de assistente de pressionamento longo do relógio, depois das [respostas instantâneas](wear-os.md#instant-answers), iniciam a conversa completa da barra lateral. Ela percorre as tarefas em **Para você** uma por uma e lida com rascunhos, pesquisas, conversas anteriores, "fazer" e "relatar um bug". Ao abrir qualquer tarefa no relógio, você também tem a opção **Conversar** para falar só sobre ela.

O áudio usa o microfone e o alto-falante do relógio ou, se houver, fones Bluetooth conectados. A sessão ao vivo acontece no app do celular pareado. Se o celular não estiver conectado, o relógio mostra **Telefone não conectado** e não inicia a conversa.

Conversar pelo relógio não conta como visualizar um rascunho na tela. Para ler um, abra-o no celular ou computador.

O envio segue exatamente as mesmas regras: os rascunhos são lidos por inteiro, com todos os campos Cc e Bcc, assunto, arquivos e texto; é necessária uma confirmação clara; a contagem regressiva de **Desfazer** aparece na tela do relógio e pode ser acompanhada por voz; e rascunhos longos demais ficam aguardando na tela. O relógio mostra **Ao vivo**, a tarefa atual, **Silenciar**, **Encerrar** e a contagem regressiva do último minuto. A conversa continua com a tela desligada e termina quando você diz tchau. Consulte [App da The Machine para relógios Wear OS](wear-os.md).

## Peça algo e confirme antes de enviar

Peça algo, como "escreva uma resposta dizendo que quinta-feira funciona", e The Machine envia o pedido ao chat da tarefa como se você tivesse digitado. O chat segue as regras de sempre.

O chat também pode pesquisar informações, como o horário de funcionamento de uma loja. Ele mostra que está trabalhando e você pode continuar conversando. Quando a resposta estiver pronta, The Machine conta o que encontrou e onde.

Para enviar um rascunho, peça para ela fazer isso. The Machine lê o rascunho em voz alta, incluindo o destinatário, todos os campos Cc e Bcc, o assunto, os arquivos e o texto, e pergunta algo como "Quer enviar esta resposta por e-mail para Sam?". Você pode fazer isso com o celular no bolso. Diga claramente que sim, como "sim, envie", para enviar o rascunho.

- Ela envia exatamente o rascunho que leu. Se omitir uma pessoa, um campo Cc ou Bcc, um arquivo, um valor, um "não" ou o destino de um link, nada é enviado e ela avisa o que faltou. Se isso acontecer duas vezes, o rascunho fica aguardando na tela. Se o rascunho mudar, ela o lê e pergunta de novo.
- Rascunhos longos demais para ler em voz alta, com mais de 4.000 caracteres ou mais de 20 pessoas, ficam aguardando na tela. Uma pergunta expira se você não responder em até 3 minutos.
- Sem uma confirmação clara, nada é enviado.
- Um rascunho que você já viu ou ouviu não é lido de novo. The Machine apenas pergunta algo como "Quer enviar para Pat?".
- Diga "envie todos os que estão prontos" e ela menciona todos em uma pergunta. Uma confirmação envia todos.
- Depois da confirmação, a conversa mostra **Desfazer** com uma contagem regressiva. Toque nessa opção ou diga "desfazer" ou "espere".
- Depois do envio, a conversa diz "Enviado." e a tarefa mostra **Enviado para** a pessoa, com o horário. Se o envio falhar, a conversa explica o motivo. Pergunte "foi enviado?" a qualquer momento. The Machine verifica e não tenta adivinhar.

Você também pode tocar em **Aprovar**.

Diga "faça" para iniciar a tarefa com The Machine, como ao tocar em **Fazer**. Diga "relate um bug" para enviar um relatório de bug, como em **Relatar um bug**, na Ajuda.

## Escolha uma voz

Em **Configurações**, **Geral**, em **Entrada por voz**, escolha uma **Voz** e toque em reproduzir para ouvi-la. Cedar é a voz padrão. A voz Cove do ChatGPT não está disponível.

## Registro no chat

Tudo o que for dito aparece no chat da tarefa, abaixo de uma linha **Conversa ao vivo**, para você consultar depois.

**Pratique por voz** em um briefing de reunião, uma prévia antecipada desativada por padrão, é uma exceção: você ensaia com uma outra parte simulada, nada é salvo e não é possível pesquisar nem enviar ([Calendário](calendar.md)).

## O que você precisa

A conversa ao vivo usa a voz da OpenAI. Por isso, sua Machine precisa de uma destas opções:

- Uma conta do ChatGPT: incluída nos planos que oferecem esse recurso.
- Uma chave de API da OpenAI: a OpenAI cobra por minuto e isso aparece na barra. Se você tiver as duas opções, sua Machine usará a chave.

Em **Configurações**, **Geral**, **Entrada por voz** mostra se a conversa ao vivo está pronta. Sem a OpenAI, a onda não aparece. O áudio vai diretamente do navegador para a OpenAI.

## Quando não funciona

- **O microfone está bloqueado**: permita o acesso ao microfone para este site nas configurações do navegador.
- **O microfone está desativado para The Machine**: no app para computador, ative-o nas configurações do computador. No Mac: Ajustes do Sistema, Privacidade e Segurança, Microfone.
- **Não foi possível iniciar o microfone**: outro app pode estar usando o microfone. Feche esse app e tente de novo.
- **Não foi possível iniciar a conversa ao vivo**: confira seu login do ChatGPT ou sua chave da OpenAI e tente de novo.
- **A conversa demorou demais para iniciar** ou a IA da sua Machine **não está respondendo**: tente de novo em um minuto.
- **A conversa ao vivo perdeu a conexão**: comece de novo. O que foi dito continua no chat.
- Se The Machine disser que não entendeu o que você disse, confira o microfone ou digite no chat.
