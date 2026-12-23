---
title: App para relógios Wear OS
area: getting-started
summary: Adicione tarefas por voz, receba respostas na hora, converse com a The Machine, grave notas de reunião e ouça o dia todo (um experimento) pelo relógio Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 5c96d37e0123a5e6
---
O app complementar para Wear OS vem com [The Machine para Android](mobile-app.md) no Google Play (Wear OS 4 ou posterior). Ele usa o login já ativo no seu celular Android pareado, sem precisar parear ou fazer login separadamente no relógio.

O relógio nunca armazena o endereço da sua Machine, cookies ou credenciais. Cada solicitação vai do relógio para o app no celular pelo Wearable Data Layer do Google, e o celular se comunica com a sua Machine.

## Configurar

1. Instale a The Machine no seu celular Android pelo Google Play e faça login.
2. Abra o Google Play no relógio Wear OS e instale a The Machine em Apps no seu celular.
3. Suas tarefas chegam automaticamente do celular, sem precisar abrir o app. Até as primeiras chegarem, o relógio mostra **Atualizando…**.
4. Opcional: adicione os blocos **Adicionar tarefa**, **Conversa** e **Tarefas**, a complicação de mostrador **Tarefas** e o bloco **The Machine** (a Machine pequenininha, logo abaixo).

## Adicionar uma tarefa por voz

**Adicionar tarefa** é o primeiro botão na tela principal do relógio e também tem um bloco próprio. Pressione o botão e diga o que precisa ser feito. O relógio começa a ouvir na hora. Quando você para de falar, sua Machine adiciona o que foi dito como tarefa, assim como **Nova tarefa** no app. **Adicionada** mostra o título da tarefa. Por alguns minutos, **Desfazer** permite removê-la como se nunca tivesse sido adicionada. Para digitar, pressione **Teclado**. Na primeira vez, o relógio pede acesso ao microfone.

Se o celular não estiver por perto, a tarefa fica no relógio e é enviada para sua Machine quando o celular voltar.

## Respostas na hora

Defina a The Machine como assistente digital do relógio para o pressionamento longo. Depois, pressione e segure o botão e faça uma pergunta. Algumas perguntas comuns recebem resposta em cerca de um segundo, usando as tarefas e reuniões que já estão no relógio, sem chamar uma IA:

- “O que tem na minha lista?”: quantas tarefas estão em **Para você** e as três primeiras.
- “O que vem agora?”: a primeira tarefa em **Para você**.
- “Tem algo urgente?”: tarefas que vencem hoje ou estão atrasadas.
- “Qual é minha próxima reunião?”: a próxima reunião nas 24 horas seguintes e o horário.
- “Adicione … à minha lista” ou “Me lembre de …”: adiciona uma tarefa, como **Adicionar tarefa**.

O relógio reconhece essas perguntas no idioma dele. Toque em uma tarefa na resposta para abri-la ou em **Conversa** para continuar. Qualquer outra pergunta inicia **Conversa** na hora. Faça a pergunta de novo ali. Se você fizer essas mesmas perguntas em **Adicionar tarefa**, o relógio responde em vez de criar uma tarefa.

## Converse ao vivo pelo relógio

