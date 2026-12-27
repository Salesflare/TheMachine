---
title: Converse ao vivo
area: cards
summary: Uma conversa por voz com The Machine sobre uma tarefa, usando a voz da OpenAI. Funciona no chat da tarefa e só envia um rascunho depois que você confirma.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: a190d5f07f092db7
---
## Comece uma conversa

No chat de uma tarefa, toque na onda ao lado do microfone e permita o acesso ao microfone, se solicitado. Quando a barra mostrar **Ao vivo**, fale como se estivesse em uma ligação. The Machine responde em voz alta. Fale por cima para interromper.

Ela conhece esta tarefa: as mensagens, o rascunho e o chat dela, e pode consultar suas outras tarefas. Diga "marque como feito", "adie para amanhã às 9" ou "não precisa" e ela faz isso. Diga "não, não era isso" logo em seguida para desfazer. "Amanhã" significa o dia seguinte, mesmo que seja fim de semana, e ela informa o dia em que a tarefa volta. Os horários seguem o fuso horário de [Horário de trabalho](work-hours.md).

Ela escuta no idioma do app e nos idiomas listados no navegador. Em uma Machine hospedada com a voz mais recente, ela fala um único idioma: o definido em Entrada por voz ou, caso não haja um, o idioma do app. Peça outro idioma e ela troca. Tosse, ruído e outros idiomas não recebem resposta nem aparecem na transcrição.

A barra tem **Silenciar** e **Encerrar**. Diga tchau e a conversa termina sozinha. A conversa dura até 10 minutos, com uma contagem regressiva no último minuto. Comece de novo para continuar.

## Converse sobre todas as suas tarefas

Toque em **Conversar** na barra lateral (no menu, no celular). The Machine informa quantas tarefas estão aguardando e percorre as tarefas em **Para você**, uma por uma, na ordem em que aparecem na lista. Ela avisa quando uma tarefa marcada como **Preparando…** fica pronta.

A conversa tem uma página própria: a tarefa em andamento fica no topo, com o rascunho e **Abrir o chat**. Enquanto sua Machine trabalha nessa tarefa, o robô aparece na parte de baixo, com uma descrição do que está fazendo logo abaixo, como "Escrevendo o rascunho".

Peça para ela ler um rascunho, alterá-lo, adiá-lo, marcá-lo como feito ou ir para a próxima tarefa. O que você disser sobre uma tarefa vai para o chat dela. Ela menciona as tarefas novas durante uma pausa. Diga "adicione uma tarefa para..." para incluir uma sem perder seu lugar.

Ao limpar spam ou newsletters, ela resume cada e-mail em poucas palavras e pergunta o que fazer. Responda como faria com uma pessoa: "todo o spam", "mantenha o segundo" ou "pular" para deixar como está. Ela repete suas escolhas e só as salva depois de uma confirmação clara, como **Salvar escolhas**. Nada muda antes disso.

Se uma etapa não puder ser feita por voz, como **Manter** ou **Cancelar** em assinaturas, um login ou um rascunho para copiar, ela avisa que você precisa usar a tela e continua. Marcar como feito e adiar ainda funciona.

Pergunte sobre uma pessoa, organização, projeto, reunião ou promessa, e ela faz uma busca e mostra o resultado. Ela pode ler o que veio logo antes e depois de uma mensagem ou listar mensagens por remetente e horário. Também pode descartar, renomear ou reabrir tarefas, inclusive as que estão em **Feito / descartado**. Para qualquer outra coisa, ela encaminha a pergunta para o chat de uma nova tarefa e informa a resposta.

Ela se lembra das conversas anteriores com você. Pergunte "o que decidi sobre o encontro fora do escritório?" e ela conta, além de dizer quando você falou isso. Só a opção Conversar na barra lateral faz isso.

Enquanto isso, você pode usar outras páginas: a barra continua na parte de baixo e **Conversar** leva você de volta. Esta conversa dura até 30 minutos. Ela continua em segundo plano em computadores e no Android. No iPhone, para quando o app sai da tela.

Recarregar ou fechar a página encerra a conversa. Se ela ainda estiver aberta em outro dispositivo, escolha **Encerrar e começar aqui**.

## No relógio

