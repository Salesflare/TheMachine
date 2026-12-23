---
title: Converse ao vivo
area: cards
summary: Uma conversa por voz com The Machine sobre uma tarefa, usando a voz da OpenAI. Funciona no chat da tarefa e só envia um rascunho depois que você confirma.
covers: talk-live
code: talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: bd93e33210c14fbd
---
## Comece uma conversa

No chat de uma tarefa, toque na onda ao lado do microfone e permita o acesso ao microfone, se solicitado. Quando a barra mostrar **Ao vivo**, fale como se estivesse em uma ligação. The Machine responde em voz alta. Fale por cima para interromper.

Ela conhece esta tarefa: as mensagens, o rascunho e o chat. Também pode consultar suas outras tarefas. Diga "marque como feita", "adie até amanhã às 9" ou "não precisa" para que ela faça isso. Diga "não, não era isso" logo depois para desfazer. Os horários seguem o fuso horário definido em [Horário de trabalho](work-hours.md).

Ela escuta no idioma do app e nos idiomas listados pelo navegador. Tosse, ruídos e outros idiomas não recebem resposta e não aparecem na transcrição.

A barra tem **Silenciar** e **Encerrar**. Diga tchau para encerrar a conversa automaticamente. Uma conversa dura até 10 minutos, com uma contagem regressiva no último minuto. Comece de novo para continuar.

## Converse sobre todas as suas tarefas

Toque em **Conversa** na barra lateral (no menu, no celular). The Machine diz quantas tarefas estão pendentes e percorre uma por uma as tarefas em **Para você**, na ordem em que aparecem na lista. Ela avisa quando uma tarefa marcada como **Preparando…** estiver pronta.

A conversa tem uma página própria: a tarefa atual fica no topo, com o rascunho e **Abrir o chat**.

Peça para ela ler um rascunho, alterá-lo, adiá-lo, marcá-lo como feito ou ir para a próxima tarefa. O que você disser sobre uma tarefa vai para o chat dela. Ela menciona novas tarefas quando há uma pausa. Diga "adicione uma tarefa para..." para incluir uma sem perder seu lugar.

Ao limpar spam ou newsletters, ela resume cada e-mail em poucas palavras e pergunta o que fazer. Responda como faria com uma pessoa: "todo o spam", "mantenha o segundo" ou "pular" para deixar como está. Ela repete suas escolhas e só as salva depois de um sim claro, como **Salvar escolhas**. Nada muda antes disso.

Se uma etapa não puder ser feita por voz, como Manter ou Cancelar em assinaturas, fazer login ou copiar um rascunho, ela avisa que você precisa usar a tela e passa para a próxima. Marcar como feito e adiar continuam funcionando.

Pergunte sobre uma pessoa, organização, projeto, reunião ou promessa para que ela pesquise e mostre as informações. Ela pode ler o que veio antes e depois de uma mensagem ou listar mensagens por remetente e data. Também pode descartar, renomear ou reabrir tarefas, inclusive as que estão em **Feito / descartado**. Para qualquer outra coisa, ela encaminha a pergunta para o chat de uma nova tarefa e conta a resposta.

Ela se lembra das conversas anteriores com você. Pergunte "o que decidi sobre o encontro da equipe fora do escritório?" para saber a resposta e quando você disse isso. Só a Conversa na barra lateral faz isso.

Você pode usar outras páginas enquanto isso: a barra fica na parte inferior e **Conversa** leva você de volta. Essa conversa dura até 30 minutos. Ela continua em segundo plano em computadores e no Android. No iPhone, para quando o app sai da tela.

Recarregar ou fechar a página encerra a Conversa. Se ela ainda estiver aberta em outro dispositivo, escolha **Encerrar e começar aqui**.

## No relógio

