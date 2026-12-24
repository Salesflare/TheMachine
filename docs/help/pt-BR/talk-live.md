---
title: Converse ao vivo
area: cards
summary: Uma conversa por voz com The Machine sobre uma tarefa, usando a voz da OpenAI. Funciona no chat da tarefa e só envia um rascunho depois que você confirma.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 30b3d0a0ded33ef8
---
## Comece uma conversa

No chat de uma tarefa, toque na onda ao lado do microfone e permita o acesso ao microfone, se solicitado. Quando a barra mostrar **Ao vivo**, fale como se estivesse em uma ligação. The Machine responde em voz alta. Fale por cima para interromper.

Ela conhece esta tarefa: as mensagens, o rascunho e o chat dela, e pode consultar suas outras tarefas. Diga "marque como concluída", "adie até amanhã às 9" ou "não precisa" para que ela faça isso. Diga "não, não era isso" logo em seguida para desfazer. Os horários seguem o fuso horário do seu [Horário de trabalho](work-hours.md).

Ela escuta no idioma do app e nos idiomas listados pelo seu navegador. Tosse, ruído e outros idiomas não recebem resposta e não entram na transcrição.

A barra tem **Silenciar** e **Encerrar**. Diga tchau e a conversa termina sozinha. A conversa dura até 10 minutos, com uma contagem regressiva no último minuto. Comece outra para continuar.

## Converse sobre todas as suas tarefas

Toque em **Conversa** na barra lateral (no menu do celular). The Machine diz quantas tarefas estão pendentes e percorre, uma por uma, as tarefas em **Para você**, na ordem em que aparecem na lista. Ela avisa quando uma tarefa marcada como **Preparando…** fica pronta.

A conversa tem uma página própria: a tarefa em que ela está aparece no topo, com o rascunho e **Abrir o chat**.

Peça para ela ler um rascunho, alterá-lo, adiá-lo, marcá-lo como concluído ou passar para o próximo. O que você disser sobre uma tarefa vai para o chat dela. The Machine menciona tarefas novas quando há uma pausa. Diga "adicione uma tarefa para..." para incluir uma sem perder de onde estava.

Ao limpar spam ou newsletters, ela resume cada e-mail em poucas palavras e pergunta o que fazer. Responda como responderia a uma pessoa: "tudo é spam", "mantenha o segundo" ou "pule" para deixá-lo como está. Ela repete suas escolhas e só as salva depois de um sim claro, como **Salvar escolhas**. Nada muda antes disso.

Se uma etapa não puder ser feita por voz, como **Manter** ou **Cancelar** em assinaturas, fazer login ou copiar um rascunho, ela avisa que você precisa usar a tela e passa para a próxima. Marcar como concluída e adiar continuam funcionando.

Pergunte sobre uma pessoa, organização, projeto, reunião ou promessa, e ela pesquisa e mostra as informações. Ela pode ler o que veio logo antes e depois de uma mensagem ou listar mensagens por remetente e horário. Também pode descartar, renomear ou reabrir tarefas, inclusive as que estão em **Feito / descartado**. Para qualquer outra coisa, ela encaminha a pergunta para o chat de uma nova tarefa e conta a resposta.

Ela se lembra das conversas anteriores com você. Pergunte "o que decidi sobre o encontro da equipe?" e ela conta, incluindo quando você disse isso. Só a Conversa na barra lateral faz isso.

Você pode usar outras páginas enquanto isso: a barra continua na parte inferior, e **Conversa** leva você de volta. Essa conversa dura até 30 minutos. Ela continua em segundo plano em computadores e Android. No iPhone, para quando o app sai da tela.

Atualizar ou fechar a página encerra a Conversa. Se ela ainda estiver aberta em outro dispositivo, escolha **Encerrar e começar aqui**.

## No relógio

