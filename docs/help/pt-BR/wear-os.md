---
title: App para Wear OS
area: getting-started
summary: Adicione tarefas por voz, receba respostas instantâneas, converse com The Machine, grave notas de reunião e ouça o dia todo (um experimento) pelo relógio com Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 56b8edaedfccd616
---
O app complementar para Wear OS vem com [The Machine para Android](mobile-app.md) no Google Play (Wear OS 4 ou posterior). Ele usa a sessão iniciada no seu celular Android pareado, sem precisar parear ou fazer login separadamente no relógio.

O relógio nunca armazena o endereço da sua Machine, cookies ou credenciais. Todas as solicitações vão do relógio para o app no celular pela Wearable Data Layer do Google, e o celular se comunica com sua Machine.

## Configurar

1. Instale The Machine no seu celular Android pelo Google Play e faça login.
2. Abra o Google Play no relógio com Wear OS e instale The Machine em Apps no seu celular.
3. Suas tarefas chegam automaticamente do celular, sem precisar abrir o app no celular. Até as primeiras chegarem, o relógio mostra **Atualizando…**.
4. Opcional: adicione o bloco **Adicionar tarefa**, o bloco **Conversar**, o bloco **Tarefas**, a complicação **Tarefas** no mostrador e o bloco **The Machine** (a pequena Machine, abaixo).

## Adicionar uma tarefa por voz

**Adicionar tarefa** é o primeiro botão na tela principal do relógio e também tem um bloco próprio. Toque nele e diga o que precisa ser feito: o relógio começa a ouvir na hora e, quando você para de falar, sua Machine adiciona o que foi dito como uma tarefa, assim como **Nova tarefa** no app. **Adicionada** mostra o título. Por alguns minutos, **Desfazer** remove a tarefa como se ela nunca tivesse sido adicionada. Para digitar, toque em **Teclado**. Na primeira vez, o relógio pede acesso ao microfone.

Se o celular não estiver por perto, a tarefa fica no relógio e vai para sua Machine quando o celular estiver novamente conectado.

## Respostas instantâneas

Defina The Machine como o app de assistente digital do relógio ao manter o botão pressionado. Depois, mantenha o botão pressionado e faça uma pergunta. Algumas perguntas comuns recebem uma resposta em cerca de um segundo, com base nas tarefas e reuniões que já estão no relógio, sem uma chamada de IA:

- "O que tem na minha lista?": quantas tarefas aguardam em **Para você** e as três primeiras.
- "O que vem agora?": a primeira tarefa em **Para você**.
- "Tem algo urgente?": tarefas que vencem hoje ou estão atrasadas.
- "Qual é minha próxima reunião?": a próxima reunião nas 24 horas seguintes e o horário.
- "Adicione … à minha lista" ou "Lembre-me de …": adiciona uma tarefa, como **Adicionar tarefa**.

O relógio reconhece essas perguntas no idioma dele. Toque em uma tarefa na resposta para abri-la ou em **Conversar** para continuar. Qualquer outra pergunta inicia **Conversar** na hora. Faça a pergunta novamente por lá. Se você fizer essas mesmas perguntas em **Adicionar tarefa**, receberá uma resposta em vez de criar uma tarefa.

## Converse ao vivo pelo relógio

