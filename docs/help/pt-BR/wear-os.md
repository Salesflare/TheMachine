---
title: App para relógios Wear OS
area: getting-started
summary: Adicione tarefas por voz, receba respostas na hora, converse com The Machine, grave notas de reuniões e ouça o dia todo (um experimento) pelo relógio Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 6d163c2abb6684f1
---
O app complementar para Wear OS vem com [The Machine para Android](mobile-app.md) no Google Play (Wear OS 4 ou posterior). Ele usa a conta já conectada no seu celular Android pareado, sem precisar parear ou fazer login no relógio.

O relógio nunca armazena o endereço da sua Machine, cookies ou credenciais. Todas as solicitações vão do relógio para o app no celular pela Wearable Data Layer do Google, e o celular se conecta à sua Machine.

## Configurar

1. Instale The Machine no seu celular Android pelo Google Play e faça login.
2. Abra o Google Play no relógio Wear OS e instale The Machine na seção Apps no seu celular.
3. Suas tarefas chegam automaticamente do celular, sem precisar abrir o app nele. Até as primeiras tarefas chegarem, o relógio mostra **Atualizando…**.
4. Opcional: adicione o bloco **Adicionar tarefa**, o bloco **Conversar**, o bloco **Tarefas**, a complicação **Tarefas** no mostrador e o bloco **The Machine** (a Machine pequena, abaixo).

## Adicionar uma tarefa por voz

**Adicionar tarefa** é o primeiro botão na tela principal do relógio e também tem um bloco próprio. Pressione e diga o que precisa ser feito: o relógio começa a ouvir na hora e, quando você para de falar, sua Machine adiciona o que você disse como tarefa, assim como **Nova tarefa** no app. **Adicionada** mostra o título. Durante alguns minutos, **Desfazer** remove a tarefa como se ela nunca tivesse sido adicionada. Para digitar, pressione **Teclado**. Na primeira vez, o relógio pedirá acesso ao microfone.

Se o celular não estiver por perto, o relógio guarda a tarefa e a envia para sua Machine quando o celular voltar.

## Respostas na hora

Defina The Machine como o app de assistente digital do relógio e mantenha o botão pressionado para fazer uma pergunta. Algumas perguntas comuns recebem resposta em cerca de um segundo, usando as tarefas e reuniões que já estão no relógio, sem chamar uma IA:

- "O que está na minha lista?": quantas tarefas estão em **Para você** e as três primeiras.
- "O que vem a seguir?": a primeira tarefa em **Para você**.
- "Tem algo urgente?": tarefas que vencem hoje ou estão atrasadas.
- "Qual é minha próxima reunião?": a próxima reunião nas 24 horas seguintes e o horário.
- "Adicione … à minha lista" ou "Me lembre de …": adiciona uma tarefa, como **Adicionar tarefa**.

O relógio reconhece essas perguntas no próprio idioma. Toque em uma tarefa na resposta para abri-la ou em **Conversar** para continuar. Qualquer outra pergunta inicia **Conversar** na hora. Faça a pergunta de novo ali. As mesmas perguntas feitas em **Adicionar tarefa** recebem uma resposta em vez de virar uma tarefa.

## Converse ao vivo no pulso

