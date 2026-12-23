---
title: App para relógios Wear OS
area: getting-started
summary: Adicione tarefas por voz, receba respostas na hora, converse com The Machine, grave notas de reunião e ouça o dia todo (um experimento) pelo relógio Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: f0720e7bb5b379dc
---
O app complementar para Wear OS vem com [The Machine para Android](mobile-app.md) no Google Play (Wear OS 4 ou posterior). Ele usa o login existente do seu celular Android pareado, sem precisar parear ou fazer login no relógio.

O relógio nunca armazena o endereço da sua Machine, cookies nem credenciais. Todas as solicitações vão do relógio para o app no celular pela Wearable Data Layer do Google, e o celular se comunica com sua Machine.

## Configurar

1. Instale The Machine no celular Android pelo Google Play e faça login.
2. Abra o Google Play no relógio Wear OS e instale The Machine em Apps no seu celular.
3. Suas tarefas chegam automaticamente do celular, sem precisar abrir o app nele. Até as primeiras tarefas chegarem, o relógio mostra **Atualizando…**.
4. Opcional: adicione os blocos **Adicionar tarefa**, **Conversar** e **Tarefas**, a complicação **Tarefas** para o mostrador e o bloco **The Machine** (a pequena Machine, abaixo).

## Adicionar uma tarefa por voz

**Adicionar tarefa** é o primeiro botão na tela principal do relógio e também tem um bloco próprio. Pressione o botão e diga o que precisa ser feito: o relógio começa a ouvir na hora e, quando você para de falar, sua Machine adiciona o que você disse como tarefa, assim como **Nova tarefa** no app. **Adicionada** mostra o título. Por alguns minutos, **Desfazer** remove a tarefa como se ela nunca tivesse sido adicionada. Para digitar, pressione **Teclado**. Na primeira vez, o relógio pede acesso ao microfone.

Se o celular não estiver por perto, a tarefa fica no relógio e vai para sua Machine quando o celular voltar.

## Respostas na hora

Configure The Machine como assistente digital do relógio para pressionar e segurar o botão, depois pressione e segure e faça uma pergunta. Algumas perguntas comuns recebem uma resposta em cerca de um segundo, usando as tarefas e reuniões que já estão no relógio, sem chamar uma IA:

- “O que tenho na minha lista?”: quantas tarefas estão em **Para você** e as três primeiras.
- “O que vem a seguir?”: a primeira tarefa em **Para você**.
- “Tem algo urgente?”: tarefas que vencem hoje ou estão atrasadas.
- “Qual é minha próxima reunião?”: a próxima reunião nas 24 horas seguintes e o horário.
- “Adicione … à minha lista” ou “Me lembre de …”: adiciona uma tarefa, como **Adicionar tarefa**.

O relógio reconhece essas perguntas no idioma dele. Toque em uma tarefa na resposta para abri-la ou em **Conversar** para continuar. Qualquer outra pergunta inicia **Conversar** na hora. Faça a pergunta novamente por lá. Se você fizer essas mesmas perguntas em **Adicionar tarefa**, o relógio responde em vez de criar uma tarefa.

## Converse ao vivo pelo relógio