Em um relógio Wear OS pareado, **Conversa** na tela principal, o bloco **Conversa** ou o botão do assistente, acionado com um toque longo (depois das [respostas instantâneas](wear-os.md#instant-answers)), inicia a Conversa completa da barra lateral: ela percorre **Para você** uma tarefa de cada vez e cuida de rascunhos, consultas, conversas anteriores, "fazer" e "relatar um bug". Ao abrir uma tarefa no relógio, você também pode iniciar a **Conversa** só para aquela tarefa.

O áudio usa o microfone e o alto-falante do relógio ou, quando conectados, fones de ouvido Bluetooth. A sessão ao vivo acontece no app do celular pareado. Se o celular não estiver conectado, o relógio mostra **Celular não conectado** e não inicia a conversa.

Conversar pelo relógio não conta como visualizar um rascunho na tela. Para ler um rascunho, abra-o no celular ou computador.

O envio segue exatamente as mesmas regras: os rascunhos são lidos na íntegra, incluindo cada Cc, Bcc, assunto, arquivo e texto; é necessário um sim claro; **Desfazer** aparece com uma contagem regressiva na tela do relógio e por voz; e rascunhos longos demais ficam aguardando na tela. O relógio mostra **Ao vivo**, a tarefa atual, **Silenciar**, **Encerrar** e a contagem regressiva do último minuto. A conversa continua com a tela apagada e termina quando você diz tchau. Veja o [App de relógio para Wear OS](wear-os.md).

## Peça o que quiser e confirme antes de enviar

Peça algo, como "escreva uma resposta dizendo que quinta-feira funciona", e The Machine envia o pedido para o chat da tarefa como se você tivesse digitado. O chat segue as regras de sempre.

O chat também pode pesquisar informações, como o horário de funcionamento de uma loja. Ele mostra que está trabalhando, e você pode continuar conversando. Quando a resposta estiver pronta, The Machine conta para você e diz onde encontrou a informação.

Para enviar um rascunho, peça o envio. The Machine lê o rascunho em voz alta (para quem vai, incluindo cada Cc e Bcc, o assunto, os arquivos e o texto) e pergunta algo como "Enviar esta resposta para Sam por e-mail?". Você pode deixar o celular no bolso. Diga sim claramente, como "sim, envie", e o rascunho será enviado.

- Ela envia exatamente o rascunho que leu. Se deixar de fora alguém, um Cc ou Bcc, um arquivo, um valor, um "não" ou o destino de um link, nada é enviado e ela diz o que faltou. Se isso acontecer duas vezes, o rascunho fica aguardando na tela. Se o rascunho mudar, ela lê e pergunta de novo.
- Rascunhos longos demais para ler em voz alta (mais de 4.000 caracteres ou mais de 20 pessoas) ficam aguardando na tela. Uma pergunta expira se você não responder em até 3 minutos.
- Sem um sim claro, nada é enviado.
- Um rascunho que você já viu ou ouviu não é lido de novo. Ela só pergunta algo como "Envio para Pat?".
- O mesmo vale para outras etapas de uma tarefa: adicionar eventos, convidar pessoas ou alterar um issue no Linear. A Conversa diz o que vai acontecer, e um único sim pode confirmar várias ações.
- "O que eu enviei?" faz com que ela leia a mensagem enviada.
- Algumas coisas ainda exigem o uso da tela, como fazer login, enviar um formulário ou passar a tarefa para um colega. A Conversa avisa antes, e o botão fica no cartão da tarefa.
- Diga "envie todos os que estão prontos" e ela menciona todos em uma única pergunta. Um sim envia todos.
- Depois que você confirma, a Conversa mostra **Desfazer** com uma contagem regressiva. Toque nele ou diga "desfazer" ou "espera".
- Depois do envio, a Conversa diz "Enviado." e a tarefa mostra **Enviado para** aquela pessoa, com o horário. Se o envio falhar, ela explica o motivo. Pergunte "foi enviado?" quando quiser: ela confere, sem adivinhar.

Tocar em **Aprovar** também funciona.

Diga "faça" para iniciar The Machine na tarefa, como ao tocar em **Fazer**. Diga "relatar um bug" para enviar um relatório de bug, como em **Relatar um bug** na Ajuda.

## Escolha uma voz

Em **Configurações**, **Geral**, na seção **Entrada por voz**, escolha uma **Voz** e toque em reproduzir para ouvi-la. **Cedar** é a opção padrão. A voz Cove do ChatGPT não está disponível.

## Registro no chat

Tudo o que for dito aparece no chat da tarefa, abaixo de uma linha **Conversa ao vivo**, para você consultar depois.

**Pratique por voz** em um briefing de reunião (uma versão inicial de prévia, desativada por padrão) é a exceção: você ensaia com uma outra pessoa simulada, nada é salvo, e não é possível pesquisar nem enviar ([Calendário](calendar.md)).

## O que você precisa

A Conversa ao vivo usa a voz da OpenAI, então sua Machine precisa de uma destas opções:

- Um login do ChatGPT: incluído nos planos que oferecem esse recurso.
- Uma chave de API da OpenAI: a OpenAI cobra por minuto, e a barra informa isso. Se você tiver as duas opções, sua Machine usa a chave.

**Configurações**, **Geral**, **Entrada por voz** mostra se a Conversa ao vivo está pronta. Sem a OpenAI, o ícone de onda não aparece. O áudio vai direto do seu navegador para a OpenAI.

## Quando não funciona

- **O microfone está bloqueado**: permita o acesso ao microfone para este site nas configurações do navegador.
- **O microfone está desativado para The Machine**: no app para computador, ative-o nas configurações do computador. No Mac: Ajustes do Sistema, Privacidade e Segurança, Microfone.
- **Não foi possível iniciar o microfone**: outro app pode estar usando o microfone. Feche esse app e tente de novo.
- **Não foi possível iniciar a Conversa ao vivo**: confira seu login do ChatGPT ou sua chave da OpenAI e tente de novo.
- **A Conversa demorou demais para iniciar** ou a IA da sua Machine **não está respondendo**: tente de novo em um minuto.
- **A Conversa ao vivo perdeu a conexão**: inicie outra vez. O que foi dito continua no chat.
- Se ela disser que não conseguiu entender suas palavras, confira o microfone ou digite no chat.
