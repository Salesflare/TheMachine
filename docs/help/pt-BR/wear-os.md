---
title: App da The Machine para relógios Wear OS
area: getting-started
summary: Adicione tarefas por voz, receba respostas na hora, converse com The Machine, grave notas de reuniões e ouça o dia todo (experimento) no seu relógio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 80e4443b71158df6
---
O app complementar para Wear OS vem com [The Machine para Android](mobile-app.md) no Google Play (Wear OS 4 ou posterior). Ele usa a sessão iniciada no seu celular Android pareado. Não é preciso parear nem fazer login no relógio.

O relógio nunca armazena o endereço da sua Machine, cookies ou credenciais. Todas as solicitações vão do relógio para o app no celular pela Wearable Data Layer do Google, e o celular se comunica com sua Machine.

## Configurar

1. Instale The Machine no seu celular Android pelo Google Play e faça login.
2. Abra o Google Play no relógio Wear OS e instale The Machine em Apps no seu celular.
3. Suas tarefas chegam automaticamente do celular, sem precisar abrir o app. Até as primeiras chegarem, o relógio mostra **Atualizando…**.
4. Opcional: adicione os blocos **Adicionar tarefa**, **Conversar** e **Tarefas**, além da complicação **Tarefas** no mostrador do relógio.

## Adicionar uma tarefa por voz

**Adicionar tarefa** é o primeiro botão na tela principal do relógio e também tem seu próprio bloco. Toque nele e diga o que precisa ser feito. O relógio começa a ouvir na hora e, quando você para de falar, sua Machine adiciona o que você disse como uma tarefa, assim como **Nova tarefa** no app. **Adicionada** mostra o título da tarefa. Por alguns minutos, **Desfazer** remove a tarefa como se ela nunca tivesse sido adicionada. Para digitar, toque em **Teclado**. Na primeira vez, o relógio pede acesso ao microfone.

Se o celular não estiver por perto, a tarefa fica no relógio e vai para sua Machine quando o celular se reconectar.

## Respostas na hora

Defina a The Machine como o app de assistente digital do relógio para manter pressionado o botão e fazer uma pergunta. Algumas perguntas comuns recebem uma resposta em cerca de um segundo, com base nas tarefas e reuniões que já estão no relógio, sem chamar uma IA:

- «O que tem na minha lista?»: quantas tarefas estão em **Para você** e as três primeiras.
- «O que vem a seguir?»: a primeira tarefa em **Para você**.
- «Tem algo urgente?»: tarefas que vencem hoje ou estão atrasadas.
- «Quando é minha próxima reunião?»: a próxima reunião nas próximas 24 horas e o horário.
- «Adicione … à minha lista» ou «Me lembre de …»: adiciona uma tarefa, como **Adicionar tarefa**.

O relógio reconhece essas perguntas no idioma dele. Toque em uma tarefa na resposta para abri-la ou em **Conversar** para continuar. Qualquer outra pergunta inicia **Conversar** na hora. Faça a pergunta novamente por lá. Se você disser as mesmas frases em **Adicionar tarefa**, o relógio responde em vez de criar uma tarefa.

## Converse ao vivo no pulso

