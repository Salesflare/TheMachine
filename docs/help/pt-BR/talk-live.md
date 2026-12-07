---
title: Converse ao vivo
area: cards
summary: Converse por voz com a The Machine sobre uma tarefa usando a voz da OpenAI. Funciona no chat da tarefa, e só envia um rascunho depois que você confirma.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 31683e45e9bfc9bc
---
## Comece uma conversa

No chat de uma tarefa, toque na onda ao lado do microfone e permita o acesso ao microfone, se solicitado. Quando a barra mostrar **Ao vivo**, fale como se estivesse em uma ligação. A The Machine responde em voz alta. Fale por cima dela para interromper.

Ela conhece esta tarefa: as mensagens, o rascunho e o chat dela, e pode buscar outras tarefas suas. Diga "marque como feito", "adie até amanhã às 9" ou "não precisa" para que ela faça isso. Diga "não, não era isso" logo em seguida para desfazer. Os horários seguem o fuso horário do seu [Horário de trabalho](work-hours.md).

Ela escuta no idioma do app e nos idiomas listados pelo navegador. Tosse, ruídos e outros idiomas não recebem resposta e não aparecem na transcrição.

A barra tem **Silenciar** e **Encerrar**. Diga tchau para encerrar a conversa automaticamente. Cada conversa dura até 10 minutos, com uma contagem regressiva no último minuto. Comece outra para continuar.

## Converse sobre todas as suas tarefas

Toque em **Conversar** na barra lateral, ou no menu, se estiver no celular. A The Machine diz quantas tarefas estão pendentes e percorre as que estão em **Para você**, uma por uma, na ordem da lista. Ela avisa quando uma tarefa marcada como **Preparando…** está pronta.

O recurso Conversar tem uma página própria: a tarefa em andamento fica no topo, com o rascunho e **Abrir o chat**.

Peça para ler um rascunho, alterá-lo, adiá-lo, marcá-lo como feito ou passar para a próxima tarefa. O que você disser sobre uma tarefa vai para o chat dela. A The Machine menciona as tarefas novas durante uma pausa. Diga "adicione uma tarefa para..." para incluir uma tarefa sem perder seu lugar.

Pergunte sobre uma pessoa, organização, projeto, reunião ou promessa. A The Machine pesquisa e mostra o que encontrar. Ela pode ler o que veio logo antes e depois de uma mensagem, ou listar mensagens por remetente e horário. Também pode descartar, renomear ou reabrir tarefas, inclusive as que estão em **Feito / descartado**. Para qualquer outra coisa, ela encaminha a pergunta para o chat de uma nova tarefa e conta a resposta.

Ela se lembra das conversas anteriores com você. Pergunte "o que decidi sobre o encontro fora do escritório?" e ela conta, incluindo quando você disse isso. Só o recurso Conversar na barra lateral faz isso.

Você pode usar outras páginas enquanto isso: a barra continua na parte inferior, e **Conversar** leva você de volta. Essa conversa dura até 30 minutos. Em computadores e Android, ela continua em segundo plano. No iPhone, para quando o app sai da tela.

## No seu relógio

Em um relógio Wear OS pareado, **Conversar** na tela principal, o bloco **Conversar** ou o botão do assistente, acionado com um toque longo, inicia o recurso Conversar completo da barra lateral. Ele percorre **Para você** tarefa por tarefa e cuida de rascunhos, pesquisas, conversas anteriores, comandos para "fazer" e de "relatar um bug". Ao abrir qualquer tarefa no relógio, você também pode tocar em **Conversar** para falar apenas sobre ela.

O áudio usa o microfone e o alto-falante do relógio ou, se houver, fones Bluetooth conectados. A sessão ao vivo é executada no app do celular pareado. Se o celular não estiver conectado, o relógio mostra **Telefone não conectado** e não inicia a sessão.

O envio segue exatamente as mesmas regras: os rascunhos são lidos por inteiro, incluindo cada Cc, Bcc, assunto, arquivo e texto; é preciso confirmar claramente; **Desfazer** mostra uma contagem regressiva na tela do relógio e por voz; e rascunhos longos demais ficam aguardando na tela. O relógio mostra **Ao vivo**, a tarefa atual, **Silenciar**, **Encerrar** e a contagem regressiva do último minuto. A conversa continua com a tela apagada e termina quando você diz tchau. Consulte o artigo [App de relógio para Wear OS](wear-os.md).

