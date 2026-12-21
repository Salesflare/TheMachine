---
title: App do relógio Wear OS
area: getting-started
summary: Adicione tarefas por voz, receba respostas na hora, converse com a The Machine, grave notas de reuniões e ouça o dia todo (um experimento) pelo relógio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 0d3f6cbaac4b34d6
---
O app complementar para Wear OS vem com [The Machine para Android](mobile-app.md) no Google Play (Wear OS 4 ou posterior). Ele usa o login já existente no seu celular Android pareado, sem precisar parear ou fazer login separadamente no relógio.

O relógio nunca armazena o endereço da sua Machine, cookies ou credenciais. Todas as solicitações vão do relógio para o app no celular pela Wearable Data Layer do Google, e o celular se comunica com sua Machine.

## Configurar

1. Instale a The Machine no seu celular Android pelo Google Play e faça login.
2. Abra o Google Play no relógio Wear OS e instale a The Machine em Apps no seu celular.
3. Suas tarefas chegam automaticamente do celular, sem precisar abrir o app. Até as primeiras chegarem, o relógio mostra **Atualizando…**.
4. Opcional: adicione os blocos **Adicionar tarefa**, **Falar** e **Tarefas**, além da complicação **Tarefas** no mostrador do relógio.

## Adicionar uma tarefa por voz

**Adicionar tarefa** é o primeiro botão na tela inicial do relógio e também tem um bloco próprio. Toque nele e diga o que precisa ser feito. O relógio começa a ouvir na hora e, quando você parar de falar, sua Machine adiciona o que você disse como tarefa, assim como **Nova tarefa** faz no app. **Adicionada** mostra o título. Por alguns minutos, **Desfazer** remove a tarefa como se ela nunca tivesse sido adicionada. Para digitar, toque em **Teclado**. Na primeira vez, o relógio pede acesso ao microfone.

Se o celular não estiver por perto, a tarefa fica no relógio e é enviada para sua Machine quando o celular voltar.

## Respostas na hora

Defina a The Machine como app de assistente digital do relógio para pressionar e segurar o botão, pressione-o e faça uma pergunta. Algumas perguntas comuns recebem uma resposta em cerca de um segundo, usando as tarefas e reuniões que já estão no relógio, sem chamar uma IA:

- "O que tem na minha lista?": quantas tarefas estão em **Para você** e as três primeiras.
- "O que vem agora?": a primeira tarefa em **Para você**.
- "Tem algo urgente?": tarefas que vencem hoje ou estão atrasadas.
- "Qual é a minha próxima reunião?": a próxima reunião nas 24 horas seguintes e o horário.
- "Adicione … à minha lista" ou "Me lembre de …": adiciona uma tarefa, como **Adicionar tarefa**.

O relógio reconhece essas perguntas no próprio idioma. Toque em uma tarefa na resposta para abri-la ou em **Falar** para continuar. Qualquer outra pergunta inicia **Falar** na hora. Faça a pergunta novamente por lá. Se você fizer essas mesmas perguntas em **Adicionar tarefa**, o relógio responde em vez de criar uma tarefa.

## Converse ao vivo pelo relógio