Em um relógio Wear OS pareado, **Conversa** na tela principal, o bloco **Conversa** ou o botão do assistente, acionado com um toque longo no relógio (depois das [respostas instantâneas](wear-os.md#instant-answers)), inicia a Conversa completa da barra lateral. Ela percorre **Para você** tarefa por tarefa e cuida de rascunhos, pesquisas, conversas anteriores, pedidos para "fazer" e para "relatar um bug". Ao abrir qualquer tarefa no relógio, você também pode escolher **Conversa** para falar apenas sobre ela.

O áudio usa o microfone e o alto-falante do relógio ou, se houver, fones Bluetooth conectados. A sessão ao vivo funciona pelo app do celular pareado. Se o celular não estiver conectado, o relógio mostra **Celular não conectado** e não inicia a conversa.

Conversar pelo relógio não conta como visualizar um rascunho na tela. Para ler um rascunho, abra-o no celular ou computador.

O envio segue exatamente as mesmas regras: os rascunhos são lidos na íntegra, incluindo todos os campos Cc e Bcc, o assunto, os arquivos e o texto. É preciso confirmar com um sim claro. A contagem regressiva de **Desfazer** aparece na tela do relógio e também pode ser acompanhada por voz. Rascunhos longos demais ficam aguardando na tela. O relógio mostra **Ao vivo**, a tarefa atual, **Silenciar**, **Encerrar** e a contagem regressiva do último minuto. A conversa continua com a tela apagada e termina quando você diz tchau. Consulte [App para relógios Wear OS](wear-os.md).

## Peça o que precisa e confirme antes de enviar

Peça algo, como "escreva uma resposta dizendo que quinta-feira funciona", e The Machine envia o pedido ao chat da tarefa como se você tivesse digitado. O chat segue as regras de sempre.

O chat também pode pesquisar informações, como o horário de funcionamento de uma loja. Ele mostra que está trabalhando, e você pode continuar conversando. Quando a resposta estiver pronta, The Machine conta para você e diz onde encontrou as informações.

Para enviar um rascunho, peça isso. The Machine lê o conteúdo em voz alta (os destinatários, incluindo todos os campos Cc e Bcc, o assunto, os arquivos e o texto) e pergunta, por exemplo: "Enviar esta resposta por e-mail para Sam?". Você pode deixar o celular no bolso. Diga sim claramente, como "sim, envie", para enviar o rascunho.

- Ela envia exatamente o rascunho que leu. Se deixar de fora uma pessoa, um campo Cc ou Bcc, um arquivo, um valor, um "não" ou o destino de um link, nada será enviado e ela dirá o que faltou. Se isso acontecer duas vezes, o rascunho ficará aguardando na tela. Se o rascunho mudar, ela o lê e pede confirmação novamente.
- Um rascunho longo demais para ler em voz alta (mais de 4.000 caracteres ou mais de 20 pessoas) fica aguardando na tela. Uma pergunta sem resposta expira depois de 3 minutos.
- Sem um sim claro, nada é enviado.
- Um rascunho que você já viu ou ouviu não é lido novamente. Ela apenas pergunta, por exemplo: "Enviar para Pat?".
- O mesmo vale para outras etapas de uma tarefa: adicionar eventos, convidar pessoas ou alterar um issue no Linear. A Conversa diz o que vai acontecer, e um único sim pode confirmar várias ações.
- "O que eu enviei?" faz com que ela leia a mensagem enviada.
- Algumas coisas ainda precisam ser feitas na tela, como entrar em uma conta, enviar um formulário ou passar algo para um colega de equipe. A Conversa avisa antes, e o botão fica no cartão da tarefa.
- Diga "envie todos os que estão prontos" para que ela diga os nomes de todos em uma única pergunta. Um sim envia todos.
- Depois que você confirma, a Conversa mostra **Desfazer** com uma contagem regressiva. Toque no botão ou diga "desfazer" ou "espere".
- Depois do envio, a Conversa diz "Enviado." e a tarefa mostra **Enviado para** aquela pessoa, com o horário. Se o envio falhar, a Conversa explica o motivo. Pergunte "foi enviado?" quando quiser: ela verifica, sem adivinhar.

Você também pode tocar em **Aprovar**.

Diga "faça" para iniciar The Machine na tarefa, como ao tocar em **Fazer**. Diga "relate um bug" para enviar um relatório de bug, como ao tocar em **Relatar um bug** na Ajuda.

## Escolha uma voz

Em **Configurações**, **Geral**, na seção **Entrada por voz**, escolha uma **Voz** e toque em reproduzir para ouvi-la. **Cedar** é a voz padrão. A voz Cove do ChatGPT não está disponível.

## Um registro no chat

Tudo o que for dito aparece no chat da tarefa, abaixo de uma linha **Conversa ao vivo**, para você consultar depois.

**Pratique por voz** em um briefing de reunião (uma prévia inicial, desativada por padrão) é uma exceção: você ensaia com uma outra pessoa simulada. Nada fica salvo e não é possível fazer pesquisas nem enviar nada ([Calendário](calendar.md)).

## O que você precisa

A conversa ao vivo usa a voz da OpenAI, então sua Machine precisa de uma destas opções:

- Uma conta do ChatGPT: incluída nos planos que oferecem esse recurso.
- Uma chave de API da OpenAI: a OpenAI cobra por minuto, e a barra informa isso. Se você tiver as duas opções, sua Machine usa a chave.

**Configurações**, **Geral** e **Entrada por voz** mostram se a Conversa ao vivo está pronta. Sem a OpenAI, a onda não aparece. O áudio vai direto do navegador para a OpenAI.

## Quando não funciona

- **O microfone está bloqueado**: permita o acesso ao microfone para este site nas configurações do navegador.
- **O microfone está desativado para The Machine**: no app para computador, ative-o nas configurações do computador. No Mac: Ajustes do Sistema, Privacidade e Segurança, Microfone.
- **Não foi possível iniciar o microfone**: outro app pode estar usando-o. Feche esse app e tente novamente.
- **Não foi possível iniciar a Conversa ao vivo**: confira se você entrou na sua conta do ChatGPT ou se a chave da OpenAI está correta e tente novamente.
- **A Conversa demorou demais para iniciar** ou a IA na sua Machine **não está respondendo**: tente novamente em um minuto.
- **A Conversa ao vivo perdeu a conexão**: comece de novo. O que foi dito continua no chat.
- Se ela disser que não entendeu o que você falou, confira o microfone ou escreva no chat.