## Peça o que quiser e confirme antes de enviar

Peça algo, como "escreva uma resposta dizendo que quinta-feira funciona", e a The Machine envia o pedido para o chat da tarefa como se você tivesse digitado. O chat segue as regras de sempre.

O chat também pode pesquisar informações, como o horário de funcionamento de uma loja. Ele mostra que está trabalhando, e você pode continuar conversando. Quando a resposta estiver pronta, a The Machine conta para você e diz onde encontrou a informação.

Para enviar um rascunho, peça. A The Machine lê o conteúdo em voz alta, incluindo para quem vai, cada Cc e Bcc, o assunto, os arquivos e o texto, e pergunta algo como "Enviar esta resposta por e-mail para Sam?". Você pode fazer isso com o celular no bolso. Confirme claramente, por exemplo, dizendo "sim, pode enviar", e o rascunho será enviado.

- Ela envia exatamente o rascunho que leu. Se deixar de mencionar alguém, um Cc ou Bcc, um arquivo, um valor, um "não" ou o destino de um link, nada será enviado, e ela dirá o que faltou. Se algo faltar duas vezes, o rascunho fica aguardando na tela. Se o rascunho mudar, ela lê e pede confirmação novamente.
- Se um rascunho for longo demais para ler em voz alta, com mais de 4.000 caracteres ou mais de 20 pessoas, ele fica aguardando na tela. Uma pergunta sem resposta expira após 3 minutos.
- Sem uma confirmação clara, nada é enviado.
- Um rascunho que você já viu ou ouviu não é lido novamente. A The Machine só pergunta algo como "Enviar para Pat?".
- Diga "envie todos os prontos" e ela menciona todos em uma única pergunta. Uma confirmação envia todos.
- Depois da confirmação, o recurso Conversar mostra **Desfazer** com uma contagem regressiva. Toque nessa opção ou diga "desfazer" ou "espera".
- Depois do envio, o recurso Conversar diz "Enviado." e a tarefa mostra **Enviado para** aquela pessoa, com o horário. Se houver falha, o recurso Conversar explica o motivo. Pergunte "foi enviado?" quando quiser: a The Machine verifica e nunca adivinha.

Você também pode tocar em **Aprovar**.

Diga "faça" para iniciar a The Machine na tarefa, como faria com **Fazer**. Diga "relate um bug" para enviar um relatório de bug, como em **Relatar um bug**, na seção Ajuda.

## Escolha uma voz

Em **Configurações**, **Geral**, na seção **Entrada por voz**, escolha uma **Voz** e toque em reproduzir para ouvi-la. **Cedar** é a voz padrão. A voz Cove do ChatGPT não está disponível.

## Um registro no chat

Tudo o que é dito aparece no chat da tarefa, abaixo de uma linha **Conversa ao vivo**, para você consultar depois.

## O que você precisa

O recurso Conversa ao vivo usa a voz da OpenAI. Por isso, sua Machine precisa de uma destas opções:

- Uma conta do ChatGPT: incluída nos planos que oferecem esse recurso.
- Uma chave de API da OpenAI: a OpenAI cobra por minuto, e a barra informa isso. Se você tiver as duas opções, sua Machine usa a chave.

**Configurações**, **Geral**, **Entrada por voz** mostra se o recurso Conversa ao vivo está pronto. Sem a OpenAI, a onda não aparece. O áudio vai do navegador diretamente para a OpenAI.

## Quando não funciona

- **O microfone está bloqueado**: permita o acesso ao microfone para este site nas configurações do navegador.
- **O microfone está desligado para a The Machine**: no app para computador, ative-o nas configurações do computador. No Mac: Ajustes do Sistema, Privacidade e Segurança, Microfone.
- **Não foi possível iniciar o microfone**: outro app pode estar usando o microfone. Feche esse app e tente novamente.
- **Não foi possível iniciar a conversa ao vivo**: confira sua conta do ChatGPT ou a chave da OpenAI e tente novamente.
- **A conversa demorou demais para começar** ou a IA da sua Machine **não está respondendo**: tente novamente em um minuto.
- **A conversa ao vivo perdeu a conexão**: comece outra. O que foi dito continua no chat.
- Se a The Machine disser que não entendeu o que você falou, confira o microfone ou digite no chat.
