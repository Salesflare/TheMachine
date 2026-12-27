---
title: Conversa ao vivo
area: cards
summary: Uma conversa por voz com a The Machine sobre uma tarefa, usando a voz da OpenAI. Funciona no chat da tarefa e só envia um rascunho depois que você confirma.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 0dc851a2fcac51b7
---
## Começar uma conversa

No chat de uma tarefa, toque na onda ao lado do microfone e permita o acesso ao microfone, se solicitado. Quando a barra mostrar **Ao vivo**, fale como se estivesse em uma ligação. A The Machine responde em voz alta. Fale por cima dela para interromper.

Ela conhece esta tarefa: as mensagens, o rascunho e o chat. Também pode consultar suas outras tarefas. Diga "marque como concluída", "adie até amanhã às 9" ou "não precisa" para ela fazer isso. Diga "não, não era isso" logo depois para desfazer. "Amanhã" significa o dia seguinte, mesmo que seja fim de semana, e ela informa em que dia a tarefa volta. Os horários seguem o fuso horário do seu [Horário de trabalho](work-hours.md).

Ela entende o idioma do app e os idiomas listados pelo navegador. Em uma Machine hospedada com a voz mais recente, ela fala um idioma: o definido em Entrada por voz ou, se não houver, o do app. Peça outro idioma para ela trocar. Tosse, ruídos e outros idiomas não recebem resposta nem aparecem na transcrição.

A barra tem as opções **Silenciar** e **Encerrar**. Diga tchau para encerrar automaticamente. A conversa dura até 10 minutos, com uma contagem regressiva no último minuto. Comece outra para continuar.

## Conversar sobre todas as suas tarefas

Toque em **Conversa ao vivo** na barra lateral (no menu, no celular). A The Machine informa quantas tarefas estão esperando e percorre, uma por uma, as que estão em **Para você**, na ordem exibida na lista. Ela avisa quando uma tarefa marcada como **Preparando…** fica pronta.

A conversa tem uma página própria: a tarefa atual fica na parte de cima, com o rascunho e a opção **Abrir o chat**. Enquanto sua Machine trabalha nessa tarefa, o robô mostra o que está fazendo na parte de baixo, por exemplo, "Escrevendo o rascunho".

Peça para ela ler um rascunho, alterá-lo, adiá-lo, marcá-lo como concluído ou passar para o próximo. O que você disser sobre uma tarefa vai para o chat dela. Ela menciona as novas tarefas durante uma pausa. Diga "adicione uma tarefa para..." para incluir uma sem perder seu lugar.

Ao limpar spam ou newsletters, ela resume cada e-mail em poucas palavras e pergunta o que fazer. Responda como responderia a uma pessoa: "tudo é spam", "mantenha o segundo" ou "pular" para deixar como está. Ela repete suas escolhas e só as salva depois de um sim claro, por exemplo, com **Salvar escolhas**. Nada muda antes disso.

Se uma etapa não puder ser feita por voz, como Manter ou Cancelar em assinaturas, fazer login ou copiar um rascunho, ela avisa que é preciso usar a tela e passa para a próxima. Marcar como concluída e adiar continuam funcionando.

Pergunte sobre uma pessoa, organização, projeto, reunião ou promessa. Ela pesquisa e mostra as informações. Também pode ler as mensagens enviadas logo antes e depois de uma mensagem, ou listar mensagens por remetente e data. Ela também pode descartar, renomear ou reabrir tarefas, inclusive as que estão em **Feito / descartado**. Para qualquer outra coisa, ela encaminha a pergunta para o chat de uma nova tarefa e informa a resposta.

Ela se lembra das conversas anteriores com você. Pergunte "o que decidi sobre o encontro fora do escritório?" para saber o que decidiu e quando disse isso. Isso só funciona em **Conversa ao vivo** na barra lateral.

Enquanto isso, você pode usar outras páginas: a barra continua na parte de baixo e **Conversa ao vivo** leva você de volta. Essa conversa dura até 30 minutos. Ela continua em segundo plano em computadores e no Android. No iPhone, para quando o app sai da tela.