Toque em **Conversar** na tela principal ou no bloco **Conversar**, ou faça outra pergunta ao assistente ao manter o botão pressionado, para iniciar a conversa completa na barra lateral. Ela percorre **Para você** item por item, lê e altera rascunhos, adia tarefas, marca tarefas como feitas, adiciona tarefas, procura pessoas, projetos, reuniões e promessas, lembra conversas anteriores e entende pedidos como "faça isso" e "relate um bug". Saiba mais em [Conversa ao vivo](talk-live.md#on-your-watch).

Quando outro app abre The Machine, a conversa espera até você tocar em **Conversar**.

Abra qualquer tarefa no relógio e toque em **Conversar** para falar apenas sobre ela (por até 10 minutos; a conversa na barra lateral dura até 30 minutos e mostra uma contagem regressiva no último minuto).

O áudio usa o microfone e o alto-falante do relógio ou, quando disponíveis, fones Bluetooth conectados. Ele é transmitido pelo celular Android pareado. Fale por cima para interromper. O microfone do relógio só fica ligado quando **Ao vivo** está ativo e o áudio não está no mudo. O áudio nunca é armazenado. Uma atividade em andamento mantém a conversa ativa com a tela apagada. Dizer "tchau" encerra a conversa.

Se a conexão com o celular cair por um momento, o relógio mostra **Reconectando…** e retoma a mesma conversa. Se a conversa já estiver aberta no computador, o relógio oferece **Encerrar e começar aqui**.

O envio por voz segue as mesmas regras da sua Machine: o rascunho inteiro é lido em voz alta (destinatários, Cc, Cco, assunto, arquivos e texto), só um "sim" claro envia, **Desfazer** mostra uma contagem regressiva na tela do relógio e por voz, e rascunhos longos demais aguardam a tela do celular ou do computador.

O relógio não mostra rascunhos nem os marca como vistos. Você pode ler os rascunhos no celular ou no computador.

## Tarefas no relógio

Adicione a complicação **Tarefas** ao mostrador para ver quantas tarefas aguardam em **Para você**. É o mesmo número exibido em **Para você** no app. Toque nela para abrir o app no relógio. O bloco **Tarefas** mostra os três primeiros títulos, e o app no relógio lista tudo em **Para você**, na mesma ordem do app. Pedidos da sua Fleet e tarefas além das 100 primeiras continuam no celular. No fim da lista, aparece a quantidade de tarefas que ficaram de fora.

Toque em uma tarefa para ler o título, o resumo em uma linha e a data de vencimento ("Vence amanhã", "Vence qui."). Depois, toque em **Conversar**, **Marcar como feita** ou **Adiar**. Não há um botão para enviar diretamente pelo relógio. O envio só acontece após a leitura e a confirmação em Conversar, ou pelo celular ou computador.

Para economizar bateria, o relógio nunca verifica se há atualizações em intervalos definidos. O celular envia tarefas atualizadas quando sua Machine envia uma atualização, depois de uma ação e a cada 15 minutos enquanto houver um relógio pareado, mesmo que o app no celular esteja fechado. Se as tarefas estiverem desatualizadas, abrir o app, o bloco ou a complicação no relógio solicita tarefas atualizadas ao celular.

## A pequena Machine

Adicione o bloco **The Machine** para ver o robô da sua Machine no pulso. O rosto de LED mostra como estão as coisas: tranquilo, com a quantidade do que precisa da sua atenção; ocupado enquanto prepara tarefas para as quais você tocou em **Fazer**; feliz quando tudo está feito; e dormindo até você entrar na sua conta pelo celular. Toque nele para abrir o app no relógio.

Nos outros mostradores, nossa complicação é **Tarefas**: ela mostra a quantidade do que precisa da sua atenção e funciona em qualquer mostrador.

### Mostrador da The Machine

No Wear OS 6, o app para relógio inclui seu próprio mostrador. Ele aparece na lista de mostradores quando o app é instalado, mas o mostrador que você usa só muda se você escolher este. Para usar o mostrador, toque em **Usar o mostrador da The Machine** na parte de baixo do app no relógio ou mantenha o dedo sobre o mostrador atual e escolha **The Machine**. O Wear OS pergunta uma vez se o app pode mudar o mostrador. Se você disser que não, escolha **The Machine** na lista.

O botão só aparece enquanto o mostrador ainda não for o seu.

O mostrador exibe a hora e a data, a pequena Machine no centro com um indicador do que precisa da sua atenção e o nível da bateria na parte de baixo. A Machine faz parte do mostrador, não é uma complicação que você possa trocar. Toque nela para abrir o app no relógio. A Machine acena quando você levanta o pulso, fica ocupada enquanto prepara tarefas e comemora quando tudo está feito. Depois de cerca de 15 segundos, ela descansa para economizar bateria.

Você escolhe o que aparece nos dois anéis nas laterais: eles começam com o clima (ou os passos, quando não há informações sobre o clima) e a frequência cardíaca. Mantenha o dedo sobre o mostrador e toque em **Personalizar** para alterá-los. Toque em um anel para abrir o app correspondente. O anel da frequência cardíaca abre o app de frequência cardíaca do relógio.

Com a tela sempre ativa, o mostrador fica cinza e escuro: sem brilho, cor ou movimento. A hora, a bateria, os anéis e a quantidade de tarefas continuam atualizados.

## Gravar notas de reunião

Toque em **Gravar reunião** no relógio ou no bloco **Conversar**. A tela lembra você de avisar às pessoas da reunião que a gravação está ativa. A gravação só começa quando você toca em **Começar a gravar**.

Durante a gravação, o relógio mostra um cronômetro ao vivo, os botões **Pausar** e **Parar** e um indicador de atividade no mostrador. É possível gravar por até 2 horas. **Pausar** desliga o microfone e para o cronômetro. **Retomar** continua a mesma gravação.

A bateria do relógio acabou, ele reiniciou ou foi atualizado no meio da gravação? As notas serão feitas com o que foi gravado até então, incluindo os últimos 30 segundos, assim que o relógio estiver ligado e perto do celular. Abra The Machine no relógio para enviar as notas na hora.

O áudio é transmitido ao celular em clipes de 30 segundos. Sua Machine transcreve o áudio como faz com a [entrada por voz](voice-input.md), associa a gravação à reunião da agenda que acontece no mesmo horário e cria notas da reunião e tarefas de follow-up. Se houver várias reuniões ao mesmo tempo, uma reunião com outras pessoas tem prioridade sobre uma reunião individual. Uma reunião com um link do Zoom, Meet ou Teams tem prioridade sobre uma sem link. Se não houver uma reunião claramente identificável, as notas são salvas como suas.

Quando as notas ficam prontas, o celular e o relógio mostram **Notas prontas**. Uma tarefa chamada **Notas da gravação das 14:02** (ou **Notas de** seguida do nome da reunião) contém o resumo completo, e **Ler notas** abre as notas. Uma próxima etapa que ninguém mais assumiu fica atribuída a você.

O áudio é excluído do relógio e do celular assim que sua Machine confirma que recebeu cada clipe. Nenhum dado é enviado a terceiros, exceto ao provedor de IA configurado na sua Machine.

## Ouvir o dia todo

Este é um experimento, desativado por padrão. Para ativá-lo, use `"wear_listen_all_day": true` em `config.json` na sua Machine. Ele não é oferecido em nenhum outro lugar. Depois de ativá-lo, a tela principal do relógio mostra **Ouvir o dia todo**.

Enquanto o relógio ouve, **Ouvindo o dia todo** aparece no início da tela principal, com um ponto vermelho, e o mostrador exibe o ícone de atividade. Toque uma vez para pausar e desligar o microfone. **Parar de ouvir** encerra a função.

O relógio só mantém trechos de voz: sons com o tom de alguém falando e que variam como a voz. Cada trecho de fala, que termina após um minuto de silêncio ou ao completar 10 minutos, é enviado à sua Machine. Se o trecho acontecer durante uma reunião da agenda, ele é incluído nas notas da reunião.

Os demais trechos são guardados discretamente como conversas: trechos separados por poucos minutos ou menos são agrupados em uma conversa, com uma transcrição e um conjunto de notas. Eles alimentam a busca, seu Graph e a memória, como as outras fontes, mas não criam uma tarefa chamada "Notas da sua gravação". Só uma ação de follow-up de verdade vira uma tarefa, por exemplo, algo que você prometeu ou que alguém pediu, com a conversa como origem.

Silêncio, ruídos como o de algo farfalhando, passos ou trânsito, um zumbido constante como o de um ventilador ou geladeira e sons curtos nunca saem do relógio. O mesmo vale para trechos com pouca fala ou música quase sem pausas, como muitas músicas pop. Conversas na TV ou com música baixa ao fundo são mantidas. Conversas com música quase tão alta quanto a fala podem não ser mantidas. O áudio de cada trecho é excluído do relógio e do celular assim que sua Machine o recebe.

Após uma atualização do app, uma reinicialização do relógio ou se o relógio parar o app para liberar memória, o Android não permite que o app ligue o microfone novamente por conta própria. Nesse caso, o mostrador e as notificações exibem **A gravação parou após uma atualização** (ou após uma reinicialização). Toque uma vez para começar a ouvir de novo. Se você pausou ou parou a função, ela continua assim e nenhuma mensagem é exibida.

Manter o microfone aberto consome bateria. Por isso, enquanto está tudo quieto, o relógio só faz amostragens: ouve por meio segundo a cada 5 segundos, com o microfone desligado e o relógio em repouso entre as amostragens. Assim que detecta algo que pode ser uma voz, o microfone fica ligado até o fim daquele trecho de fala. Por isso, os primeiros 2 ou 3 segundos de uma conversa geralmente não são capturados. Às vezes, podem passar até cerca de 5 segundos. De qualquer forma, trechos curtos nunca seriam mantidos.

O microfone também desliga sozinho quando o relógio não está no pulso, está no modo hora de dormir ou no modo teatro. A tela principal mostra **Fora do pulso: microfone desligado** ou **Hora de dormir: microfone desligado**. A função volta a ouvir automaticamente quando o relógio está novamente no pulso. Nem todos os relógios avisam os apps quando são retirados do pulso.

Para gastar menos com o envio, o relógio comprime o áudio para cerca de um décimo do tamanho original, se o app do celular estiver atualizado, e o envia em lotes a cada poucos minutos, em vez de a cada 30 segundos. Enquanto o relógio carrega, o envio é imediato. Por isso, as notas podem demorar alguns minutos para chegar.

Um segundo experimento, `"listen_richer_notes": true`, deixa as notas mais completas. Um trecho só é associado a uma reunião da qual você vai participar: nunca a uma reunião que você recusou, à reunião de um colega em uma agenda compartilhada da qual você não participa ou a um bloco de foco. Se a reunião tiver uma transcrição própria, do Google Meet, Zoom ou outro app de reuniões, as notas serão feitas com base nela depois que a reunião terminar.

Quando esse recurso está ativado, uma conversa fora de uma reunião recebe um título curto que descreve o assunto, em vez de "Conversa".

Um terceiro experimento, `"listen_voice_labels": true`, identifica quem disse cada coisa. Sua Machine distingue as pessoas que estão falando: suas falas aparecem como "Você", e as demais como "Pessoa 2", "Pessoa 3" e assim por diante. As notas atribuem cada promessa à pessoa que a fez. Quando os convidados da reunião ou um nome mencionado em voz alta deixam claro quem é a pessoa, as notas usam o nome dela.

O recurso aprende como é a sua voz apenas com suas próprias gravações de entrada por voz. Primeiro, use a entrada por voz por cerca de um minuto no total. O que o recurso aprende fica na sua Machine. Em **Configurações**, **Geral**, **Sua voz**, **Excluir**, você pode apagar esses dados. As vozes de outras pessoas só são mantidas durante o processamento de um trecho e nunca são salvas. Nenhum áudio sai da sua Machine para isso. Às vezes, os rótulos podem estar errados, principalmente em falas curtas.

Em **Parar de ouvir**, o relógio mostra o consumo de bateria por hora depois de 15 minutos. Em seguida, mostra o nível da bateria quando você começou a ouvir e o nível atual. O tempo no carregador não conta: a medição recomeça quando o relógio é retirado do carregador. Depois que você parar, o relógio mantém a última medição. Avise as pessoas ao seu redor quando a função estiver ativa.

## Quando o celular não estiver por perto

Se o celular não estiver por perto, o relógio mostra **Celular desconectado**. A conversa ao vivo em **Conversar** precisa do celular e não começa até que ele se reconecte. Ações como **Adicionar tarefa**, **Marcar como feita**, **Adiar** e os clipes de reuniões gravadas ficam salvos em segurança no relógio e são enviados automaticamente quando o celular se reconecta. Se não for possível acessar sua Machine, as ações ficam na fila e tentam novamente.

Uma gravação que está aguardando envio nunca é excluída automaticamente. Em **Gravar reunião**, ela aparece com as opções **Enviar agora** e **Descartar**.

Tudo o que estiver aguardando pertence à Machine em que você tinha feito login no celular quando criou o conteúdo. Se agora você estiver conectado a outra Machine no celular, o relógio descarta o conteúdo e avisa você, em vez de enviá-lo para a outra Machine.
