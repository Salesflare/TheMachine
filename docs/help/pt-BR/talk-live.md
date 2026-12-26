---
title: Converse ao vivo
area: cards
summary: Uma conversa por voz com The Machine sobre uma tarefa, usando a voz da OpenAI. Funciona no chat da tarefa e só envia um rascunho depois que você confirma.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: f6249e74b461e3b2
---
## Comece uma conversa

No chat de uma tarefa, toque na onda ao lado do microfone e permita o acesso ao microfone, se solicitado. Quando a barra mostrar **Ao vivo**, fale como se estivesse em uma ligação. The Machine responde em voz alta. Fale por cima para interromper.

Ela conhece esta tarefa: as mensagens, o rascunho e o chat. Também pode consultar suas outras tarefas. Diga “marque como feito”, “adie para amanhã às 9” ou “não precisa” para que ela faça isso. Diga “não, não era isso” logo em seguida para desfazer. Os horários seguem o fuso horário definido em [Horário de trabalho](work-hours.md).

Ela escuta no idioma do app e nos idiomas listados pelo seu navegador. Em uma Machine hospedada, com a versão mais nova da voz, ela fala um idioma: o definido em Entrada por voz ou, se não houver, o idioma do app. Peça outro idioma e ela muda. Tosse, ruído e outros idiomas não recebem resposta nem entram na transcrição.

A barra tem **Silenciar** e **Encerrar**. Diga tchau e ela encerra a conversa sozinha. Uma conversa dura até 10 minutos, com uma contagem regressiva no último minuto. Comece de novo para continuar.

## Converse sobre todas as suas tarefas

Toque em **Conversar** na barra lateral (no menu, se estiver no celular). The Machine diz quantas tarefas estão aguardando e percorre, uma por uma, as tarefas em **Para você**, na ordem em que aparecem na lista. Ela avisa quando uma tarefa marcada como **Preparando…** fica pronta.

A conversa tem uma página própria: a tarefa atual aparece no topo, com o rascunho e **Abrir o chat**. Enquanto sua Machine trabalha na tarefa, o robô aparece na parte de baixo, com o que está fazendo logo abaixo, como “Escrevendo o rascunho”.

Peça para ela ler um rascunho, alterá-lo, adiá-lo, marcá-lo como feito ou passar para a próxima tarefa. O que você disser sobre uma tarefa vai para o chat dela. Ela menciona novas tarefas quando há uma pausa. Diga “adicione uma tarefa para...” para incluir uma sem perder seu lugar.

Ao limpar spam ou newsletters, ela diz o nome de cada e-mail em poucas palavras e pergunta o que fazer. Responda como faria com outra pessoa: “todo o spam”, “mantenha o segundo” ou “pular” para deixá-lo de lado. Ela repete suas escolhas e só as salva depois de uma confirmação clara, como **Salvar escolhas**. Nada muda antes disso.

Se ela não puder fazer uma etapa por voz, como escolher Manter ou Cancelar em assinaturas, fazer login ou copiar um rascunho, ela avisa que essa etapa precisa ser feita na tela e passa para a próxima. Ainda dá para marcar tarefas como feitas ou adiá-las.

Pergunte sobre uma pessoa, organização, projeto, reunião ou promessa, e ela pesquisa e mostra o que encontrou. Ela pode ler o que veio logo antes e depois de uma mensagem, ou listar mensagens por remetente e horário. Também pode descartar, renomear ou reabrir tarefas, inclusive as que estão em **Feito / descartado**. Para qualquer outra coisa, ela encaminha a pergunta para o chat de uma nova tarefa e conta a resposta.

Ela se lembra das conversas anteriores com você. Pergunte “o que eu decidi sobre o encontro da equipe fora do escritório?” e ela conta, incluindo quando você disse isso. Só a opção Conversar na barra lateral faz isso.

Enquanto isso, você pode usar outras páginas: a barra continua na parte de baixo, e **Conversar** leva você de volta. Essa conversa dura até 30 minutos. Ela continua em segundo plano em computadores e no Android. No iPhone, para quando o app sai da tela.

Atualizar ou fechar a página encerra a conversa. Se ela ainda estiver aberta em outro dispositivo, escolha **Encerrar e começar aqui**.

## No relógio

