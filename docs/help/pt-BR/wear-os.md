---
title: App do Wear OS para relógio
area: getting-started
summary: Adicione tarefas por voz, receba respostas na hora, converse com a The Machine, grave notas de reuniões e ouça o dia todo (um experimento) pelo relógio Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 915091cccd249be4
---
O app complementar para Wear OS vem com [The Machine para Android](mobile-app.md) no Google Play (Wear OS 4 ou posterior). Ele funciona com a sessão já iniciada no seu celular Android pareado, sem precisar parear nem fazer login no relógio.

O relógio nunca guarda o endereço da sua Machine, cookies ou credenciais. Todas as solicitações vão do relógio para o app do celular pela Wearable Data Layer do Google, e o celular se comunica com sua Machine.

## Configurar

1. Instale The Machine no seu celular Android pelo Google Play e faça login.
2. Abra o Google Play no relógio Wear OS e instale The Machine em Apps no seu celular.
3. Suas tarefas chegam automaticamente do celular, sem precisar abrir o app no celular. Até as primeiras chegarem, o relógio mostra **Atualizando…**.
4. Opcional: adicione o bloco **Adicionar tarefa**, o bloco **Conversar**, o bloco **Tarefas** e a complicação **Tarefas** no mostrador do relógio.

## Adicionar uma tarefa por voz

**Adicionar tarefa** é o primeiro botão na tela principal do relógio e também tem um bloco próprio. Pressione-o e diga o que precisa ser feito. O relógio começa a ouvir na hora e, quando você parar de falar, sua Machine adiciona o que você disse como tarefa, assim como **Nova tarefa** faz no app. **Adicionada** mostra o título. Por alguns minutos, **Desfazer** remove a tarefa como se ela nunca tivesse sido adicionada. Para digitar, pressione **Teclado**. Na primeira vez, o relógio pede acesso ao microfone.

Se o celular não estiver por perto, o relógio guarda a tarefa e ela chega à sua Machine quando o celular voltar.

## Respostas na hora

Defina The Machine como o app de assistente digital do relógio ao pressionar o botão por alguns segundos. Depois, pressione-o e faça uma pergunta. Algumas perguntas comuns recebem resposta em cerca de um segundo, com base nas tarefas e reuniões já disponíveis no relógio, sem uma chamada de IA:

- “O que tem na minha lista?”: quantas tarefas estão em **Para você** e as três primeiras.
- “O que vem agora?”: a primeira tarefa em **Para você**.
- “Tem algo urgente?”: tarefas que vencem hoje ou estão atrasadas.
- “Qual é minha próxima reunião?”: a próxima reunião nas 24 horas seguintes e o horário.
- “Adicione … à minha lista” ou “Lembre-me de …”: adiciona uma tarefa, assim como **Adicionar tarefa**.

O relógio reconhece essas perguntas no próprio idioma. Toque em uma tarefa na resposta para abri-la ou em **Conversar** para continuar. Qualquer outra pergunta inicia **Conversar** na hora. Faça a pergunta novamente por lá. Se você fizer essas mesmas perguntas em **Adicionar tarefa**, o relógio responderá em vez de criar uma tarefa.

## Converse ao vivo no pulso