Toque em **Conversar** na tela principal ou no bloco **Conversar**, ou faça outra pergunta ao assistente mantendo o botão pressionado, para iniciar uma conversa completa na barra lateral. Ela percorre **Para você** tarefa por tarefa, lê e altera rascunhos, adia tarefas, marca como feitas, adiciona tarefas, procura pessoas, projetos, reuniões e promessas, lembra conversas anteriores e aceita comandos como "faça" e "relate um bug". Saiba mais em [Conversa ao vivo](talk-live.md#on-your-watch).

Quando outro app abre The Machine, Conversar aguarda você tocar em **Conversar**.

Abra qualquer tarefa no relógio e toque em **Conversar** para falar somente sobre ela (até 10 minutos; a conversa na barra lateral dura até 30 minutos e mostra uma contagem regressiva no último minuto).

O áudio usa o microfone e o alto-falante do relógio ou fones Bluetooth conectados, se houver, e é transmitido pelo celular Android pareado. Fale durante a conversa para interromper. O microfone do relógio fica ligado somente quando **Ao vivo** está ativado e o áudio não está no mudo. O áudio nunca é armazenado. Uma atividade em andamento mantém a conversa ativa com a tela apagada, e dizer tchau encerra a conversa.

Se a conexão com o celular cair por um instante, o relógio mostra **Reconectando…** e retoma a mesma conversa. Se Conversar já estiver aberto no computador, o relógio oferece **Encerrar e começar aqui**.

O envio por voz segue as mesmas regras da sua Machine: o rascunho inteiro é lido em voz alta (destinatários, Cc, Cco, assunto, arquivos e texto), só um sim claro envia, **Desfazer** mostra uma contagem regressiva na tela e por voz, e rascunhos longos demais aguardam a tela do celular ou do computador.

O relógio não mostra os rascunhos nem os marca como vistos. Você pode ler os rascunhos no celular ou no computador.

## Tarefas no pulso

Adicione a complicação **Tarefas** ao mostrador para ver quantas tarefas estão em **Para você**. O número é o mesmo que aparece em **Para você** no app. Toque para abrir o app no relógio. O bloco **Tarefas** mostra os três primeiros títulos, e o app no relógio lista tudo que está em **Para você**, na mesma ordem do app. Perguntas da sua Fleet e tarefas além das 100 primeiras ficam no celular. No fim da lista, o relógio mostra quantas tarefas não foram exibidas.

Toque em qualquer tarefa para ler o título, o resumo de uma linha e a data de vencimento ("Vence amanhã", "Vence qui."). Depois, toque em **Conversar**, **Marcar como feita** ou **Adiar**. Não há um botão para enviar diretamente pelo relógio. O envio só acontece depois da leitura e confirmação em Conversar ou pelo celular ou computador.

Para economizar bateria, o relógio nunca busca atualizações em intervalos programados. O celular envia tarefas atualizadas quando sua Machine manda uma atualização, depois de uma ação e a cada 15 minutos enquanto houver um relógio pareado, mesmo com o app fechado no celular. Se você abrir o app, o bloco ou a complicação no relógio e as tarefas tiverem mais de 15 minutos, o relógio pedirá novas tarefas ao celular.

## A Machine pequena

Adicione o bloco **The Machine** para ver o robô da sua Machine no pulso. O rosto de LED mostra como estão as coisas: tranquilo, com uma contagem do que precisa da sua atenção; ocupado enquanto prepara tarefas em que você tocou em **Fazer**; feliz quando tudo está feito; e dormindo quando o celular está desconectado da conta ou ainda não respondeu. Toque nele para abrir o app no relógio.

Se ele dormir porque o celular não respondeu, tentará de novo automaticamente e vai acordar quando o celular responder. Você não precisa abrir o app.

Nos outros mostradores, nossa complicação é **Tarefas**: ela mostra quantas coisas precisam da sua atenção e funciona em qualquer mostrador.

### Mostrador da The Machine

No Wear OS 6, o app do relógio inclui um mostrador próprio. Ele aparece na lista de mostradores quando o app é instalado, mas o mostrador atual só muda se você escolher esse. Para usar, pressione **Usar mostrador da The Machine** na parte inferior do app no relógio ou toque e segure o mostrador atual e escolha **The Machine**. O Wear OS perguntará uma vez se o app pode mudar o mostrador. Se você disser não, escolha o mostrador na lista.

O botão só aparece enquanto o mostrador ainda não for o seu.

O mostrador exibe a hora e a data, a Machine pequena no centro com um indicador do que precisa da sua atenção e a bateria na parte inferior. A Machine faz parte do mostrador, não é uma complicação que você possa trocar. Toque nela para abrir o app no relógio. A Machine acena quando você levanta o pulso, fica ocupada enquanto prepara tarefas e comemora quando tudo está feito. Depois de cerca de 15 segundos, ela descansa para economizar bateria.

Você escolhe o que aparece nos dois círculos laterais: eles começam com o clima (ou os passos, se não houver informações do clima) e a frequência cardíaca. Toque e segure o mostrador e pressione **Personalizar** para mudar os círculos. Toque em um deles para abrir o app correspondente. O círculo de frequência cardíaca abre o app de frequência cardíaca do relógio.

Na tela sempre ativa, o mostrador fica cinza e escuro: sem brilho, cor ou movimento. A Machine pequena mantém o estado em que está: tranquila com sua contagem, pensando, comemorando ou dormindo. A hora, a bateria, os círculos e a contagem de tarefas continuam sendo atualizados.

## Gravar notas de reunião

Toque em **Gravar reunião** no relógio ou no bloco **Conversar**. A tela lembra você de avisar as pessoas da reunião que a gravação está ligada. A gravação só começa quando você pressiona **Começar a gravar**.

Durante a gravação, o relógio mostra um cronômetro ao vivo, os botões **Pausar** e **Parar** e um indicador de atividade no mostrador. A gravação pode durar até 2 horas. **Pausar** desliga o microfone e para o cronômetro. **Retomar** continua a mesma gravação.

A bateria do relógio acabou, ele reiniciou ou foi atualizado durante a gravação? As notas serão feitas com o que foi gravado até aquele momento, incluindo os últimos 30 segundos, assim que o relógio estiver ligado e perto do celular. Abra The Machine no relógio para enviar as notas na hora.

O áudio é transmitido para o celular em trechos de 30 segundos. Sua Machine transcreve o áudio como faz na [entrada por voz](voice-input.md), identifica a reunião correspondente no calendário e cria notas da reunião e tarefas de follow-up. Quando há várias reuniões ao mesmo tempo, uma reunião com outras pessoas tem prioridade sobre uma reunião individual. Uma reunião com link do Zoom, Meet ou Teams tem prioridade sobre uma sem link. Se não houver uma única reunião claramente correspondente, as notas são salvas como suas.

Quando as notas ficam prontas, o celular e o relógio mostram **Notas prontas**. Uma tarefa chamada **Notas da gravação das 14:02** (ou **Notas de** seguida do nome da reunião) contém o resumo completo, e **Ler notas** abre as notas. Uma próxima etapa que ninguém mais assumiu fica com você.

O áudio é excluído do relógio e do celular assim que sua Machine confirma que recebeu cada trecho. Nada é enviado a terceiros, exceto ao provedor de IA configurado na sua Machine.

## Ouvir o dia todo

Este é um experimento, desativado por padrão. Só fica disponível se você o ativar em `"wear_listen_all_day": true` nas `config.json` da sua Machine. Não é oferecido em nenhum outro lugar. Depois de ativá-lo, a tela principal do relógio mostra **Ouvir o dia todo**.

Enquanto a escuta está ativada, **Ouvindo o dia todo** aparece no início da tela principal com um ponto vermelho, e o mostrador exibe o ícone de atividade. Toque uma vez para pausar e desligar o microfone. **Parar de ouvir** encerra a escuta.

O relógio guarda somente voz: sons com o tom de alguém falando e que variam como a voz. Cada trecho de fala, que termina depois de um minuto de silêncio ou aos 10 minutos, é enviado para sua Machine. Se acontecer durante uma reunião no calendário, o trecho é incluído nas notas da reunião.

Os outros trechos são armazenados discretamente como conversas: trechos separados por poucos minutos ou menos são agrupados em uma conversa, com uma transcrição e um conjunto de notas. Eles alimentam a busca, seu Graph e a memória, como as outras fontes, mas não criam uma tarefa chamada "Notas da sua gravação". Só uma ação de follow-up real vira tarefa, como algo que você prometeu ou que alguém pediu a você, com a conversa como fonte.

Silêncio, ruídos como passos, trânsito ou algo farfalhando, um zumbido constante como o de um ventilador ou geladeira e sons curtos nunca saem do relógio. O mesmo vale para um trecho com pouca fala ou música com poucas pausas, como muitas músicas pop. Conversas com o som de uma TV ou música baixa ao fundo são mantidas. Conversas com música quase tão alta quanto as vozes podem não ser mantidas. O áudio de cada trecho é excluído do relógio e do celular assim que sua Machine o recebe.

Depois de uma atualização do app, uma reinicialização do relógio ou se o relógio interromper a escuta para liberar memória, o Android não permite que o app reative o microfone sozinho. Nesse caso, o mostrador e as notificações mostram **Escuta interrompida após uma atualização** (ou após uma reinicialização). Toque uma vez para voltar a ouvir. Se você pausou ou interrompeu a escuta, ela continua assim e nenhuma mensagem é exibida.

Manter o microfone ligado consome bateria. Por isso, enquanto está em silêncio, o relógio só capta o áudio por meio segundo a cada 5 segundos, com o microfone desligado e o relógio em repouso no intervalo. Assim que detecta algo que pode ser uma voz, o microfone fica ligado até o trecho de fala terminar. Por isso, geralmente os primeiros 2 ou 3 segundos de uma conversa não são captados. Às vezes, pode não captar até cerca de 5 segundos. De qualquer forma, falas curtas nunca eram mantidas.

O microfone também desliga automaticamente quando o relógio não está no seu pulso, está no modo hora de dormir ou no modo teatro. Nesse caso, a tela principal mostra **Fora do pulso: microfone desligado** ou **Hora de dormir: microfone desligado**. A escuta é retomada automaticamente quando o relógio volta ao seu pulso. Nem todos os relógios informam os apps quando são tirados do pulso.

Para reduzir o custo de envio, o relógio comprime o áudio para cerca de um décimo do tamanho original (com o app do celular atualizado) e o envia em lotes a cada poucos minutos, em vez de a cada 30 segundos. Quando o relógio está carregando, o áudio é enviado na hora. Por isso, as notas podem demorar alguns minutos para chegar.

Um segundo experimento, `"listen_richer_notes": true`, deixa as notas mais completas. Um trecho só é associado a uma reunião da qual você vai participar, nunca a uma reunião que você recusou, à reunião de um colega em um calendário compartilhado da qual você não participa ou a um bloco de foco. Quando a reunião tem uma transcrição própria, do Google Meet, Zoom ou outro app de reuniões, as notas são criadas a partir dela depois que a reunião termina.

Com esse experimento ativado, uma conversa fora de uma reunião recebe um título curto sobre o assunto, em vez de "Conversa".

Um terceiro experimento, `"listen_voice_labels": true`, identifica quem disse o quê. Sua Machine diferencia as pessoas que estão falando: suas falas aparecem como "Você", e as outras, como "Pessoa 2", "Pessoa 3" e assim por diante. As notas atribuem cada promessa a quem a fez. Se os convidados da reunião ou um nome dito em voz alta deixarem claro quem é a pessoa, as notas usam o nome.

Sua Machine aprende como é a sua voz apenas com o que você diz usando a entrada por voz. Primeiro, use esse recurso por cerca de um minuto no total. O que ela aprende fica na sua Machine, e em **Configurações**, **Geral**, **Sua voz**, **Excluir**, você pode apagar essas informações. As outras vozes só são mantidas durante o processamento de um trecho, nunca são salvas, e nenhum áudio sai da sua Machine para esse fim. Às vezes, os rótulos podem estar errados, principalmente em falas curtas.

Em **Parar de ouvir**, o relógio mostra o consumo de bateria por hora depois de 15 minutos. Depois, mostra o nível da bateria quando a escuta começou e o nível atual. O tempo no carregador não conta. A medição recomeça quando o relógio é retirado do carregador. Depois que você para a escuta, o relógio mantém a última medição. Avise as pessoas ao seu redor quando a escuta estiver ativada.

## Quando o celular não está por perto

Sem o celular por perto, o relógio mostra **Celular desconectado**. A conversa ao vivo em **Conversar** precisa do celular e não começa até a conexão ser restabelecida. Ações como **Adicionar tarefa**, **Marcar como feita**, **Adiar** e os trechos de reuniões gravadas ficam na fila, em segurança, no relógio e são enviados automaticamente quando o celular se reconecta. Se não for possível acessar sua Machine, as ações ficam na fila e são reenviadas.

Uma gravação que aguarda envio nunca é excluída automaticamente. **Gravar reunião** mostra a gravação com as opções **Enviar agora** e **Descartar**.

Tudo que está aguardando pertence à Machine em que o celular estava conectado quando você criou o conteúdo. Se agora o celular estiver conectado a outra Machine, o relógio descarta o conteúdo e avisa você, em vez de enviá-lo para outra Machine.