Toque em **Conversar** na tela principal ou no bloco **Conversar**, ou faça outra pergunta ao assistente pressionando o botão, para iniciar a conversa completa da barra lateral. Ela percorre **Para você** tarefa por tarefa, lê e altera rascunhos, adia tarefas, marca como feitas, adiciona tarefas, busca pessoas, projetos, reuniões e promessas, lembra conversas anteriores e aceita comandos como «faça isso» e «informe um bug». Saiba mais em [Conversa ao vivo](talk-live.md#on-your-watch).

Quando outro app abre The Machine, a conversa espera você tocar em **Conversar**.

Abra qualquer tarefa no relógio e toque em **Conversar** para falar só sobre ela (por até 10 minutos; a conversa na barra lateral dura até 30 minutos e mostra uma contagem regressiva no último minuto).

O áudio usa o microfone e o alto-falante do relógio ou, se estiverem conectados, fones Bluetooth. A transmissão passa pelo celular Android pareado. Você pode interromper falando. O microfone do relógio fica ligado somente quando **Ao vivo** está ativado e o áudio não está silenciado. O áudio nunca é armazenado. Uma atividade em andamento mantém a conversa ativa com a tela apagada. Dizer tchau encerra a conversa.

Se a conexão com o celular cair por alguns instantes, o relógio mostra **Reconectando…** e retoma a mesma conversa. Se a conversa já estiver aberta no computador, o relógio oferece **Encerrar e começar aqui**.

O envio por voz segue as mesmas regras da sua Machine: o rascunho inteiro é lido em voz alta (destinatários, Cc, Cco, assunto, arquivos e texto), só um «sim» claro envia, **Desfazer** faz a contagem regressiva na tela do relógio e por voz, e rascunhos longos demais aguardam você usar a tela do celular ou do computador.

O relógio não mostra rascunhos nem os marca como vistos. Você pode ler os rascunhos no celular ou no computador.

## Tarefas no pulso

Adicione a complicação **Tarefas** ao mostrador para ver quantas tarefas estão em **Para você**. O número é o mesmo que aparece em **Para você** no app. Toque para abrir o app no relógio. O bloco **Tarefas** mostra os títulos das três primeiras tarefas, e o app do relógio lista todas as tarefas de **Para você** na mesma ordem do app. Perguntas do seu Fleet e tarefas que não estejam entre as 100 primeiras ficam no celular. No fim da lista, o relógio mostra quantas são.

Toque em uma tarefa para ler o título, o resumo de uma linha e o prazo («Vence amanhã», «Vence qui.»). Depois, toque em **Conversar**, **Marcar como feita** ou **Adiar**. Não há um botão **Enviar** no relógio. O envio só acontece depois da leitura e da confirmação na conversa, ou pelo celular ou computador.

Para economizar bateria, o relógio nunca busca atualizações em intervalos definidos. O celular envia tarefas atualizadas quando sua Machine manda uma atualização, após uma ação e a cada 15 minutos enquanto houver um relógio pareado, mesmo que o app no celular esteja fechado. Se as tarefas forem mais antigas, abrir o app, o bloco ou a complicação no relógio solicita tarefas atualizadas ao celular.

## Gravar notas de reuniões

Toque em **Gravar reunião** no relógio ou no bloco **Conversar**. A tela lembra você de avisar às pessoas na reunião que a gravação está ativada. A gravação só começa quando você toca em **Iniciar gravação**.

Durante a gravação, o relógio mostra um cronômetro ao vivo, os botões **Pausar** e **Parar** e um indicador de atividade no mostrador. É possível gravar por até 2 horas. **Pausar** desliga o microfone e para o cronômetro. **Retomar** continua a mesma gravação.

O áudio é transmitido ao celular em trechos de 30 segundos. Sua Machine transcreve esses trechos como faz com a [entrada por voz](voice-input.md), identifica a reunião correspondente no calendário se ela coincidir com o horário da gravação (somente quando houver exatamente uma) e cria notas da reunião e tarefas de follow-up. Se não houver uma reunião correspondente, as notas são salvas como suas.

Quando as notas ficam prontas, o celular e o relógio mostram **Notas prontas**. Uma tarefa chamada **Notas da gravação das 14:02** (ou **Notas de** seguido do nome da reunião) contém o resumo completo. Toque em **Ler notas** para abri-las. Uma próxima etapa que ninguém mais assumiu fica para você.

O áudio é apagado do relógio e do celular assim que sua Machine confirma que recebeu cada trecho. Nada é enviado a terceiros, exceto ao provedor de IA configurado na sua Machine.

## Ouvir o dia todo

Este é um experimento, desativado por padrão. Para ativá-lo, use `"wear_listen_all_day": true` na sua Machine em `config.json`. Ele não é oferecido em nenhum outro lugar. Depois disso, a tela principal do relógio mostra **Ouvir o dia todo**.

Enquanto o relógio ouve, **Ouvindo o dia todo** aparece no topo da tela principal, com um ponto vermelho, e o mostrador exibe o ícone de atividade. Toque uma vez para pausar e desligar o microfone. **Parar de ouvir** encerra a gravação.

O relógio mantém apenas vozes: sons com o tom de alguém falando, que varia como a voz. Cada trecho de fala, que termina após um minuto de silêncio ou ao chegar a 10 minutos, é enviado à sua Machine. Se o trecho ocorrer durante uma reunião do calendário, ele é incluído nas notas da reunião.

Os outros trechos são salvos discretamente como conversas. Trechos separados por alguns minutos ou menos são agrupados em uma conversa, com uma transcrição e um conjunto de notas. Eles alimentam a busca, seu Graph e a memória, como as outras fontes, mas não criam uma tarefa «Notas da gravação». Só um follow-up de verdade vira tarefa, como algo que você prometeu fazer ou que alguém pediu, com a conversa como fonte.

Silêncio, ruídos como algo farfalhando, passos ou trânsito, um zumbido constante como o de um ventilador ou geladeira e sons curtos nunca saem do relógio. O mesmo vale para trechos com pouca fala ou música com poucas pausas, como muitas músicas pop. Conversas na TV ou com música baixa ao fundo são mantidas. Já conversas com música quase tão alta podem não ser. O áudio de cada trecho é apagado do relógio e do celular assim que sua Machine o recebe.

Depois de uma atualização do app, de reiniciar o relógio ou de o relógio interromper o app para liberar memória, o Android não permite que o app ligue o microfone novamente sozinho. Nesse caso, o mostrador e as notificações mostram **A gravação parou após uma atualização** (ou após uma reinicialização). Toque uma vez para voltar a ouvir. Se você pausou ou parou a gravação, ela continua assim e nada é mostrado.

Manter o microfone ligado consome bateria. Por isso, enquanto estiver em silêncio, o relógio só faz uma amostragem: ouve por meio segundo a cada 5 segundos, com o microfone desligado e o relógio em repouso nos intervalos. Assim que detecta algo que pode ser uma voz, o microfone fica ligado até o trecho de fala terminar. Por isso, geralmente os primeiros 2 ou 3 segundos de uma conversa não são gravados. Às vezes, podem ser até cerca de 5 segundos. De qualquer forma, comentários curtos nunca seriam mantidos.

O microfone também desliga sozinho quando o relógio não está no seu pulso, está no modo hora de dormir ou no modo teatro. A tela principal mostra **Fora do pulso: microfone desligado** ou **Hora de dormir: microfone desligado**. A gravação recomeça sozinha quando o relógio volta ao seu pulso. Nem todos os relógios avisam os apps quando são retirados do pulso.

Para reduzir o custo de envio, o relógio comprime o áudio para cerca de um décimo do tamanho original (com o app do celular atualizado) e o envia em lotes a cada poucos minutos, em vez de a cada 30 segundos. O envio acontece de uma vez quando o relógio está carregando. Por isso, as notas podem demorar alguns minutos para chegar.

Um segundo experimento, `"listen_richer_notes": true`, deixa as notas mais completas. Um trecho só é associado a uma reunião da qual você vai participar. Nunca a uma reunião que você recusou, à reunião de um colega em um calendário compartilhado da qual você não participa ou a um bloco de foco. Se essa reunião tiver uma transcrição própria, do Google Meet, Zoom ou outro app de reuniões, as notas serão criadas a partir dela quando a reunião terminar.

Quando esse recurso está ativado, uma conversa fora de uma reunião recebe um título curto que descreve o assunto, em vez de «Conversa».

Em **Parar de ouvir**, o relógio mostra o consumo por hora depois de 15 minutos. Em seguida, mostra o nível da bateria quando você começou a ouvir e o nível atual. O tempo no carregador não conta. A medição recomeça quando o relógio sai do carregador. Depois que você para, o relógio mantém a última medição. Avise às pessoas por perto quando o recurso estiver ativado.

## Quando o celular não está por perto

Quando o celular não está por perto, o relógio mostra **Celular desconectado**. A conversa ao vivo em **Conversar** precisa do celular e só começa quando ele se reconectar. Ações como **Adicionar tarefa**, **Marcar como feita** e **Adiar**, além dos trechos de gravações de reuniões, ficam na fila privada do relógio e são enviadas automaticamente quando o celular se reconecta. Se sua Machine não puder ser acessada, elas continuam na fila e tentam novamente.

Uma gravação aguardando envio nunca é apagada automaticamente. **Gravar reunião** mostra essa gravação com as opções **Enviar agora** e **Descartar**.

Tudo o que estiver aguardando pertence à Machine em que seu celular estava conectado quando você criou o conteúdo. Se agora o celular estiver conectado a outra Machine, o relógio descarta o conteúdo e avisa você, em vez de enviá-lo para lá.