Em um relógio Wear OS pareado, **Conversar** na tela principal, o bloco **Conversar** ou o botão do assistente, acionado com um toque longo (depois das [respostas instantâneas](wear-os.md#instant-answers)), inicia a conversa completa da barra lateral: ela percorre **Para você** uma tarefa por vez e cuida de rascunhos, pesquisas, conversas anteriores, pedidos para “fazer” e para “relatar um bug”. Ao abrir qualquer tarefa no relógio, você também pode escolher **Conversar** para falar apenas sobre aquela tarefa.

O áudio usa o microfone e o alto-falante do relógio ou, se houver, fones Bluetooth conectados. A sessão ao vivo funciona pelo app do celular pareado. Se o celular não estiver conectado, o relógio mostra **Telefone desconectado** e não inicia a conversa.

Conversar no relógio não conta como visualizar um rascunho na tela. Para ler um rascunho, abra-o no celular ou computador.

As mesmas regras de envio se aplicam: os rascunhos são lidos por inteiro, incluindo cada Cc, Bcc, assunto, arquivo e texto. É preciso confirmar claramente. **Desfazer** mostra uma contagem regressiva na tela do relógio e por voz, e rascunhos longos demais ficam para a tela. O relógio mostra **Ao vivo**, a tarefa atual, **Silenciar**, **Encerrar** e a contagem regressiva do último minuto. A conversa continua com a tela apagada e termina quando você diz tchau. Consulte [App de relógio para Wear OS](wear-os.md).

## Peça algo e confirme antes de enviar

Peça algo, como “escreva uma resposta dizendo que quinta-feira funciona”, e The Machine envia o pedido ao chat da tarefa como se você tivesse digitado. O chat segue as regras de sempre.

O chat também pode pesquisar informações, como o horário de funcionamento de uma loja. Ele mostra que está trabalhando, e você pode continuar conversando. Quando a resposta fica pronta, The Machine conta o resultado e onde encontrou a informação.

Para enviar um rascunho, peça o envio. The Machine lê o conteúdo em voz alta (para quem vai, incluindo cada Cc e Bcc, o assunto, os arquivos e o texto) e pergunta, por exemplo: “Enviar esta resposta por e-mail para Sam?”. Você pode deixar o celular no bolso. Confirme claramente, dizendo algo como “sim, envie”, e o rascunho será enviado.

- Ela envia exatamente o rascunho que leu. Se deixar de fora uma pessoa, um Cc ou Bcc, um arquivo, um valor, um “não” ou o destino de um link, nada será enviado e ela dirá o que faltou. Se isso acontecer duas vezes, o rascunho fica aguardando na tela. Se o rascunho mudar, ela o lê e pede confirmação de novo.
- Se o rascunho for longo demais para ler em voz alta (mais de 4.000 caracteres ou mais de 20 pessoas), ele fica aguardando na tela. Uma pergunta sem resposta expira depois de 3 minutos.
- Sem uma confirmação clara, nada é enviado.
- Um rascunho que você já viu ou ouviu não é lido de novo. Ela só pergunta algo como “Enviar para Pat?”.
- O mesmo vale para outras etapas de uma tarefa, como adicionar eventos, convidar pessoas ou alterar um problema do Linear. A conversa diz o que vai acontecer, e uma confirmação pode valer para várias etapas.
- “O que eu enviei?” faz com que ela leia a mensagem enviada.
- Algumas coisas ainda precisam ser feitas na tela, como entrar em uma conta, enviar um formulário ou passar uma tarefa para um colega. A conversa avisa antes, e o botão fica no cartão da tarefa.
- Diga “envie todos os que estão prontos” e ela menciona todos em uma pergunta. Uma confirmação envia todos.
- Depois da confirmação, a conversa mostra **Desfazer** com uma contagem regressiva. Toque nele ou diga “desfazer” ou “espera”.
- Depois do envio, a conversa diz “Enviado.” e a tarefa mostra **Enviado para** aquela pessoa, com o horário. Se o envio falhar, a conversa explica o motivo. Pergunte “foi enviado?” quando quiser: ela verifica, sem adivinhar.

Você também pode tocar em **Aprovar**.

Diga “faça” para iniciar o trabalho de The Machine na tarefa, como ao tocar em **Fazer**. Diga “relate um bug” para enviar um relatório de bug, como ao tocar em **Relatar um bug** na Ajuda.

## Escolha uma voz

Em **Configurações**, abra **Geral** e, em **Entrada por voz**, escolha uma **Voz**. Toque em reproduzir para ouvi-la. **Cedar** é a voz padrão. A voz Cove do ChatGPT não está disponível.

## Um registro no chat

Tudo o que é dito aparece no chat da tarefa, abaixo de uma linha **Conversa ao vivo**, para você consultar depois.

**Pratique por voz** em um resumo de reunião (uma prévia inicial, desativada por padrão) é a exceção: ela simula a outra parte para você praticar, não guarda nada e não pode pesquisar nem enviar ([Calendário](calendar.md)).

## O que você precisa

Em uma Machine hospedada por nós, a conversa ao vivo funciona com qualquer IA, e você tem 60 minutos por mês incluídos.

- Na primeira vez, ela pergunta se pode enviar sua voz para o Microsoft Azure.
- **Configurações**, **Geral** e **Entrada por voz** mostram quantos minutos restam. A conversa avisa quando faltam 10.
- Os minutos são renovados no dia 1º. Até lá, você ainda pode usar o microfone em um chat.
- Se você tiver sua própria chave de API da OpenAI, a conversa continua usando sua chave depois que os minutos acabam. A OpenAI cobra por minuto, e a barra informa isso.

No seu próprio computador, sua Machine precisa de uma destas opções:

- Um login do ChatGPT: incluído nos planos que oferecem esse recurso.
- Uma chave de API da OpenAI: a OpenAI cobra por minuto, e a barra informa isso. Se você tiver as duas opções, sua Machine usa a chave.

**Configurações**, **Geral** e **Entrada por voz** mostram se a conversa ao vivo está pronta. Sem OpenAI, a onda não aparece. Depois de reiniciar ou fazer login de novo, ela pode levar um ou dois minutos para voltar. O áudio vai do navegador diretamente para a OpenAI ou para o Microsoft Azure, quando você usa os minutos incluídos.

## Quando não funciona

- **O microfone está bloqueado**: permita o acesso ao microfone para este site nas configurações do navegador.
- **O microfone está desativado para The Machine**: no app para computador, ative-o nas configurações do computador. No Mac: Ajustes do Sistema, Privacidade e Segurança, Microfone.
- **Não foi possível iniciar o microfone**: outro app pode estar usando-o. Feche esse app e tente de novo.
- **Não foi possível iniciar a conversa ao vivo**: confira seu login do ChatGPT ou sua chave da OpenAI e tente de novo.
- **A conversa demorou demais para começar** ou a IA da sua Machine **não está respondendo**: tente de novo em um minuto.
- **A conversa ao vivo perdeu a conexão**: comece de novo. O que foi dito continua no chat.
- Se ela disser que não consegue entender o que você falou, confira o microfone ou digite no chat.