Toque em **Falar** na tela inicial ou no bloco **Falar**, ou faça outra pergunta ao assistente que abre ao pressionar e segurar o botão, para iniciar a conversa completa pela barra lateral. Ela percorre **Para você** uma tarefa por vez, lê e altera rascunhos, adia tarefas, marca tarefas como feitas, adiciona tarefas, procura pessoas, projetos, reuniões e promessas, lembra de conversas anteriores e aceita comandos como "faça isso" e "relate um bug". Saiba mais em [Conversa ao vivo](talk-live.md#on-your-watch).

Quando outro app abre a The Machine, a conversa espera você tocar em **Falar**.

Abra qualquer tarefa no relógio e toque em **Falar** para conversar apenas sobre ela (por até 10 minutos. A conversa pela barra lateral dura até 30 minutos e mostra uma contagem regressiva no último minuto).

O áudio usa o microfone e o alto-falante do relógio ou, quando disponíveis, fones de ouvido Bluetooth conectados. A transmissão passa pelo celular Android pareado. Fale por cima para interromper. O microfone do relógio só fica ligado enquanto **Ao vivo** estiver ativo e o áudio não estiver silenciado. O áudio nunca é armazenado. Uma atividade em andamento mantém a conversa ativa com a tela apagada. Dizer "tchau" encerra a conversa.

Se a conexão com o celular cair por um momento, o relógio mostra **Reconectando…** e retoma a mesma conversa. Se a conversa já estiver aberta no computador, o relógio oferece **Encerrar e começar aqui**.

O envio por voz segue as mesmas regras da sua Machine: o rascunho inteiro é lido em voz alta (destinatários, Cc, Bcc, assunto, arquivos e texto), só um "sim" claro envia, **Desfazer** mostra uma contagem regressiva na tela do relógio e por voz, e rascunhos longos demais esperam você usar a tela do celular ou do computador.

O relógio não mostra rascunhos nem os marca como vistos. Você pode ler os rascunhos no celular ou no computador.

## Tarefas no relógio

Adicione a complicação **Tarefas** ao mostrador para ver quantas tarefas estão em **Para você**. É o mesmo número que **Para você** mostra no app. Toque nele para abrir o app no relógio. O bloco **Tarefas** mostra os títulos das três primeiras tarefas, e o app do relógio lista todas as tarefas de **Para você** na mesma ordem do app. As solicitações do seu Fleet e as tarefas depois das 100 primeiras ficam no celular. No fim da lista, o relógio mostra quantas tarefas ficaram de fora.

Toque em uma tarefa para ler o título, o resumo de uma linha e o prazo ("Vence amanhã", "Vence qui."), depois toque em **Falar**, **Marcar como feita** ou **Adiar**. Não há um botão **Enviar** no relógio. O envio acontece somente pela leitura e confirmação em Falar, ou pelo celular ou computador.

Para economizar bateria, o relógio nunca busca atualizações em intervalos fixos. O celular envia tarefas atualizadas quando sua Machine manda uma atualização, depois de uma ação e a cada 15 minutos enquanto o relógio está pareado, mesmo com o app fechado. Se as tarefas estiverem desatualizadas, abrir o app, o bloco ou a complicação pede novas tarefas ao celular.

## Gravar notas de reunião

Toque em **Gravar reunião** no relógio ou no bloco **Falar**. A tela lembra você de avisar às pessoas da reunião que a gravação está ativa. A gravação só começa quando você toca em **Começar gravação**.

Durante a gravação, o relógio mostra um cronômetro ao vivo, os botões **Pausar** e **Parar** e um indicador de atividade no mostrador. É possível gravar por até 2 horas. **Pausar** desliga o microfone e para o cronômetro. **Retomar** continua a mesma gravação.

O áudio é transmitido ao celular em trechos de 30 segundos. Sua Machine transcreve o áudio como faz com a [entrada por voz](voice-input.md), associa a gravação à reunião da agenda que coincidir com ela (somente se houver exatamente uma) e cria notas da reunião e tarefas de follow-up. Se não houver nenhuma reunião coincidente, as notas são salvas como pessoais.

Quando as notas ficam prontas, o celular e o relógio mostram **Notas prontas**. Uma tarefa chamada **Notas da gravação das 14:02** (ou **Notas da reunião** seguida pelo nome da reunião) contém o resumo completo, e **Ler notas** abre as notas. Qualquer próximo passo que ninguém mais assumiu fica para você.

O áudio é apagado do relógio e do celular assim que sua Machine confirma que recebeu cada trecho. Nenhum dado é enviado a terceiros, exceto ao provedor de IA configurado na sua Machine.

## Ouvir o dia todo

Este recurso é experimental e fica desativado até você ativá-lo com `"wear_listen_all_day": true` em `config.json` na sua Machine. Ele não é oferecido em nenhum outro lugar. Depois de ativá-lo, a tela inicial do relógio mostra **Ouvir o dia todo**.

Enquanto estiver ouvindo, **Ouvindo o dia todo** aparece primeiro na tela inicial, com um ponto vermelho, e o mostrador exibe o ícone de atividade. Toque uma vez para pausar e desligar o microfone. **Parar de ouvir** encerra a gravação.

O relógio mantém apenas vozes: sons com o tom de alguém falando, que muda como muda o tom da voz. Cada trecho de fala, que termina após um minuto de silêncio ou ao chegar a 10 minutos, é enviado à sua Machine. Se o trecho acontecer durante uma reunião da agenda, ele é incluído nas notas dessa reunião.

Os outros trechos são salvos discretamente como conversas. Trechos separados por alguns minutos ou menos são agrupados em uma conversa, com uma transcrição e um conjunto de notas. Eles alimentam a busca, seu Graph e a memória, como as outras fontes, mas não criam uma tarefa chamada "Notas da sua gravação". Só um follow-up de verdade vira uma tarefa, como algo que você prometeu fazer ou que alguém pediu, com a conversa como fonte.

Silêncio, ruídos como folhas amassando, passos ou trânsito, zumbidos constantes como os de um ventilador ou geladeira e sons curtos nunca saem do relógio. O mesmo vale para trechos com pouca fala e músicas com poucas pausas, como muitas músicas pop. Conversas que vêm da TV ou acontecem com música baixa ao fundo são mantidas. Já conversas com música quase tão alta quanto a voz podem não ser mantidas. O áudio de cada trecho é apagado do relógio e do celular assim que sua Machine o recebe.

Depois de uma atualização do app, de reiniciar o relógio ou de o relógio interromper o app para liberar memória, o Android não permite que o app ligue o microfone novamente sozinho. Nesse caso, o mostrador e as notificações exibem **A gravação parou após uma atualização** (ou após uma reinicialização). Toque uma vez para voltar a ouvir. Se você pausou ou parou a gravação, ela continua pausada ou parada, sem mostrar nenhuma mensagem.

Deixar o microfone ligado consome bateria. Por isso, enquanto estiver silencioso, o relógio só faz uma amostragem: ouve por meio segundo a cada 5 segundos, com o microfone desligado e o relógio em repouso entre as amostragens. Assim que detecta algo que possa ser uma voz, o microfone fica ligado até o trecho de fala terminar. Por isso, os primeiros 2 ou 3 segundos de uma conversa geralmente não são capturados. Às vezes, podem ser até cerca de 5 segundos. Comentários curtos nunca seriam mantidos de qualquer forma.

O microfone também é desligado automaticamente quando o relógio não está no pulso, no modo hora de dormir ou no modo teatro. A tela inicial mostra **Fora do pulso: microfone desligado** ou **Hora de dormir: microfone desligado**, e a gravação recomeça automaticamente quando você coloca o relógio no pulso. Nem todos os relógios avisam aos apps quando são tirados do pulso.

Para gastar menos dados no envio, o relógio comprime o áudio para cerca de um décimo do tamanho original (com o app do celular atualizado) e o envia em lotes a cada poucos minutos, em vez de a cada 30 segundos. Se estiver carregando, o relógio envia o áudio na hora. Por isso, as notas podem demorar alguns minutos para chegar.

Um segundo experimento, `"listen_richer_notes": true`, deixa as notas mais completas. Um trecho só é associado a uma reunião da qual você vai participar. Nunca a uma reunião que você recusou, à reunião de um colega em uma agenda compartilhada da qual você não participa, ou a um bloco de concentração. Se essa reunião tiver uma transcrição própria, do Google Meet, Zoom ou outro app de reuniões, as notas são feitas com base nessa transcrição, depois que a reunião termina.

Em **Parar de ouvir**, o relógio mostra o consumo de bateria por hora depois de 15 minutos. Em seguida, mostra o nível da bateria no início da gravação e o nível atual. O tempo no carregador não conta. A medição recomeça quando você tira o relógio do carregador. Depois que você para a gravação, o relógio mantém a última medição. Avise às pessoas ao seu redor quando a gravação estiver ativa.

## Quando o celular não está por perto

Se o celular não estiver por perto, o relógio mostra **Celular desconectado**. A conversa ao vivo em **Falar** precisa do celular e só começa quando ele se reconectar. Ações como **Adicionar tarefa**, **Marcar como feita**, **Adiar** e os trechos gravados de reuniões ficam na fila, em segurança no relógio, e são enviados automaticamente quando o celular se reconecta. Se não for possível acessar sua Machine, eles continuam na fila e o relógio tenta enviar novamente.

Uma gravação que está esperando para ser enviada nunca é apagada automaticamente. **Gravar reunião** mostra a gravação com as opções **Enviar agora** e **Descartar**.

Tudo o que está na fila pertence à Machine em que seu celular estava conectado quando você criou o conteúdo. Se agora o celular estiver conectado a outra Machine, o relógio descarta o conteúdo e avisa você, em vez de enviá-lo para essa outra Machine.