Toque em **Conversar** na tela principal ou no bloco **Conversar**, ou faça outra pergunta ao assistente pressionando e segurando o botão, para iniciar a conversa completa pela barra lateral. Ela percorre **Para você** tarefa por tarefa, lê e altera rascunhos, adia tarefas, marca como feitas, adiciona tarefas, procura pessoas, projetos, reuniões e promessas, lembra de conversas anteriores e aceita comandos como “faça isso” e “informe um problema”. Consulte [Converse ao vivo](talk-live.md#on-your-watch).

Quando outro app abre The Machine, a conversa espera até você tocar em **Conversar**.

Abra qualquer tarefa no relógio e toque em **Conversar** para falar somente sobre ela (por até 10 minutos; a conversa pela barra lateral dura até 30 minutos, com uma contagem regressiva no último minuto).

O áudio usa o microfone e o alto-falante do relógio ou, se estiverem conectados, fones Bluetooth. A transmissão passa pelo celular Android pareado. Você pode falar por cima para interromper. O microfone do relógio fica ligado apenas durante **Ao vivo** e sem o áudio silenciado. O áudio nunca é armazenado. Uma atividade em andamento mantém a conversa ativa com a tela desligada, e dizer tchau encerra a conversa.

Se a conexão com o celular cair por um instante, o relógio mostra **Reconectando…** e retoma a mesma conversa. Se a conversa já estiver aberta no computador, o relógio oferece **Encerrar e começar aqui**.

O envio por voz segue as mesmas regras da sua Machine: o rascunho inteiro é lido em voz alta (destinatários, Cc, Cco, assunto, arquivos e texto), só é enviado após um “sim” claro, **Desfazer** faz uma contagem regressiva na tela do relógio e por voz, e rascunhos longos demais ficam aguardando a tela do celular ou do computador.

O relógio não mostra rascunhos nem os marca como lidos. Você pode ler os rascunhos no celular ou no computador.

## Tarefas no relógio

Adicione a complicação **Tarefas** ao mostrador para ver quantas tarefas estão em **Para você**. É o mesmo número que aparece em **Para você** no app. Toque nela para abrir o app no relógio. O bloco **Tarefas** mostra os três primeiros títulos, e o app no relógio lista tudo que está em **Para você**, na mesma ordem do app. Perguntas sobre o Fleet e tarefas depois das primeiras 100 continuam no celular. No fim da lista, o relógio informa quantas são.

Toque em qualquer tarefa para ler o título, o resumo de uma linha e o prazo (“Vence amanhã”, “Vence qui.”). Depois, toque em **Conversar**, **Marcar como feita** ou **Adiar**. Não há um botão de envio direto no relógio. O envio só acontece após a leitura e a confirmação na conversa, ou pelo celular ou computador.

Para economizar bateria, o relógio nunca busca atualizações em intervalos fixos. O celular envia tarefas atualizadas quando sua Machine manda uma atualização, depois de uma ação e a cada 15 minutos enquanto houver um relógio pareado, mesmo com o app fechado. Se as tarefas no relógio tiverem mais de 15 minutos, abrir o app, o bloco ou a complicação solicita tarefas atualizadas ao celular.

## A pequena Machine

Adicione o bloco **The Machine** para ver o robô da sua Machine no pulso. O rosto de LED mostra como estão as coisas: tranquila, com a quantidade do que precisa da sua atenção; de vez em quando, pensando enquanto trabalha em algo para **Fazer**; feliz quando tudo está feito; ou dormindo enquanto o celular está desconectado ou ainda não respondeu. Toque nela para abrir o app no relógio.

Se ela dormir porque o celular não respondeu, tentará novamente e vai acordar quando o celular responder. Você não precisa abrir o app.

Nos outros mostradores, nossa complicação é **Tarefas**: ela mostra a quantidade do que precisa da sua atenção e funciona em qualquer mostrador.

### Mostrador da The Machine

No Wear OS 6, o app do relógio inclui seu próprio mostrador. Ele aparece na lista de mostradores quando o app é instalado, mas o mostrador que você está usando só muda se você escolher. Para usar esse mostrador, pressione **Usar mostrador da The Machine** na parte inferior do app no relógio, ou toque no mostrador e mantenha pressionado, depois escolha **The Machine**. O Wear OS pergunta uma vez se o app pode mudar seu mostrador. Se você não permitir, escolha o mostrador na lista.

O botão só aparece enquanto esse não for seu mostrador.

O mostrador exibe a hora e a data, a pequena Machine no centro com um indicador do que precisa da sua atenção e a bateria na parte de baixo. The Machine faz parte do mostrador, não é uma complicação que você possa trocar. Toque nela para abrir o app no relógio. Quando tudo está feito, ela comemora e depois descansa para economizar bateria.

Enquanto algo precisa da sua atenção, ela fica em uma pose por vez e se mexe um pouco quando você olha para o relógio: acenando, lendo, se espreguiçando, tomando café ou ouvindo música. A cada três minutos, ela muda de pose. No fim da noite, boceja e fica nas poses mais tranquilas. No fim de semana, aparece uma borboleta.

Enquanto sua Machine trabalha em algo para **Fazer**, de vez em quando ela aparece trabalhando: digitando, pensando ou lendo o jornal. A contagem não muda. Ela para quando o trabalho termina ou após 10 minutos, se demorar mais que isso.

Você pode escolher os dois anéis nas laterais: eles começam com o clima (ou os passos, se não houver informações do clima) e a frequência cardíaca. Toque no mostrador e mantenha pressionado, depois pressione **Personalizar** para mudar os anéis. Toque em um anel para abrir o app correspondente. O anel de frequência cardíaca abre o app de frequência cardíaca do relógio.

Na tela sempre ativa, o mostrador fica cinza e escuro: sem brilho, cores ou movimento. A pequena Machine mantém a pose e o humor em que estava: tranquila, com a contagem, comemorando ou dormindo. A hora, a bateria, os anéis e a contagem de tarefas continuam sendo atualizados.

## Gravar notas de reunião

Toque em **Gravar reunião** no relógio (ou no bloco **Conversar**). A tela lembra você de avisar as pessoas da reunião que a gravação está ativada. A gravação só começa quando você pressiona **Começar a gravar**.

Durante a gravação, o relógio mostra um cronômetro ao vivo, os botões **Pausar** e **Parar** e um indicador de atividade no mostrador. A gravação pode durar até 2 horas. **Pausar** desliga o microfone e para o cronômetro. **Retomar** continua a mesma gravação.

O relógio ficou sem bateria, reiniciou ou foi atualizado durante a gravação? As notas usam o que foi gravado até então, até o último meio minuto, depois que o relógio estiver ligado novamente e perto do celular. Abra The Machine no relógio para enviar as notas na hora.

O áudio é transmitido para o celular em trechos de 30 segundos. Sua Machine transcreve o conteúdo como faz com a [entrada de voz](voice-input.md), associa a gravação à reunião da agenda que coincidir com ela e cria notas de reunião e tarefas de follow-up. Se houver várias reuniões ao mesmo tempo, uma reunião com outras pessoas tem prioridade sobre uma reunião individual. Uma reunião com link do Zoom, Meet ou Teams tem prioridade sobre uma sem link. Se não houver uma reunião claramente correspondente, as notas são salvas como pessoais.

Quando as notas ficam prontas, o celular e o relógio mostram **Notas prontas**. Uma tarefa chamada **Notas da gravação das 14:02** (ou **Notas de** seguida do nome da reunião) inclui o resumo completo. Toque em **Ler notas** para abri-las. Uma próxima etapa da qual ninguém mais se encarregou fica para você.

O áudio é excluído do relógio e do celular assim que sua Machine confirma que recebeu cada trecho. Nada é enviado a terceiros, exceto ao provedor de IA configurado na sua Machine.

## Ouvir o dia todo

Um experimento, desativado por padrão. Para ativá-lo, use `"wear_listen_all_day": true` nas `config.json` da sua Machine. Ele não aparece em nenhum outro lugar. Depois disso, a tela principal do relógio mostra **Ouvir o dia todo**.

Enquanto o relógio ouve, **Ouvindo o dia todo** aparece no início da tela principal, com um ponto vermelho, e o mostrador exibe o ícone de atividade. Toque uma vez para pausar e desligar o microfone. **Parar de ouvir** encerra a escuta.

O relógio mantém apenas vozes: sons com o tom de alguém falando, que varia como a voz. Cada trecho de fala, que termina após um minuto de silêncio ou ao chegar a 10 minutos, é enviado para sua Machine. Um trecho durante uma reunião da agenda é incluído nas notas dessa reunião.

Os outros trechos são mantidos discretamente como conversas: trechos separados por alguns minutos ou menos são agrupados em uma conversa, com uma transcrição e um conjunto de notas. Eles alimentam a busca, seu Graph e a memória, como suas outras fontes, mas não criam uma tarefa chamada “Notas da sua gravação”. Só algo que realmente exige follow-up vira uma tarefa, como algo que você prometeu ou que alguém pediu, com a conversa como fonte.

Silêncio, ruídos como farfalhar, passos ou trânsito, zumbidos contínuos como os de um ventilador ou geladeira e sons curtos nunca saem do relógio. O mesmo vale para trechos com pouca fala ou músicas que quase não têm pausas, como muitas músicas pop. Conversas na TV ou com música baixa ao fundo são mantidas. Conversas com música quase tão alta quanto as vozes podem não ser. O áudio de cada trecho é excluído do relógio e do celular assim que sua Machine o recebe.

Após uma atualização do app, uma reinicialização do relógio ou uma interrupção para economizar memória, o Android não permite que um app ligue o microfone novamente por conta própria. Nesse caso, o mostrador e as notificações exibem **A escuta parou após uma atualização** (ou após uma reinicialização). Toque uma vez para começar a ouvir de novo. Se você pausou ou parou a escuta, ela continua assim e nenhuma mensagem aparece.

Manter o microfone ligado consome bateria. Por isso, quando está tudo quieto, o relógio só faz amostragens: ouve por meio segundo a cada 5 segundos, com o microfone desligado e o relógio em repouso nos intervalos. Assim que detecta algo que pode ser uma voz, o microfone fica ligado até o fim daquele trecho de fala. Por isso, os primeiros 2 ou 3 segundos de uma conversa geralmente não são captados. Às vezes, até cerca de 5 segundos podem ser perdidos. De qualquer forma, trechos curtos nunca seriam mantidos.

O microfone também desliga sozinho quando o relógio não está no pulso, está no modo hora de dormir ou no modo teatro. A tela principal mostra **Fora do pulso: microfone desligado** ou **Modo hora de dormir: microfone desligado**, e a escuta recomeça sozinha quando o relógio volta ao pulso. Nem todos os relógios informam aos apps quando são retirados do pulso.

Para reduzir o custo do envio, o relógio comprime o áudio para cerca de um décimo do tamanho original (com o app do celular atualizado) e o envia em lotes a cada poucos minutos, em vez de a cada 30 segundos. Quando o relógio está carregando, o envio é feito na hora. Por isso, as notas podem demorar alguns minutos para chegar.

Um segundo experimento, `"listen_richer_notes": true`, deixa as notas mais completas. Um trecho só é associado a uma reunião da qual você vai participar: nunca a uma reunião que você recusou, à reunião de um colega em uma agenda compartilhada da qual você não participa, nem a um bloco de concentração. Se a reunião tiver uma transcrição própria, feita pelo Google Meet, Zoom ou outro app de reunião, as notas são criadas a partir dela depois que a reunião termina.

Com esse recurso ativado, uma conversa fora de uma reunião recebe um título curto que descreve o assunto, em vez de “Conversa”.

Um terceiro experimento, `"listen_voice_labels": true`, identifica quem disse o quê. Sua Machine identifica as pessoas por conta própria: suas falas aparecem como “Você”, e as outras como “Pessoa 2”, “Pessoa 3” e assim por diante. As notas atribuem cada promessa à pessoa que a fez. Quando os participantes da reunião ou um nome dito em voz alta deixam claro quem é a pessoa, as notas usam o nome.

O recurso aprende como é a sua voz apenas com a entrada de voz: primeiro, use-a por cerca de um minuto no total. O que ele aprende fica na sua Machine. Em **Configurações**, **Geral**, **Sua voz**, **Excluir**, você pode apagar esses dados. As outras vozes só são mantidas durante o processamento de um trecho, nunca são salvas, e nenhum áudio sai da sua Machine para isso. Às vezes, os rótulos podem estar errados, principalmente em falas curtas.

Em **Parar de ouvir**, o relógio mostra o consumo de bateria por hora após 15 minutos. Depois, mostra o nível da bateria quando a escuta começou e o nível atual. O tempo no carregador não conta: a medição recomeça quando o relógio é retirado do carregador. Depois que você parar a escuta, o relógio mantém a última medição. Avise as pessoas ao seu redor quando a escuta estiver ativada.

## Quando o celular estiver longe

Se o celular não estiver por perto, o relógio mostra **Celular desconectado**. A conversa ao vivo em **Conversar** precisa do celular e não começa até que ele se reconecte. Ações como **Adicionar tarefa**, **Marcar como feita**, **Adiar** e os trechos gravados de reuniões ficam na fila privada do relógio e são enviados automaticamente quando o celular se reconecta. Se sua Machine não puder ser acessada, as ações ficam na fila e tentam novamente.

Uma gravação aguardando envio nunca é excluída automaticamente. **Gravar reunião** mostra a gravação com as opções **Enviar agora** e **Descartar**.

Tudo que estiver aguardando pertence à Machine em que o celular tinha sessão iniciada quando você criou o conteúdo. Se o celular estiver com a sessão iniciada em outra Machine, o relógio descarta o conteúdo e avisa você, em vez de enviá-lo para ela.
