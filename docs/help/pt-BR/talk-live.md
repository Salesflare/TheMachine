---
title: Converse ao vivo
area: cards
summary: Uma conversa por voz com a The Machine sobre uma tarefa, usando a voz da OpenAI. Funciona no chat da tarefa e só envia um rascunho depois que você confirma.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 99c9722a23f544dd
---
## Comece uma conversa

No chat de uma tarefa, toque na onda ao lado do microfone e permita o acesso ao microfone, se solicitado. Quando a barra mostrar **Ao vivo**, fale como se estivesse em uma ligação. A The Machine responde em voz alta. Fale por cima para interrompê-la.

Ela conhece esta tarefa: as mensagens, o rascunho e o chat. Também pode consultar suas outras tarefas. Diga “marque como feito”, “adie até amanhã às 9” ou “não precisa” para que ela faça isso. Diga “não, não era isso” logo em seguida para desfazer. Os horários seguem o fuso horário do seu [Horário de trabalho](work-hours.md).

Ela ouve no idioma do app e nos idiomas listados pelo navegador. Tosse, ruído e outros idiomas não recebem resposta nem aparecem na transcrição.

A barra tem **Silenciar** e **Encerrar**. Diga “tchau” para encerrar a conversa. Cada conversa dura até 10 minutos, com uma contagem regressiva no último minuto. Comece outra para continuar.

## Converse sobre todas as suas tarefas

Toque em **Converse** na barra lateral (no menu, se estiver no celular). A The Machine diz quantas tarefas estão esperando e percorre as tarefas em **Para você**, uma por uma, na ordem em que aparecem na lista. Ela avisa quando uma tarefa marcada como **Preparando…** fica pronta.

A conversa tem uma página própria: a tarefa em que ela está aparece no topo, com o rascunho e **Abrir o chat**.

Peça para ela ler um rascunho, alterá-lo, adiá-lo, marcá-lo como feito ou ir para a próxima tarefa. O que você disser sobre uma tarefa vai para o chat dela. A The Machine menciona novas tarefas quando há uma pausa. Diga “adicione uma tarefa para...” para incluir uma sem perder seu lugar.

Ao limpar spam ou newsletters, ela resume cada e-mail em poucas palavras e pergunta o que fazer. Responda como responderia a uma pessoa: “todo o spam”, “mantenha o segundo” ou “pular” para deixá-lo como está. Ela repete suas escolhas e só as salva depois de uma confirmação clara, como **Salvar escolhas**. Nada muda antes disso.

Se ela não puder fazer algo por voz, como tocar em Manter ou Cancelar em assinaturas, fazer login ou copiar um rascunho, ela avisa que é preciso fazer isso na tela e continua. Marcar como feito e adiar continuam funcionando.

Pergunte sobre uma pessoa, organização, projeto, reunião ou promessa. Ela pesquisa e mostra o resultado. Pode ler o que veio logo antes e depois de uma mensagem ou listar mensagens por remetente e data. Também pode descartar, renomear ou reabrir tarefas, inclusive as que estão em **Feito / descartado**. Para qualquer outra coisa, ela encaminha a pergunta para o chat de uma nova tarefa e conta a resposta.

Ela se lembra das conversas anteriores com você. Pergunte “o que decidi sobre o encontro fora do escritório?” para saber o que decidiu e quando. Só o Converse na barra lateral faz isso.

Enquanto isso, você pode usar outras páginas: a barra continua na parte de baixo, e **Converse** leva você de volta. Essa conversa dura até 30 minutos. Ela continua em segundo plano em computadores e no Android. No iPhone, para quando o app sai da tela.

## No seu relógio

Em um relógio Wear OS pareado, **Converse** na tela principal, o bloco **Converse** ou o botão do assistente do relógio, se mantido pressionado, inicia a conversa completa da barra lateral: ela percorre as tarefas em **Para você** uma por uma e cuida de rascunhos, pesquisas, conversas anteriores, “faça isso” e “relate um bug”. Ao abrir uma tarefa no relógio, você também pode escolher **Converse** para falar só sobre ela.

O áudio usa o microfone e o alto-falante do relógio ou, se estiverem conectados, fones Bluetooth. A sessão ao vivo funciona pelo app do celular pareado. Se o celular não estiver conectado, o relógio mostra **Celular não conectado** e não inicia a conversa.