Toque em **Conversar** na tela principal ou no bloco **Conversar**, ou faça outra pergunta ao assistente digital ao pressionar o botão por alguns segundos, para iniciar a conversa completa na barra lateral. Ela percorre **Para você** tarefa por tarefa, lê e altera rascunhos, adia tarefas, marca como feitas, adiciona tarefas, busca pessoas, projetos, reuniões e promessas, lembra de conversas anteriores e aceita comandos como “faça” e “relate um bug”. Consulte [Conversa ao vivo](talk-live.md#on-your-watch).

Quando outro app abre The Machine, a conversa espera até você tocar em **Conversar**.

Abra qualquer tarefa no relógio e toque em **Conversar** para falar apenas sobre ela (por até 10 minutos; a conversa na barra lateral dura até 30 minutos e mostra uma contagem regressiva no último minuto).

O áudio usa o microfone e o alto-falante do relógio ou, se houver, fones Bluetooth conectados. Ele é transmitido pelo celular Android pareado. Você pode interromper a conversa falando. O microfone do relógio fica ligado apenas enquanto **Ao vivo** estiver ativo e o som não estiver silenciado. O áudio nunca é armazenado. Uma atividade em andamento mantém a conversa ativa com a tela apagada. Diga tchau para encerrá-la.

Se a conexão com o celular cair por um instante, o relógio mostra **Reconectando…** e retoma a mesma conversa. Se a conversa já estiver aberta no computador, o relógio oferece **Encerrar e iniciar aqui**.

O envio por voz segue as mesmas regras da sua Machine: o rascunho inteiro é lido em voz alta (destinatários, Cc, Cco, assunto, arquivos e texto), só um “sim” claro envia, **Desfazer** faz a contagem regressiva na tela do relógio e por voz, e rascunhos longos demais esperam até você usar a tela do celular ou do computador.

O relógio não mostra rascunhos nem os marca como vistos. Você pode ler os rascunhos no celular ou no computador.

## Tarefas no pulso

Adicione a complicação **Tarefas** ao mostrador do relógio para ver quantas tarefas estão em **Para você**. O número é o mesmo que aparece em **Para você** no app. Toque para abrir o app no relógio. O bloco **Tarefas** mostra os títulos das três primeiras tarefas, e o app do relógio lista tudo em **Para você**, na mesma ordem do app. As tarefas do seu Fleet e as que passam da 100ª ficam no celular. No fim da lista, o relógio mostra quantas tarefas ficaram de fora.

Toque em uma tarefa para ler o título, o resumo de uma linha e a data de vencimento (“Vence amanhã”, “Vence qui.”). Depois, toque em **Conversar**, **Marcar como feito** ou **Adiar**. Não há um botão Enviar direto no relógio. O envio só acontece pela leitura e confirmação em Conversar, ou pelo celular ou computador.

Para economizar bateria, o relógio nunca busca atualizações em intervalos fixos. O celular envia tarefas atualizadas quando sua Machine envia uma atualização, depois de uma ação e a cada 15 minutos enquanto houver um relógio pareado, mesmo que o app do celular esteja fechado. Se você abrir o app, o bloco ou a complicação no relógio e as tarefas tiverem mais de 15 minutos, o relógio pedirá novas tarefas ao celular.

## Gravar notas de reunião

Toque em **Gravar reunião** no relógio ou no bloco **Conversar**. A tela lembra você de avisar às pessoas da reunião que a gravação está ativada. A gravação só começa quando você pressiona **Iniciar gravação**.

Durante a gravação, o relógio mostra um cronômetro ao vivo, os botões **Pausar** e **Parar** e um indicador de atividade no mostrador. É possível gravar por até 2 horas. **Pausar** desliga o microfone e para o cronômetro. **Retomar** continua a mesma gravação.

O áudio é enviado ao celular em trechos de 30 segundos. Sua Machine transcreve o áudio como em [entrada de voz](voice-input.md), identifica a reunião do calendário que coincide com a gravação e cria notas da reunião e tarefas de follow-up. Se houver várias reuniões ao mesmo tempo, uma reunião com outras pessoas tem prioridade sobre uma reunião individual. Reuniões com um link do Zoom, Meet ou Teams têm prioridade sobre as que não têm link. Se não houver uma reunião claramente correspondente, as notas são salvas como suas.

Quando as notas estiverem prontas, o celular e o relógio mostram **Notas prontas**. Uma tarefa chamada **Notas da gravação das 14:02** (ou **Notas de** seguida do nome da reunião) inclui o resumo completo, e **Ler notas** abre as notas. Uma próxima etapa que ninguém mais assumiu fica com você.

O áudio é apagado do relógio e do celular assim que sua Machine confirma o recebimento de cada trecho. Nada é enviado a terceiros, exceto ao provedor de IA configurado na sua Machine.

## Ouvir o dia todo

Este é um experimento, desativado por padrão. Para ativá-lo, use `"wear_listen_all_day": true` nas `config.json` da sua Machine. Ele não está disponível em nenhum outro lugar. Depois de ativá-lo, a tela principal do relógio mostra **Ouvir o dia todo**.

Enquanto o relógio ouve, **Ouvindo o dia todo** aparece primeiro na tela principal, com um ponto vermelho, e um ícone de atividade aparece no mostrador. Toque uma vez para pausar e desligar o microfone. **Parar de ouvir** encerra a escuta.

O relógio guarda apenas vozes: sons com o tom de alguém falando, que muda como a voz. Cada trecho de fala, que termina depois de um minuto de silêncio ou ao completar 10 minutos, é enviado à sua Machine. Um trecho gravado durante uma reunião do calendário é incluído nas notas dessa reunião.

Os outros trechos são guardados discretamente como conversas. Trechos separados por poucos minutos ou menos são agrupados em uma conversa, com uma transcrição e um conjunto de notas. Eles alimentam a busca, seu Graph e a memória como as outras fontes, mas não criam uma tarefa “Notas da sua gravação”. Só um follow-up de verdade vira uma tarefa, como algo que você prometeu ou que alguém pediu, com a conversa como fonte.

Silêncio, ruídos como farfalhar, passos ou trânsito, zumbidos contínuos como os de um ventilador ou de uma geladeira e sons curtos nunca saem do relógio. O mesmo vale para trechos com pouca fala e músicas com poucas pausas, como muitas músicas pop. Conversas na TV ou com música baixa ao fundo são guardadas. Conversas sobre música quase tão alta quanto a voz talvez não sejam. O áudio de cada trecho é apagado do relógio e do celular assim que sua Machine o recebe.

Depois de uma atualização do app, de uma reinicialização do relógio ou se o relógio interromper o app para liberar memória, o Android não permite que o app ligue o microfone novamente por conta própria. Nesse caso, o mostrador e as notificações mostram **Escuta interrompida após uma atualização** (ou após uma reinicialização). Toque uma vez para voltar a ouvir. Se você pausou ou encerrou a escuta, ela continua assim e nada é mostrado.

Manter o microfone aberto consome bateria. Por isso, quando está tudo quieto, o relógio só faz uma amostragem: ouve por meio segundo a cada 5 segundos e fica com o microfone desligado e em repouso nos intervalos. Assim que detecta algo que possa ser uma voz, mantém o microfone ligado até o trecho de fala terminar. Por isso, geralmente os primeiros 2 ou 3 segundos de uma conversa não são gravados. Em alguns casos, podem ser até cerca de 5 segundos. De qualquer forma, falas curtas nunca seriam guardadas.

O microfone também desliga automaticamente quando o relógio não está no pulso, está no modo hora de dormir ou no modo teatro. A tela principal mostra **Fora do pulso: microfone desligado** ou **Hora de dormir: microfone desligado**. A escuta recomeça automaticamente quando o relógio volta ao pulso. Nem todos os relógios avisam os apps quando são tirados do pulso.

Para reduzir o custo de envio, o relógio comprime o áudio para cerca de um décimo do tamanho original (com o app do celular atualizado) e envia lotes a cada poucos minutos, em vez de a cada 30 segundos. Quando está carregando, envia na hora. Por isso, as notas podem demorar alguns minutos para chegar.

Um segundo experimento, `"listen_richer_notes": true`, deixa as notas mais completas. Um trecho só é associado a uma reunião em que você vai participar: nunca a uma que você recusou, à reunião de um colega em um calendário compartilhado da qual você não faz parte ou a um bloco de foco. Se a reunião tiver uma transcrição própria, do Google Meet, Zoom ou outro app de reuniões, as notas serão criadas com base nela quando a reunião terminar.

Quando esse recurso está ativado, uma conversa que não acontece durante uma reunião recebe um título curto que descreve o assunto, em vez de “Conversa”.

Um terceiro experimento, `"listen_voice_labels": true`, identifica quem disse o quê. Sua Machine distingue as pessoas que estão falando: suas falas aparecem como “Você” e as outras como “Pessoa 2”, “Pessoa 3” e assim por diante. Nas notas, cada promessa fica associada à pessoa que a fez. Quando os convidados da reunião ou um nome dito em voz alta deixam claro quem é a pessoa, as notas usam o nome dela.

Sua Machine aprende como você fala apenas com a entrada de voz que você usa. Primeiro, use a entrada de voz por cerca de um minuto no total. O que ela aprende fica na sua Machine. Em **Configurações**, **Geral**, **Sua voz**, **Excluir**, você pode apagar esses dados. As outras pessoas só são identificadas enquanto um trecho está sendo processado. Os dados nunca são salvos e nenhum áudio sai da sua Machine para isso. Às vezes, os rótulos podem estar errados, principalmente em falas curtas.

Em **Parar de ouvir**, o relógio mostra o consumo de bateria por hora depois de 15 minutos. Em seguida, mostra o nível da bateria quando a escuta começou e o nível atual. O tempo no carregador não conta. A contagem recomeça quando o relógio é retirado do carregador. Depois que você para a escuta, o relógio mantém a última leitura. Avise às pessoas ao seu redor quando a escuta estiver ativada.

## Quando o celular não está por perto

Se o celular não estiver por perto, o relógio mostra **Celular desconectado**. A conversa ao vivo em **Conversar** precisa do celular e não começa até a conexão ser restabelecida. Ações como **Adicionar tarefa**, **Marcar como feito**, **Adiar** e trechos de reuniões gravadas ficam na fila privada do relógio e são enviados automaticamente quando o celular se reconecta. Se não for possível acessar sua Machine, elas ficam na fila e o relógio tenta novamente.

Uma gravação que está esperando para ser enviada nunca é apagada automaticamente. Em **Gravar reunião**, ela aparece com as opções **Enviar agora** e **Descartar**.

Tudo o que está na fila pertence à Machine em que o celular estava conectado quando você criou o conteúdo. Se o celular estiver conectado a outra Machine agora, o relógio descarta o conteúdo e avisa você, em vez de enviá-lo para lá.