Em um relógio Wear OS pareado, **Conversar** na tela principal, o bloco **Conversar** ou o botão do assistente do relógio, pressionado por alguns segundos (depois das [respostas instantâneas](wear-os.md#instant-answers)), inicia a conversa completa da barra lateral: ela percorre as tarefas em **Para você** uma por uma, cuida dos rascunhos e das consultas, lembra de conversas anteriores e aceita comandos como "fazer" e "relatar um bug". Ao abrir qualquer tarefa no relógio, você também pode escolher **Conversar** para falar apenas sobre ela.

O áudio usa o microfone e o alto-falante do relógio ou, se houver, fones Bluetooth conectados. A sessão ao vivo funciona pelo app do celular pareado. Se o celular não estiver conectado, o relógio mostra **Celular não conectado** e não inicia a conversa.

Conversar no relógio não conta como visualizar um rascunho na tela. Para ler um, abra-o no celular ou computador.

O envio segue exatamente as mesmas regras: os rascunhos são lidos na íntegra, com todos os Cc, Bcc, assuntos, arquivos e textos; é preciso confirmar claramente; **Desfazer** aparece com uma contagem regressiva na tela do relógio e também por voz; e rascunhos longos demais ficam aguardando na tela. O relógio mostra **Ao vivo**, a tarefa atual, **Silenciar**, **Encerrar** e a contagem regressiva do último minuto. A conversa continua com a tela apagada e termina quando você diz tchau. Consulte [App de relógio para Wear OS](wear-os.md).

## Peça algo e confirme antes de enviar

Peça algo, como "escreva uma resposta dizendo que quinta funciona", e The Machine encaminha o pedido para o chat da tarefa como se você tivesse digitado. O chat segue as regras de sempre.

O chat também pode buscar informações, como o horário de funcionamento de uma loja. Ele mostra que está trabalhando e você pode continuar falando. Quando a resposta estiver pronta, The Machine conta para você e informa onde encontrou a informação.

Para enviar um rascunho, diga isso. The Machine lê o rascunho em voz alta (para quem vai, com todos os Cc e Bcc, o assunto, os arquivos e o texto) e pergunta algo como "Enviar esta resposta por e-mail para Sam?". Você pode estar com o celular no bolso. Dê uma confirmação clara, como "sim, envie", e o rascunho será enviado.

- Ela envia exatamente o rascunho que leu. Se deixar de fora alguém, um Cc ou Bcc, um arquivo, um valor, um "não" ou o destino de um link, nada é enviado e ela informa o que faltou. Se isso acontecer duas vezes, o rascunho fica aguardando na tela. Se o rascunho mudar, ela lê e pergunta de novo.
- Rascunhos longos demais para ler em voz alta (mais de 4,000 caracteres ou mais de 20 pessoas) ficam aguardando na tela. Uma pergunta sem resposta expira depois de 3 minutos.
- Qualquer resposta que não seja uma confirmação clara não envia nada. A confirmação precisa responder à pergunta sobre o envio: dizer sim para "Quer que eu leia de novo?" não envia.
- Um rascunho que você já viu ou ouviu não é lido de novo. Ela só pergunta algo como "Enviar para Pat?".
- O mesmo vale para outras etapas de uma tarefa: adicionar eventos, convidar pessoas ou alterar uma issue do Linear. A conversa explica o que vai acontecer, e uma confirmação pode valer para várias ações.
- "O que eu enviei?" faz com que ela leia a mensagem enviada.
- Algumas coisas ainda precisam ser feitas na tela, como fazer login, enviar um formulário ou encaminhar algo para uma pessoa da equipe. A conversa avisa antes, e o botão fica no cartão.
- Diga "envie todos os que estão prontos" e ela lista todas as pessoas em uma única pergunta. Uma confirmação envia tudo.
- Depois da confirmação, a conversa mostra **Desfazer** com uma contagem regressiva. Toque nele ou diga "desfazer" ou "espere".
- Depois do envio, a conversa diz "Enviado." e a tarefa mostra **Enviado para** aquela pessoa, com o horário. Se o envio falhar, a conversa explica o motivo. Pergunte "foi enviado?" quando quiser: ela confere, sem adivinhar.

Tocar em **Aprovar** também funciona.

Diga "fazer" para iniciar o trabalho de The Machine na tarefa, como em **Fazer**. Diga "relatar um bug" para enviar um relatório de bug, como em **Relatar um bug** na Ajuda.

## Escolha uma voz

Em **Configurações**, **Geral**, na seção **Entrada por voz**, escolha uma **Voz** e toque em reproduzir para ouvi-la. **Cedar** é a voz padrão. A voz Cove do ChatGPT não está disponível.

## Um registro no chat

Tudo o que é dito aparece no chat da tarefa, sob uma linha **Conversa ao vivo**, para você consultar depois.

**Pratique por voz** em um resumo de reunião (uma versão de prévia, desativada por padrão) é a exceção: você ensaia com uma outra pessoa simulada, nada é salvo e não é possível fazer buscas nem enviar ([Calendário](calendar.md)).

## O que você precisa

Em uma Machine hospedada por nós, Conversar ao vivo funciona com qualquer IA, e você tem 60 minutos por mês incluídos.

- Na primeira vez, ela pergunta se pode enviar seu áudio para o Microsoft Azure.
- **Configurações**, **Geral**, **Entrada por voz** mostra quantos minutos restam, e a conversa avisa quando faltam 10.
- Os minutos são renovados no dia 1. Até lá, você ainda pode usar o microfone em um chat.
- Com sua própria chave de API da OpenAI, Conversar continua usando sua chave quando os minutos incluídos acabam. A OpenAI cobra por minuto, e a barra informa isso.

No seu próprio computador, sua Machine precisa de uma destas opções:

- Um login do ChatGPT: incluído nos planos que oferecem esse recurso.
- Uma chave de API da OpenAI: a OpenAI cobra por minuto, e a barra informa isso. Se tiver as duas opções, sua Machine usa a chave.

**Configurações**, **Geral**, **Entrada por voz** mostra se Conversar ao vivo está pronto. Sem OpenAI, a onda não aparece. Depois de reiniciar ou fazer login novamente, pode levar um ou dois minutos para voltar. O áudio vai direto do navegador para a OpenAI ou, durante os minutos incluídos, para o Microsoft Azure.

## Quando não funciona

- **O microfone está bloqueado**: permita o acesso ao microfone para este site nas configurações do navegador.
- **O microfone está desativado para The Machine**: no app para computador, ative-o nas configurações do computador. No Mac: Ajustes do Sistema, Privacidade e Segurança, Microfone.
- **Não foi possível iniciar o microfone**: outro app pode estar usando o microfone. Feche esse app e tente de novo.
- **Não foi possível iniciar Conversar ao vivo**: confira seu login do ChatGPT ou sua chave da OpenAI e tente de novo.
- **A conversa demorou demais para começar** ou a IA da sua Machine **não está respondendo**: tente de novo em um minuto.
- **Conversar ao vivo perdeu a conexão**: comece de novo. O que foi dito continua no chat.
- Se ela disser que não consegue entender o que você diz, confira o microfone ou digite no chat.