Toque em **Conversa** na tela principal ou no bloco **Conversa**, ou faça outra pergunta ao assistente pelo pressionamento longo para iniciar a conversa completa pela barra lateral. Ela percorre **Para você** item por item, lê e altera rascunhos, adia tarefas, marca tarefas como feitas, adiciona tarefas, busca pessoas, projetos, reuniões e promessas, lembra conversas anteriores e aceita comandos como “fazer” e “relatar um bug”. Saiba mais em [Converse ao vivo](talk-live.md#on-your-watch).

Se outro app abrir a The Machine, a conversa espera você tocar em **Conversa**.

Abra qualquer tarefa no relógio e toque em **Conversa** para falar apenas sobre ela (por até 10 minutos; a conversa pela barra lateral dura até 30 minutos e mostra uma contagem regressiva no último minuto).

O áudio usa o microfone e o alto-falante do relógio ou, se houver, fones Bluetooth conectados. Ele é transmitido pelo celular Android pareado. Fale para interromper. O microfone do relógio só fica ligado enquanto a conversa está **Ao vivo** e sem o som silenciado. O áudio nunca é armazenado. Uma atividade em andamento mantém a conversa ativa com a tela apagada, e dizer tchau encerra a conversa.

Se a conexão com o celular cair por um momento, o relógio mostra **Reconectando…** e retoma a mesma conversa. Se a conversa já estiver aberta no computador, o relógio oferece **Encerrar e começar aqui**.

O envio por voz segue as mesmas regras da sua Machine: o rascunho inteiro é lido em voz alta (destinatários, Cc, Cco, assunto, arquivos e texto), só é enviado depois de um “sim” claro, e **Desfazer** mostra uma contagem regressiva na tela do relógio e por voz. Rascunhos muito longos ficam aguardando até você usar a tela do celular ou do computador.

O relógio não mostra rascunhos nem os marca como lidos. Você pode ler os rascunhos no celular ou no computador.

## Tarefas no relógio

Adicione a complicação **Tarefas** ao mostrador para ver quantas tarefas estão em **Para você**. O número é o mesmo que aparece em **Para você** no app. Toque nela para abrir o app no relógio. O bloco **Tarefas** mostra os três primeiros títulos, e o app no relógio lista tudo que está em **Para você**, na mesma ordem do app. Perguntas da sua Fleet e tarefas além das 100 primeiras ficam no celular. No fim da lista, aparece quantas tarefas ficaram de fora.

Toque em qualquer tarefa para ler o título, o resumo de uma linha e o prazo (“Vence amanhã”, “Vence qui.”). Depois, toque em **Conversa**, **Marcar como feito** ou **Adiar**. Não há um botão direto para enviar no relógio. O envio só acontece após a leitura e confirmação pela Conversa, ou pelo celular ou computador.

Para economizar bateria, o relógio nunca busca atualizações em intervalos fixos. O celular envia tarefas atualizadas quando sua Machine manda uma atualização, depois de uma ação e a cada 15 minutos enquanto há um relógio pareado, mesmo com o app fechado. Se as tarefas estiverem desatualizadas há mais tempo, abrir o app, o bloco ou a complicação pede novas tarefas ao celular.

## A Machine pequenininha

Adicione o bloco **The Machine** para ver o robô da sua Machine no pulso. O rosto de LED mostra como estão as coisas: tranquilo, com uma contagem do que precisa da sua atenção; de vez em quando, pensando enquanto trabalha em uma tarefa **Fazer**; feliz quando tudo está feito; e dormindo quando o celular está desconectado ou ainda não respondeu. Toque nele para abrir o app no relógio.

Se ele dormir porque o celular não respondeu, tenta de novo sozinho e acorda quando o celular responder. Você não precisa abrir o app.

Nos outros mostradores, nossa complicação é **Tarefas**: ela mostra a contagem do que precisa da sua atenção e funciona em qualquer mostrador.

### Mostrador da The Machine

No Wear OS 6, o app do relógio inclui um mostrador próprio. Ele aparece na lista de mostradores quando o app é instalado, mas o mostrador atual só muda se você escolher o novo. Para usá-lo, pressione **Usar mostrador da The Machine** na parte inferior do app no relógio ou toque e segure o mostrador atual e escolha **The Machine**. O Wear OS pergunta uma vez se o app pode mudar o mostrador. Se você disser não, escolha o mostrador na lista.

O botão só aparece enquanto esse ainda não for o seu mostrador.

O mostrador exibe a hora e a data, a Machine pequenininha no centro com um indicador do que precisa da sua atenção e a bateria na parte inferior. A The Machine faz parte do mostrador, não é uma complicação que você possa trocar. Toque nela para abrir o app no relógio. Quando tudo está feito, ela comemora e depois descansa para economizar bateria.

Enquanto algo precisa da sua atenção, ela fica em uma pose de cada vez e se mexe um pouco quando você olha para o relógio: acenando, lendo ou tomando café. Alguns minutos depois, você a encontra em outra pose. Ela se espreguiça de manhã, boceja tarde da noite e, no fim de semana, ouve música ou rega uma planta.

Enquanto sua Machine trabalha em uma tarefa **Fazer**, de vez em quando ela aparece trabalhando: digitando, pensando ou lendo o jornal. A contagem continua igual. Ela para quando o trabalho termina ou após 10 minutos, se a execução demorar mais.

Você escolhe o que aparece nos dois anéis laterais: eles começam mostrando o clima (ou os passos, quando não há dados do clima) e a frequência cardíaca. Toque e segure o mostrador e pressione **Personalizar** para alterá-los. Toque em um anel para abrir o app correspondente. O anel de frequência cardíaca abre o app de frequência cardíaca do relógio.

Quando a tela está sempre ativa, o mostrador fica cinza e escuro, sem brilho, cor nem movimento. A Machine pequenininha mantém a pose e o humor atuais: tranquila com sua contagem, comemorando ou dormindo. A hora, a bateria, os anéis e a contagem de tarefas continuam sendo atualizados.

## Gravar notas de reunião

Toque em **Gravar reunião** no relógio ou no bloco **Conversa**. A tela lembra você de avisar as pessoas na reunião que a gravação está ativa. A gravação só começa quando você pressiona **Começar gravação**.

Durante a gravação, o relógio mostra um cronômetro ao vivo, os botões **Pausar** e **Parar** e um indicador de atividade no mostrador. A gravação pode durar até 2 horas. **Pausar** desliga o microfone e para o cronômetro. **Retomar** continua a mesma gravação.

O relógio ficou sem bateria, reiniciou ou foi atualizado durante a gravação? As notas usam o que foi gravado até então, até o último meio minuto, assim que o relógio estiver ligado e perto do celular. Abra a The Machine no relógio para enviar a gravação na hora.

O áudio é transmitido ao celular em trechos de 30 segundos. Sua Machine transcreve o áudio como faz com a [entrada de voz](voice-input.md), associa a gravação à reunião da agenda que coincide com ela e cria notas de reunião e tarefas de follow-up. Quando há várias reuniões no mesmo horário, uma reunião com outras pessoas tem prioridade sobre uma reunião individual. Uma reunião com link do Zoom, Meet ou Teams tem prioridade sobre uma sem link. Se não houver uma reunião claramente correspondente, as notas são salvas como suas.

Quando as notas ficam prontas, o celular e o relógio mostram **Notas prontas**. Uma tarefa, **Notas da gravação das 14:02** (ou **Notas de** seguida do nome da reunião), contém o resumo completo. Toque em **Ler notas** para abri-las. Uma próxima etapa que ninguém mais assumiu fica com você.

O áudio é excluído do relógio e do celular assim que sua Machine confirma que recebeu cada trecho. Nada é enviado a terceiros, exceto ao provedor de IA configurado na sua Machine.

## Ouvir o dia todo

Este é um experimento, desativado por padrão. Para ativá-lo, use `"wear_listen_all_day": true` nas `config.json` da sua Machine. Ele não é oferecido em nenhum outro lugar. Depois de ativá-lo, a tela principal do relógio mostra **Ouvir o dia todo**.

Enquanto o relógio ouve, **Ouvindo o dia todo** aparece no início da tela principal, com um ponto vermelho, e o mostrador exibe o ícone de atividade. Toque uma vez para pausar e desligar o microfone. **Parar de ouvir** encerra a gravação.

O relógio só guarda vozes: sons com o tom de alguém falando, que varia como a voz. Cada trecho de fala, que termina depois de um minuto de silêncio ou ao chegar a 10 minutos, é enviado à sua Machine. Se o trecho acontecer durante uma reunião da agenda, ele é incluído nas notas dessa reunião.

Os outros trechos são guardados discretamente como conversas. Trechos separados por alguns minutos ou menos são reunidos em uma conversa, com uma transcrição e um conjunto de notas. Eles alimentam a busca, seu Graph e a memória como suas outras fontes, mas não criam uma tarefa “Notas da sua gravação”. Só um follow-up de verdade vira tarefa, como algo que você prometeu ou que alguém pediu a você, com a conversa como fonte.

Silêncio, ruídos como passos, trânsito ou algo farfalhando, zumbidos constantes como os de um ventilador ou geladeira e sons curtos nunca saem do relógio. O mesmo vale para trechos com pouca fala e músicas quase sem pausas, como muitas músicas pop. Conversas na TV ou com música baixa ao fundo são mantidas. Conversas sobre música quase tão alta quanto a voz podem não ser. O áudio de cada trecho é excluído do relógio e do celular assim que sua Machine o recebe.

Depois de uma atualização do app, de uma reinicialização do relógio ou se o relógio parar o app para liberar memória, o Android não permite que o app ligue o microfone sozinho de novo. Nesse caso, o mostrador e as notificações do relógio mostram **A gravação parou após uma atualização** (ou após uma reinicialização). Toque uma vez para voltar a ouvir. Se você pausou ou parou a gravação, ela continua assim e nada é exibido.

O microfone ligado consome bateria. Por isso, quando está tudo quieto, o relógio só faz amostragens: ouve por meio segundo a cada 5 segundos, com o microfone desligado e o relógio em repouso entre as amostragens. Assim que detecta algo que pode ser uma voz, o microfone permanece ligado até o fim daquele trecho de fala. Por isso, normalmente os primeiros 2 ou 3 segundos de uma conversa não são captados, e às vezes até cerca de 5 segundos. De qualquer forma, falas curtas nunca seriam guardadas.

O microfone também desliga sozinho quando o relógio sai do pulso ou entra no modo hora de dormir ou no modo cinema. Nesse caso, a tela principal mostra **Fora do pulso: microfone desligado** ou **Hora de dormir: microfone desligado**. A gravação recomeça sozinha quando o relógio volta ao pulso. Nem todos os relógios avisam os apps quando são tirados do pulso.

Para reduzir o custo do envio, o relógio comprime o áudio para cerca de um décimo do tamanho original (com o app atualizado no celular) e envia lotes a cada poucos minutos, em vez de a cada 30 segundos. Quando está carregando, envia na hora. Por isso, as notas chegam alguns minutos depois.

Um segundo experimento, `"listen_richer_notes": true`, deixa as notas mais completas. Um trecho só é associado a uma reunião da qual você vai participar, nunca a uma reunião que você recusou, à reunião de um colega em uma agenda compartilhada da qual você não participa ou a um bloco de foco. Se essa reunião tiver uma transcrição própria, do Google Meet, Zoom ou outro app de reunião, as notas são criadas com base nela quando a reunião termina.

Com esse recurso ativado, uma conversa fora de uma reunião recebe um título curto que descreve o assunto, em vez de “Conversa”.

Um terceiro experimento, `"listen_voice_labels": true`, identifica quem disse o quê. Sua Machine diferencia as pessoas que estão falando: suas falas aparecem como “Você”, e as outras como “Pessoa 2”, “Pessoa 3” e assim por diante. Nas notas, cada promessa é atribuída a quem a fez. Se os convidados da reunião ou um nome dito em voz alta deixarem clara a identidade de alguém, as notas usam esse nome.

Sua Machine aprende como é a sua voz somente com as entradas de voz que você faz. Primeiro, use a entrada de voz por cerca de um minuto no total. O que ela aprende fica na sua Machine, e em **Configurações**, **Geral**, **Sua voz**, **Excluir**, você pode apagar esses dados. As outras vozes só são mantidas durante o processamento de um trecho, nunca são salvas, e nenhum áudio sai da sua Machine para isso. Às vezes, os rótulos podem estar errados, principalmente em falas curtas.

Em **Parar de ouvir**, o relógio mostra o consumo de bateria por hora depois de 15 minutos. Em seguida, mostra o nível da bateria quando você começou a ouvir e o nível atual. O tempo no carregador não conta: a medição recomeça quando você tira o relógio do carregador. Depois que você para, a última medição continua sendo exibida. Avise as pessoas ao seu redor quando o recurso estiver ligado.

## Quando o celular não está por perto

Se o celular não estiver por perto, o relógio mostra **Celular desconectado**. A **Conversa** ao vivo precisa do celular e não começa até ele se reconectar. Ações como **Adicionar tarefa**, **Marcar como feito**, **Adiar** e trechos gravados de reuniões ficam em uma fila privada no relógio e são enviados automaticamente quando o celular se reconecta. Se não for possível acessar sua Machine, eles continuam na fila e tentam de novo.

Uma gravação aguardando envio nunca é excluída automaticamente. **Gravar reunião** mostra a gravação com as opções **Enviar agora** e **Descartar**.

Tudo que está na fila pertence à Machine em que o celular estava conectado quando você criou o item. Se agora o celular estiver conectado a outra Machine, o relógio descarta o item e avisa, em vez de enviá-lo para a outra Machine.
