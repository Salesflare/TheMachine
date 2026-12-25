---
title: Converse ao vivo
area: cards
summary: Uma conversa por voz com The Machine sobre uma tarefa, usando a voz da OpenAI. Ela acontece no chat da tarefa e só envia um rascunho depois que você confirma.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 8338f471c129780a
---
## Comece uma conversa

No chat de uma tarefa, toque na onda ao lado do microfone e permita o acesso ao microfone, se solicitado. Quando a barra mostrar **Ao vivo**, fale como se estivesse em uma ligação. The Machine responde em voz alta. Fale por cima para interromper.

Ela conhece esta tarefa: as mensagens, o rascunho e o chat. Também pode consultar suas outras tarefas. Diga "marque como feito", "adie até amanhã às 9" ou "não precisa" para que ela faça isso. Diga "não, não era isso" logo depois para desfazer. Os horários seguem o fuso horário do seu [Horário de trabalho](work-hours.md).

Ela ouve no idioma do app e nos idiomas listados pelo seu navegador. Em uma Machine hospedada, com a voz mais recente, ela fala em um idioma: o definido em Entrada por voz ou, se não houver, o idioma do app. Peça outro idioma e ela muda. Tosse, ruído e outros idiomas não recebem resposta nem entram na transcrição.

A barra tem **Silenciar** e **Encerrar**. Diga tchau para encerrar a conversa automaticamente. Cada conversa dura até 10 minutos, com uma contagem regressiva no último minuto. Comece de novo para continuar.

## Converse sobre todas as suas tarefas

Toque em **Conversar** na barra lateral, ou no menu do celular. The Machine diz quantas tarefas estão esperando e passa pelas tarefas em **Para você**, uma a uma, na ordem em que aparecem na lista. Ela avisa quando uma tarefa marcada como **Preparando…** fica pronta.

A conversa tem uma página própria: a tarefa atual fica no topo, junto com o rascunho e **Abrir o chat**. Enquanto sua Machine trabalha na tarefa, o robô aparece na parte de baixo, com uma descrição do que está fazendo abaixo dele, como "Escrevendo o rascunho".

Peça para ela ler um rascunho, alterá-lo, adiá-lo, marcá-lo como feito ou passar para a próxima tarefa. O que você disser sobre uma tarefa vai para o chat dela. Ela menciona novas tarefas quando há uma pausa. Diga "adicione uma tarefa para..." para adicionar uma sem perder seu lugar.

Ao limpar spam ou newsletters, ela resume cada e-mail em poucas palavras e pergunta o que fazer. Responda como faria com uma pessoa: "marque tudo como spam", "mantenha o segundo" ou "pule" para deixá-lo de lado. Ela repete suas escolhas e só as salva depois de uma confirmação clara, como **Salvar escolhas**. Nada muda antes disso.

Se uma etapa não puder ser feita por voz, como escolher Manter ou Cancelar em assinaturas, fazer login ou copiar um rascunho, ela avisa que é preciso usar a tela e continua. Marcar como feito e adiar continuam funcionando.

Pergunte sobre uma pessoa, organização, projeto, reunião ou promessa. Ela pesquisa e mostra as informações. Pode ler o que veio antes e depois de uma mensagem ou listar mensagens por remetente e horário. Também pode descartar, renomear ou reabrir tarefas, inclusive as que estão em **Feito / descartado**. Para qualquer outra coisa, ela encaminha a pergunta para o chat de uma nova tarefa e conta a resposta.

Ela se lembra das conversas anteriores com você. Pergunte "o que decidi sobre o encontro da equipe?" e ela conta, incluindo quando você disse isso. Só a opção Conversar na barra lateral faz isso.

Você pode usar outras páginas enquanto isso: a barra continua na parte de baixo e **Conversar** leva você de volta. Essa conversa dura até 30 minutos. Ela continua em segundo plano em computadores e Android. No iPhone, para quando o app sai da tela.

Recarregar ou fechar a página encerra a conversa. Se ela ainda estiver aberta em outro dispositivo, escolha **Encerrar e começar aqui**.

## No seu relógio

