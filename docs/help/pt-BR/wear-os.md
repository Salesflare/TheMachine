---
title: App de relógio para Wear OS
area: getting-started
summary: Adicione tarefas por voz, receba respostas instantâneas, converse com a The Machine, grave notas de reunião e ouça o dia todo (um experimento) em um relógio Wear OS.
covers: wear-os
code: machine/app/wear.py, machine/voice/voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 8ba59dca74f71ed5
---
O app complementar para Wear OS vem com [The Machine para Android](mobile-app.md) no Google Play (Wear OS 4 ou superior). Ele funciona com a sessão já iniciada no seu celular Android pareado, sem precisar parear ou fazer login separadamente no relógio.

O relógio nunca armazena o endereço, os cookies nem as credenciais da sua Machine. Todas as solicitações vão do relógio para o app do celular pela Wearable Data Layer do Google, e o celular se comunica com a sua Machine.

## Configure

1. Instale The Machine no seu celular Android pelo Google Play e faça login.
2. Abra o Google Play no relógio Wear OS e instale The Machine em Apps no seu celular.
3. Suas tarefas chegam automaticamente pelo celular, sem precisar abrir o app no celular. Até as primeiras tarefas chegarem, o relógio mostra **Atualizando…**.
4. Opcional: adicione o bloco **Adicionar uma tarefa**, o bloco **Falar**, o bloco **Tarefas**, a complicação de mostrador **Tarefas** e o bloco **The Machine** (a pequena Machine, mais abaixo).

## Adicione uma tarefa por voz

**Adicionar uma tarefa** é o primeiro botão na tela principal do relógio e também tem um bloco próprio. Toque nele e diga o que precisa ser feito: o relógio começa a ouvir na hora. Quando você parar de falar, sua Machine adiciona o que você disse como tarefa, como o botão **Nova tarefa** faz no app. **Adicionada** mostra o título. Por alguns minutos, **Desfazer** remove a tarefa como se ela nunca tivesse sido adicionada. Para digitar, toque em **Teclado**. Na primeira vez, o relógio pede acesso ao microfone.

Se o celular não estiver por perto, o relógio guarda a tarefa e envia para sua Machine quando o celular estiver por perto de novo.

## Respostas instantâneas

Defina The Machine como o app de assistente digital do relógio ao manter o botão pressionado. Depois, mantenha o botão pressionado e faça uma pergunta. Algumas perguntas comuns recebem uma resposta em cerca de um segundo, com base nas tarefas e reuniões que já estão no relógio, sem chamar a IA:

- “O que tem na minha lista?”: quantas tarefas estão em **Para você** e as três primeiras.
- “O que vem agora?”: a primeira tarefa em **Para você**.
- “Tem algo urgente?”: tarefas que vencem hoje ou estão atrasadas.
- “Quando é minha próxima reunião?”: a próxima reunião nas próximas 24 horas e o horário.
- “Adicione … à minha lista” ou “Me lembre de …”: adiciona uma tarefa, como **Adicionar uma tarefa**.

O relógio reconhece essas perguntas no próprio idioma. Toque em uma tarefa da resposta para abri-la ou em **Falar** para continuar. Qualquer outra pergunta que você fizer inicia **Falar** na hora. Faça a pergunta de novo por lá. Se você fizer essas mesmas perguntas em **Adicionar uma tarefa**, receberá uma resposta em vez de criar uma tarefa.

## Converse ao vivo no pulso