O envio segue exatamente as mesmas regras: os rascunhos são lidos na íntegra, incluindo todos os campos Cc e Bcc, o assunto, os arquivos e o texto. É preciso confirmar claramente. **Desfazer** mostra uma contagem regressiva na tela do relógio e por voz. Rascunhos longos demais ficam aguardando na tela. O relógio mostra **Ao vivo**, a tarefa atual, **Silenciar**, **Encerrar** e a contagem regressiva do último minuto. A conversa continua com a tela apagada e termina quando você se despede. Consulte [App da The Machine para Wear OS](wear-os.md).

## Peça algo e confirme antes de enviar

Peça algo, como “escreva uma resposta dizendo que quinta-feira funciona”, e a The Machine envia o pedido para o chat da tarefa como se você tivesse digitado. O chat segue as regras de sempre.

O chat também pode pesquisar informações, como o horário de funcionamento de uma loja. Ele mostra que está trabalhando, e você pode continuar conversando. Quando a resposta estiver pronta, a The Machine conta a resposta e onde a encontrou.

Para enviar um rascunho, diga que quer enviá-lo. A The Machine lê o conteúdo em voz alta (para quem vai, incluindo todos os campos Cc e Bcc, o assunto, os arquivos e o texto) e pergunta algo como “Enviar esta resposta por e-mail para Sam?”. Você pode fazer isso com o celular no bolso. Confirme claramente, por exemplo, dizendo “sim, envie”, e o rascunho será enviado.

- Ela envia exatamente o rascunho que leu. Se deixar de mencionar alguém, um campo Cc ou Bcc, um arquivo, um valor, um “não” ou o destino de um link, nada será enviado e ela dirá o que faltou. Se isso acontecer duas vezes, o rascunho ficará aguardando na tela. Se o rascunho mudar, ela o lê e pede confirmação de novo.
- Rascunhos longos demais para ler em voz alta, com mais de 4.000 caracteres ou mais de 20 pessoas, ficam aguardando na tela. Uma pergunta expira se você não responder em até 3 minutos.
- Sem uma confirmação clara, nada é enviado.
- Um rascunho que você já viu ou ouviu não é lido de novo. Ela só pergunta, por exemplo, “Enviar para Pat?”.
- Diga “envie todos os que estão prontos” e ela menciona todas as pessoas em uma única pergunta. Uma confirmação envia todos.
- Depois da confirmação, o Converse mostra **Desfazer** com uma contagem regressiva. Toque nessa opção ou diga “desfazer” ou “espere”.
- Depois do envio, o Converse diz “Enviado.” e a tarefa mostra **Enviado para** aquela pessoa, com o horário. Se o envio falhar, o Converse explica o motivo. Pergunte “foi enviado?” a qualquer momento: ela verifica, sem adivinhar.

Tocar em **Aprovar** também funciona.

Diga “faça isso” para iniciar a The Machine na tarefa, como em **Fazer**. Diga “relate um bug” para enviar um relatório de bug, como em **Relatar um bug** na Ajuda.

## Escolha uma voz

Em **Configurações**, **Geral**, em **Entrada por voz**, escolha uma **Voz** e toque em reproduzir para ouvi-la. **Cedar** é a voz padrão. A voz Cove do ChatGPT não está disponível.

## Um registro no chat

Tudo o que for dito aparece no chat da tarefa, abaixo de uma linha **Conversa ao vivo**, para você consultar depois.

## O que você precisa

A conversa ao vivo usa a voz da OpenAI, então sua Machine precisa de uma destas opções:

- Uma conta do ChatGPT: incluída nos planos que oferecem esse recurso.
- Uma chave de API da OpenAI: a OpenAI cobra por minuto, e a barra mostra isso. Se você tiver as duas opções, sua Machine usa a chave.

**Configurações**, **Geral**, **Entrada por voz** mostra se o Converse ao vivo está pronto. Sem a OpenAI, a onda não aparece. O áudio vai do navegador direto para a OpenAI.

## Quando não funciona

- **O microfone está bloqueado**: permita o acesso ao microfone para este site nas configurações do navegador.
- **O microfone está desativado para a The Machine**: no app para computador, ative-o nas configurações do computador. No Mac: Ajustes do Sistema, Privacidade e Segurança, Microfone.
- **Não foi possível iniciar o microfone**: talvez outro app esteja usando-o. Feche esse app e tente de novo.
- **Não foi possível iniciar a conversa ao vivo**: confira sua conta do ChatGPT ou sua chave da OpenAI e tente de novo.
- **A conversa demorou demais para começar** ou a IA na sua Machine **não está respondendo**: tente de novo em um minuto.
- **A conversa ao vivo perdeu a conexão**: comece de novo. O que foi dito continua no chat.
- Se ela disser que não entendeu o que você falou, confira o microfone ou digite no chat.