Atualizar ou fechar a página encerra a conversa. Se ela ainda estiver aberta em outro dispositivo, escolha **Encerrar e começar aqui**.

## No relógio

Em um relógio Wear OS pareado, **Conversa ao vivo** na tela principal, o bloco **Conversa ao vivo** ou o botão de assistente do relógio, pressionado por alguns segundos (depois das [respostas instantâneas](wear-os.md#instant-answers)), inicia a conversa completa da barra lateral: ela percorre as tarefas em **Para você** uma por uma e cuida de rascunhos, pesquisas, conversas anteriores, pedidos para "fazer" e para "relatar um bug". Ao abrir qualquer tarefa no relógio, você também pode escolher **Conversa ao vivo** para falar apenas sobre ela.

O áudio usa o microfone e o alto-falante do relógio ou, se houver, os fones Bluetooth conectados. A sessão ao vivo funciona pelo app do celular pareado. Se o celular não estiver conectado, o relógio mostra **Telefone desconectado** e não inicia a conversa.

Conversar pelo relógio não conta como visualizar um rascunho na tela. Para ler um rascunho, abra-o no celular ou computador.

O envio segue exatamente as mesmas regras: os rascunhos são lidos por inteiro, incluindo todos os campos Cc e Bcc, o assunto, os arquivos e o texto. É preciso confirmar claramente. A contagem regressiva de **Desfazer** aparece na tela do relógio e também é falada. Rascunhos longos demais ficam aguardando na tela. O relógio mostra **Ao vivo**, a tarefa atual, **Silenciar**, **Encerrar** e a contagem regressiva do último minuto. A conversa continua com a tela apagada e termina quando você diz tchau. Consulte o [App de relógio para Wear OS](wear-os.md).

## Faça pedidos e confirme antes de enviar

Peça algo, como "escreva uma resposta dizendo que quinta-feira funciona", e a The Machine envia seu pedido ao chat da tarefa como se você tivesse digitado. O chat segue as regras de sempre.

O chat também pode pesquisar informações, como o horário de funcionamento de uma loja. Ele mostra que está trabalhando, e você pode continuar conversando. Quando a resposta estiver pronta, a The Machine conta o resultado e onde o encontrou.

Para enviar um rascunho, peça isso. A The Machine lê o conteúdo em voz alta, incluindo para quem vai, todos os campos Cc e Bcc, o assunto, os arquivos e o texto, e pergunta algo como "Enviar esta resposta por e-mail para Sam?". Você pode deixar o celular no bolso. Diga um sim claro, como "sim, pode enviar", e o rascunho será enviado.

- Ela envia exatamente o rascunho que leu. Se deixar de fora uma pessoa, alguém em Cc ou Bcc, um arquivo, um valor, um "não" ou o destino de um link, nada é enviado e ela informa o que faltou. Se isso acontecer duas vezes, o rascunho fica aguardando na tela. Se o rascunho mudar, ela lê e pergunta de novo.
- Rascunhos longos demais para ler em voz alta, com mais de 4.000 caracteres ou mais de 20 pessoas, ficam aguardando na tela. Uma pergunta expira se você não responder em até 3 minutos.
- Qualquer resposta que não seja um sim claro não envia nada. O sim precisa responder à pergunta sobre o envio, o evento ou a questão. Dizer sim para "Quer que eu leia de novo?" não faz nada.
- Um rascunho que você já viu ou ouviu não é lido de novo. Ela só pergunta algo como "Enviar para Pat?".
- O mesmo vale para outras etapas de uma tarefa: adicionar eventos, convidar pessoas ou alterar uma questão do Linear. A conversa diz o que vai acontecer, e um único sim pode confirmar várias ações.
- "O que eu enviei?" faz a leitura da mensagem enviada.
- Estas ações exigem a tela: a etapa final em um site, como enviar um formulário, fazer uma reserva, pagar ou aceitar os termos; fazer login; ou encaminhar algo a um colega de equipe. A conversa avisa, e o botão fica no cartão da tarefa. Pergunte por quê para saber o motivo.
- Eventos e questões podem ser criados por voz com a voz mais recente. Um evento em outro fuso horário fica aguardando na tela. Os outros são informados no seu horário.
- Para um evento ou uma questão, ela faz uma pergunta completa: o quê, quando, onde, a observação e quem. Se fizer a pergunta de outro jeito, ela pergunta mais uma vez. Depois, diz "Aprove este item na tela" e abre o item.
- Diga "envie todos os que estão prontos" para ela listar todos em uma pergunta. Um sim envia todos.
- Depois do sim, a conversa mostra **Desfazer** com uma contagem regressiva. Toque na opção ou diga "desfazer" ou "espera". Ela diz "Cancelado" quando tiver certeza ou avisa se já for tarde demais.
- Se a ligação terminar antes de a conversa saber se algo foi enviado, ela avisa. A tarefa também mostra essa informação.
- Depois do envio, a conversa diz "Enviado." e a tarefa mostra **Enviado para** aquela pessoa, com o horário. Se o envio falhar, ela explica o motivo. Pergunte "foi enviado?" quando quiser. Ela verifica e não tenta adivinhar.

Você também pode tocar em **Aprovar**.

Diga "faça" para iniciar a The Machine na tarefa, como em **Fazer**. Diga "relatar um bug" para enviar um relatório de bug, como em **Relatar um bug** na Ajuda.

## Escolher uma voz

Em **Configurações**, **Geral**, na opção **Entrada por voz**, escolha uma **Voz** e toque em reproduzir para ouvi-la. **Cedar** é a voz padrão. A voz Cove do ChatGPT não está disponível.

## Registro no chat

Tudo o que for dito aparece no chat da tarefa, abaixo de uma linha **Conversa ao vivo**, para você consultar depois.

## O que você precisa

Em uma Machine hospedada por nós, a conversa ao vivo funciona com qualquer IA e inclui 60 minutos por mês.

- Na primeira vez, ela pergunta se o áudio pode ser enviado para o Microsoft Azure.
- **Configurações**, **Geral**, **Entrada por voz** mostra quantos minutos restam. A conversa avisa quando restarem 10.
- Os minutos são renovados no dia 1º. Até lá, você ainda pode usar o microfone em um chat.
- Se você tiver sua própria chave de API da OpenAI, a conversa continua usando sua chave quando os minutos incluídos acabarem. A OpenAI cobra por minuto, e a barra informa isso.

No seu próprio computador, sua Machine precisa de uma destas opções:

- Um login do ChatGPT: incluído nos planos que oferecem esse recurso.
- Uma chave de API da OpenAI: a OpenAI cobra por minuto, e a barra informa isso. Se as duas opções estiverem disponíveis, sua Machine usa a chave.

**Configurações**, **Geral**, **Entrada por voz** mostra se a conversa ao vivo está pronta. Sem OpenAI, a onda não aparece. Depois de reiniciar ou fazer login de novo, pode levar um ou dois minutos para ela voltar. O áudio vai direto do navegador para a OpenAI ou, nos minutos incluídos, para o Microsoft Azure.

## Quando não funciona

- **O microfone está bloqueado**: permita o acesso ao microfone para este site nas configurações do navegador.
- **O microfone está desativado para a The Machine**: no app para computador, ative-o nas configurações do computador. No Mac: Ajustes do Sistema, Privacidade e Segurança, Microfone.
- **Não foi possível iniciar o microfone**: outro app pode estar usando o microfone. Feche esse app e tente de novo.
- **Não foi possível iniciar a conversa ao vivo**: confira seu login do ChatGPT ou sua chave da OpenAI e tente de novo.
- **A conversa demorou demais para começar** ou a IA da sua Machine **não está respondendo**: tente de novo em um minuto.
- **A conversa terminou sozinha**: o serviço de voz encerrou a ligação. Você ouve dois toques curtos, e a conversa informa se algo ainda será enviado. Comece outra para continuar.
- **A conversa ao vivo perdeu a conexão**: comece de novo. O que foi dito continua no chat.
- Se ela disser que não conseguiu entender o que você falou, confira o microfone ou digite no chat.