Em um relógio Wear OS pareado, **Conversar** na tela principal, o bloco **Conversar** ou o botão do assistente, acionado com um toque longo no relógio (depois das [respostas instantâneas](wear-os.md#instant-answers)), inicia a conversa completa da barra lateral. Ela passa pelas tarefas em **Para você** uma a uma e lida com rascunhos, pesquisas, conversas anteriores, "fazer" e "relatar um bug". Ao abrir qualquer tarefa no relógio, também aparece a opção **Conversar** para falar só sobre aquela tarefa.

O áudio usa o microfone e o alto-falante do relógio, ou fones Bluetooth conectados, se houver. A sessão ao vivo funciona no app do celular pareado. Se o celular não estiver conectado, o relógio mostra **Celular não conectado** e não inicia a conversa.

Conversar no relógio não conta como visualizar um rascunho na tela. Para ler um rascunho, abra-o no celular ou computador.

O envio segue exatamente as mesmas regras: os rascunhos são lidos na íntegra, com todos os campos Cc e Bcc, assunto, arquivos e texto; é necessária uma confirmação clara; a contagem regressiva de **Desfazer** aparece na tela do relógio e também por voz; rascunhos longos demais ficam aguardando na tela. O relógio mostra **Ao vivo**, a tarefa atual, **Silenciar**, **Encerrar** e a contagem regressiva do último minuto. A conversa continua com a tela apagada e termina quando você se despede. Consulte o [App de relógio para Wear OS](wear-os.md).

## Peça coisas e confirme o envio com um sim

Peça algo, como "escreva uma resposta dizendo que quinta-feira funciona", e The Machine envia o pedido ao chat da tarefa como se você tivesse digitado. O chat segue as regras de sempre.

O chat também pode pesquisar informações, como o horário de funcionamento de uma loja. Ele mostra que está trabalhando e você pode continuar conversando. Quando a resposta estiver pronta, The Machine conta a você e diz onde encontrou a informação.

Para enviar um rascunho, peça. The Machine lê o conteúdo em voz alta (para quem vai, incluindo todos os campos Cc e Bcc, o assunto, os arquivos e o texto) e pergunta algo como "Envio esta resposta por e-mail para Sam?". Você pode deixar o celular no bolso. Diga claramente que sim, por exemplo, "sim, envie", para enviar o rascunho.

- Ela envia exatamente o rascunho que leu. Se deixar de fora uma pessoa, um campo Cc ou Bcc, um arquivo, um valor, um "não" ou o destino de um link, nada será enviado e ela dirá o que faltou. Se isso acontecer duas vezes, o rascunho ficará aguardando na tela. Se o rascunho mudar, ela o lê e pergunta de novo.
- Rascunhos longos demais para ler em voz alta, com mais de 4.000 caracteres ou mais de 20 pessoas, ficam aguardando na tela. Uma pergunta sem resposta por 3 minutos expira.
- Qualquer resposta que não seja um sim claro não envia nada.
- Um rascunho que você já viu ou ouviu não é lido de novo. Ela só pergunta, por exemplo, "envio para Pat?".
- O mesmo vale para outras etapas de uma tarefa, como adicionar eventos, convidar pessoas ou alterar um problema no Linear. A conversa diz o que vai acontecer e uma confirmação pode valer para várias etapas.
- "O que eu enviei?" faz com que ela leia a mensagem enviada.
- Algumas coisas ainda precisam ser feitas na tela, como fazer login, enviar um formulário ou passar algo para um colega de equipe. A conversa avisa antes, e o botão fica no cartão da tarefa.
- Diga "envie todas as que estão prontas" e ela menciona todo mundo em uma pergunta. Um sim envia para todos.
- Depois de um sim, a conversa mostra **Desfazer** com uma contagem regressiva. Toque nele ou diga "desfazer" ou "espere".
- Depois do envio, a conversa diz "Enviado." e a tarefa mostra **Enviado para** a pessoa, com o horário. Se o envio falhar, a conversa explica o motivo. Pergunte "foi enviado?" a qualquer momento: ela verifica, sem adivinhar.

Toque em **Aprovar** para fazer o mesmo.

Diga "fazer" para iniciar o trabalho de The Machine na tarefa, como ao tocar em **Fazer**. Diga "relatar um bug" para enviar um relatório de bug, como ao tocar em **Relatar um bug** na Ajuda.

## Escolha uma voz

Em **Configurações**, **Geral**, na opção **Entrada por voz**, escolha uma **Voz** e toque em reproduzir para ouvi-la. **Cedar** é a opção padrão. A voz Cove do ChatGPT não está disponível.

## Um registro no chat

Tudo o que for dito aparece no chat da tarefa, abaixo de uma linha **Conversa ao vivo**, para você consultar depois.

**Pratique por voz** em uma apresentação de reunião, em prévia antecipada e desativada por padrão, é uma exceção: ela simula a outra pessoa para você ensaiar, não guarda nada e não pode pesquisar nem enviar ([Calendário](calendar.md)).

## O que você precisa

A conversa ao vivo usa a voz da OpenAI. Por isso, sua Machine precisa de uma destas opções:

- Um login do ChatGPT: incluído nos planos que oferecem esse recurso.
- Uma chave de API da OpenAI: a OpenAI cobra por minuto e a barra informa isso. Se tiver as duas opções, sua Machine usa a chave.

**Configurações**, **Geral**, **Entrada por voz** mostra se a conversa ao vivo está pronta. Sem a OpenAI, a onda não aparece. Depois de reiniciar ou fazer login de novo, pode levar um ou dois minutos para voltar. O áudio vai do navegador diretamente para a OpenAI.

## Quando não funciona

- **O microfone está bloqueado**: permita o acesso ao microfone para este site nas configurações do navegador.
- **O microfone está desativado para The Machine**: no app para computador, ative-o nas configurações do computador. No Mac: Ajustes do Sistema, Privacidade e Segurança, Microfone.
- **Não foi possível iniciar o microfone**: outro app pode estar usando-o. Feche esse app e tente de novo.
- **Não foi possível iniciar a conversa ao vivo**: confira o login do ChatGPT ou a chave da OpenAI e tente de novo.
- **A conversa demorou demais para começar** ou a IA na sua Machine **não está respondendo**: tente de novo em um minuto.
- **A conversa ao vivo perdeu a conexão**: comece de novo. O que foi dito continua no chat.
- Se ela disser que não entendeu o que você falou, confira o microfone ou digite no chat.