Toque em **Falar** na tela principal ou no bloco **Falar**, ou faça outra pergunta ao assistente que abre quando você mantém o botão pressionado, para iniciar a mesma conversa por voz de [Chat](main-chat.md#talk-with-it).

As últimas mensagens do Chat aparecem acima, com menos destaque, incluindo o que você escreveu no app, no Slack ou no Telegram. Gire a coroa para ler. A assistente lê essas mensagens quando Falar começa, então o que chegar por outros canais durante a conversa por voz só aparece na próxima vez. Quando Falar termina, as mensagens continuam ali até você fechar. Uma conversa por voz sobre uma única tarefa começa sem elas.

Ela percorre as tarefas de **Para você**, uma por uma, lê e altera rascunhos, adia tarefas, marca tarefas como feitas, adiciona tarefas, busca pessoas, projetos, reuniões e promessas, lembra de conversas anteriores e aceita comandos como “fazer” e “relatar um bug”. Veja [Falar ao vivo](talk-live.md#on-your-watch).

Quando outro app abre The Machine, a conversa espera até você tocar em **Falar**.

Abra qualquer tarefa no relógio e toque em **Falar** para conversar apenas sobre ela (por até 10 minutos; a conversa por voz sobre tudo dura até 30 minutos, com uma contagem regressiva no último minuto).

O áudio usa o microfone e o alto-falante do relógio ou, se estiverem conectados, fones de ouvido Bluetooth. A transmissão passa pelo celular Android pareado. Fale para interromper a conversa. O microfone do relógio fica ligado somente durante **Ao vivo** e quando não está no mudo. O áudio nunca é armazenado. Uma atividade em andamento mantém a conversa ativa com a tela desligada. Diga tchau para encerrá-la.

O robô mostra de quem é a vez: escuta enquanto você fala, fala quando a The Machine responde e lê enquanto procura algo.

Se a conexão com o celular cair por um instante ou o serviço de voz encerrar a chamada, o relógio mostra **Reconectando…** e retoma a mesma conversa por voz. Se um rascunho estiver aguardando sua confirmação quando a chamada terminar, ele será aberto no relógio com o botão **Enviar**. Se Falar já estiver aberto no computador, o relógio oferece **Encerrar e começar aqui**.

O envio por voz segue as mesmas regras da sua Machine: o rascunho inteiro é lido em voz alta (destinatários, Cc, Cco, assunto, arquivos e texto), só um “sim” claro envia, **Desfazer** mostra uma contagem regressiva na tela do relógio e por voz, e rascunhos longos demais esperam até você usar a tela do celular ou do computador.

O relógio não mostra os rascunhos nem os marca como lidos. Você pode ler os rascunhos no celular ou no computador.

## Tarefas no pulso

Adicione a complicação **Tarefas** ao mostrador para ver quantas tarefas estão em **Para você**. O número é o mesmo que aparece em **Para você** no app. Toque para abrir o app no relógio. O bloco **Tarefas** mostra os três primeiros títulos, e o app do relógio lista todas as tarefas de **Para você** na mesma ordem do app. As solicitações do seu Fleet e as tarefas que passam das primeiras 100 ficam no celular. No fim da lista, aparece a quantidade de tarefas restantes.

Toque em qualquer tarefa para ver o título, um resumo de uma linha e o prazo (“Vence amanhã”, “Vence qui.”). Depois, toque em **Falar**, **Marcar como feita** ou **Adiar**. Não há um botão de envio direto no relógio. O envio só acontece depois da leitura e confirmação em Falar ou pelo celular ou computador.

Para economizar bateria, o relógio nunca busca atualizações em intervalos fixos. O celular envia tarefas atualizadas quando sua Machine manda uma atualização, depois de uma ação e a cada 15 minutos enquanto um relógio estiver pareado, mesmo que o app do celular esteja fechado. Se você abrir o app, o bloco ou a complicação de tarefas que não são atualizadas há mais tempo, o relógio pedirá novas tarefas ao celular.

## A pequena Machine

Adicione o bloco **The Machine** para ver o robô da sua Machine no pulso. O rosto de LED mostra como estão as coisas: tranquila, com a quantidade de itens que precisam de você; pensando de vez em quando enquanto trabalha em uma tarefa **Fazer**; feliz quando tudo está feito; ou dormindo enquanto o celular está desconectado ou ainda não respondeu. Toque para abrir o app no relógio.

Se ela dormir porque o celular não respondeu, tentará novamente por conta própria e vai acordar quando o celular responder. Você não precisa abrir o app.

Nos outros mostradores, nossa complicação se chama **Tarefas**. Ela mostra a quantidade de itens que precisam de você e funciona em qualquer mostrador.

### Mostrador The Machine

No Wear OS 6, o app do relógio inclui seu próprio mostrador. Ele aparece na lista de mostradores quando o app é instalado, mas o seu mostrador não muda a menos que você escolha esse. Para usá-lo, toque em **Usar o mostrador The Machine** na parte de baixo do app do relógio ou mantenha o dedo no mostrador e escolha **The Machine**. O Wear OS pergunta uma vez se o app pode mudar seu mostrador. Se você disser que não, escolha-o na lista.

O botão só aparece enquanto esse mostrador ainda não estiver selecionado.

O mostrador exibe a hora e a data, a pequena Machine no centro com um indicador dos itens que precisam de você e o nível da bateria na parte de baixo. A Machine faz parte do mostrador, não é uma complicação que você possa trocar. Toque nela para abrir o app do relógio. Ela comemora quando tudo está feito e depois descansa para economizar bateria.

Enquanto houver algo que precise de você, ela assume uma pose de cada vez e se mexe um pouco quando você olha para o relógio: acenando, lendo, se espreguiçando, tomando café ou ouvindo música. A cada três minutos, ela muda de pose. No fim da noite, boceja e fica nas poses mais tranquilas. Nos fins de semana, aparece uma borboleta.

Enquanto sua Machine trabalha em uma tarefa **Fazer**, ela aparece trabalhando de vez em quando: digitando, pensando ou lendo o jornal. A quantidade de itens continua aparecendo. Ela para quando o trabalho termina ou depois de 10 minutos, se a execução durar mais.

Você escolhe o que aparece nos dois anéis laterais. No início, eles mostram o clima (ou os passos, se não houver informações sobre o clima) e a frequência cardíaca. Mantenha o dedo no mostrador e toque em **Personalizar** para mudar os anéis. Toque em um anel para abrir o app correspondente. O anel de frequência cardíaca abre o app de frequência cardíaca do relógio.

Logo depois que o relógio inicia, o anel da direita mostra sua frequência cardíaca ou “--” até haver uma medição, enquanto carrega o que você escolheu. Se você escolheu **Vazio** ali, a frequência cardíaca volta a aparecer quando o relógio reinicia.

Na tela sempre ativa, o mostrador fica cinza e escuro: sem brilho, cor ou movimento. A pequena Machine mantém a pose e o humor em que estava: tranquila, com a quantidade de itens, comemorando ou dormindo. A hora, a bateria, os anéis e a quantidade de tarefas continuam atualizados.

## Grave notas de reunião

Toque em **Gravar reunião** no relógio ou no bloco **Falar**. A tela lembra você de avisar as pessoas na reunião que a gravação está ligada. A gravação só começa quando você toca em **Iniciar gravação**.

Durante a gravação, o relógio mostra um cronômetro ao vivo, os botões **Pausar** e **Parar** e um indicador de atividade no mostrador. Você pode gravar por até 2 horas. **Pausar** desliga o microfone e para o cronômetro. **Retomar** continua a mesma gravação.

O relógio ficou sem bateria, reiniciou ou atualizou no meio da gravação? As notas são feitas com o que foi gravado até então, até os últimos 30 segundos. Elas ficam disponíveis quando o relógio ligar novamente e estiver perto do celular. Abra The Machine no relógio para enviá-las na hora.

O áudio é transmitido para o celular em trechos de 30 segundos. Sua Machine transcreve a gravação como faz com a [entrada de voz](voice-input.md), identifica a reunião do calendário que coincide com o horário e cria notas de reunião e tarefas de follow-up. Se houver várias reuniões ao mesmo tempo, uma reunião com outras pessoas tem prioridade sobre uma reunião individual. Reuniões com um link do Zoom, Meet ou Teams têm prioridade sobre as que não têm. Se não houver uma reunião claramente identificável, as notas são salvas como suas.

Quando as notas estiverem prontas, seu celular e relógio mostram **Notas prontas**, e uma tarefa **Notas da sua gravação das 14:02** (ou **Notas de** [nome da reunião]) contém o resumo completo. Toque em **Ler notas** para abrir as notas. Um próximo passo que ninguém mais assumiu fica com você. Quando o limite de uso da sua IA for atingido, as notas chegam quando ele terminar, em até 3 dias.

O áudio é excluído do relógio e do celular assim que sua Machine confirma o recebimento de cada trecho. Nada é enviado a terceiros, exceto ao provedor de IA configurado na sua Machine.

## Ouça o dia todo

Este é um experimento, desativado por padrão. Você precisa ativá-lo usando `"wear_listen_all_day": true` no `config.json` da sua Machine. Ele não é oferecido em nenhum outro lugar. Depois disso, a tela principal do relógio mostra **Ouvir o dia todo**.

Enquanto o relógio escuta, **Ouvindo o dia todo** aparece primeiro na tela principal, com um ponto vermelho, e o mostrador exibe o ícone de atividade. Toque uma vez para pausar e desligar o microfone. **Parar de ouvir** encerra a escuta.

O relógio guarda somente vozes: sons com o tom de uma pessoa falando, que varia como a voz. Cada trecho de fala, encerrado após um minuto de silêncio ou ao chegar a 10 minutos, é enviado para sua Machine. Se o trecho ocorrer durante uma reunião do calendário, ele é incluído nas notas da reunião.

Os outros trechos são guardados discretamente como conversas. Trechos separados por poucos minutos ou menos são unidos em uma conversa, com uma transcrição e um conjunto de notas. Eles alimentam a busca, seu Graph e a memória como as outras fontes, mas não criam uma tarefa chamada “Notas da sua gravação”. Só um follow-up de verdade vira tarefa, como algo que você prometeu ou que alguém pediu, com a conversa como fonte.

Cada uma também aparece como uma linha fina no seu [Calendário](calendar.md#conversations-outside-a-meeting), onde você pode abrir ou excluir. Pergunte ao [Chat](main-chat.md) “sobre o que conversei ontem à noite?” e ele resume as conversas.

Silêncio, ruídos como farfalhar, passos ou trânsito, zumbidos constantes como os de um ventilador ou de uma geladeira e sons curtos nunca saem do relógio. O mesmo vale para trechos com pouca fala e músicas com poucas pausas, como muitas músicas pop. Conversas vindas da TV ou com música baixa ao fundo são guardadas. Conversas por cima de música quase tão alta quanto a voz talvez não sejam. O áudio de cada trecho é excluído do relógio e do celular quando sua Machine o recebe.

Depois de uma atualização do app, da reinicialização do relógio ou se o relógio parar o app para liberar memória, o Android não permite que o app ligue o microfone por conta própria. Nesse caso, o relógio mostra **Escuta interrompida após uma atualização** (ou após uma reinicialização) no mostrador e nas notificações. Toque uma vez para voltar a ouvir. Se você tiver pausado ou parado a escuta, ela continua assim e nada aparece.

Manter o microfone ligado consome bateria. Por isso, enquanto está tudo quieto, o relógio só capta meio segundo de áudio a cada 5 segundos. Nesse intervalo, o microfone fica desligado e o relógio entra em repouso. Assim que detecta algo que pode ser uma voz, o microfone fica ligado até o fim daquele trecho de fala. Por isso, normalmente os primeiros 2 ou 3 segundos de uma conversa não são captados. Às vezes, podem faltar até cerca de 5 segundos. De qualquer forma, trechos curtos nunca seriam guardados.

O microfone também desliga sozinho quando o relógio não está no seu pulso, está no modo hora de dormir ou no modo cinema. Nesse caso, a tela principal mostra **Fora do pulso: microfone desligado** ou **Hora de dormir: microfone desligado**. A escuta recomeça sozinha quando você coloca o relógio no pulso. Nem todos os relógios avisam os apps quando são retirados do pulso.

Para reduzir o custo de envio, o relógio compacta o áudio para cerca de um décimo do tamanho original (com o app do celular atualizado) e envia lotes a cada poucos minutos, em vez de a cada 30 segundos. Quando o relógio está carregando, envia os lotes na hora. Por isso, as notas podem demorar alguns minutos para chegar.

Um segundo experimento adicional, `"listen_richer_notes": true`, deixa as notas mais completas. Um trecho só é associado a uma reunião da qual você vai participar. Ele nunca é associado a uma reunião que você recusou, à reunião de um colega em um calendário compartilhado da qual você não participa ou a um bloco de concentração. Se essa reunião tiver uma transcrição própria, do Google Meet, Zoom ou outro app de reuniões, as notas são criadas com base nela quando a reunião termina.

Com esse recurso ativado, uma conversa fora de uma reunião ganha um título curto que descreve o assunto, em vez de “Conversa”.

Um terceiro experimento, `"listen_voice_labels": true`, identifica quem disse cada coisa. Sua Machine diferencia as pessoas por conta própria: suas falas aparecem como “Você”, e as outras, como “Speaker 2”, “Speaker 3” e assim por diante. Nas notas, cada promessa é atribuída a quem a fez. Quando os convidados da reunião ou um nome dito em voz alta deixam isso claro, as notas usam o nome da pessoa.

O recurso aprende como é a sua voz somente com a entrada de voz. Use-a por cerca de um minuto no total antes. O que ele aprende fica na sua Machine. Em **Configurações**, **Geral**, **Sua voz**, toque em **Excluir** para apagar esses dados. As outras vozes só são mantidas durante o processamento de um trecho e nunca são salvas. Nenhum áudio sai da sua Machine para isso. Às vezes, os rótulos podem estar errados, principalmente em falas curtas.

Em **Parar de ouvir**, o relógio mostra o consumo de bateria por hora depois de 15 minutos. Em seguida, mostra o nível da bateria no início da escuta e o nível atual. O tempo no carregador não conta. A medição recomeça quando você tira o relógio do carregador. Depois que você para a escuta, o relógio mantém a última medição. Avise às pessoas ao seu redor quando a escuta estiver ativada.

## Quando o celular não estiver por perto

Se o celular não estiver por perto, o relógio mostra **Celular não conectado**. **Falar** ao vivo precisa do celular e só começa depois que ele se reconecta. Ações como **Adicionar uma tarefa**, **Marcar como feita**, **Adiar** e trechos de reuniões gravadas ficam na fila privada do relógio e são enviadas automaticamente quando o celular se reconecta. Se não for possível acessar sua Machine, elas continuam na fila e tentam novamente.

Uma gravação que está esperando para ser enviada nunca é excluída automaticamente. **Gravar reunião** mostra a gravação com as opções **Enviar agora** e **Descartar**.

Tudo o que estiver na fila pertence à Machine em que seu celular estava conectado quando você criou o item. Se o celular estiver conectado a outra Machine, o relógio descarta o item e avisa você, em vez de enviá-lo para lá.
