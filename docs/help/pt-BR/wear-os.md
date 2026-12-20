---
title: App para relógios Wear OS
area: getting-started
summary: Adicione tarefas por voz, receba respostas instantâneas, converse com a The Machine, grave notas de reuniões e ouça o dia todo (um experimento) pelo relógio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: bba8e55fd4e6ab49
---
O app complementar para Wear OS vem com [The Machine para Android](mobile-app.md) no Google Play (Wear OS 4 ou posterior). Ele usa o login já existente no seu celular Android pareado, sem precisar parear ou fazer login separadamente no relógio.

O relógio nunca armazena o endereço da sua Machine, cookies nem credenciais. Todas as solicitações vão do relógio para o app no celular pela Wearable Data Layer do Google, e o celular se comunica com a sua Machine.

## Configurar

1. Instale The Machine no seu celular Android pelo Google Play e faça login.
2. Abra o Google Play no relógio Wear OS e instale The Machine em Apps no seu celular.
3. Suas tarefas chegam automaticamente pelo celular, sem precisar abrir o app no celular. Até as primeiras tarefas chegarem, o relógio mostra **Atualizando…**.
4. Opcional: adicione os blocos **Adicionar tarefa**, **Conversar** e **Tarefas**, além da complicação **Tarefas** no mostrador do relógio.

## Adicionar uma tarefa por voz

**Adicionar tarefa** é o primeiro botão na tela principal do relógio e também tem um bloco próprio. Toque nele e diga o que precisa ser feito: o relógio começa a ouvir na hora e, quando você para de falar, sua Machine adiciona o que você disse como uma tarefa, assim como **Nova tarefa** faz no app. **Adicionada** mostra o título da tarefa. Por alguns minutos, **Desfazer** remove a tarefa como se ela nunca tivesse sido adicionada. Para digitar, toque em **Teclado**. Na primeira vez, o relógio pede acesso ao microfone.

Se o celular não estiver por perto, a tarefa fica no relógio e vai para a sua Machine quando o celular voltar.

## Respostas instantâneas

Defina The Machine como o app de assistente digital do relógio, que é aberto ao manter o botão pressionado. Depois, mantenha o botão pressionado e faça uma pergunta. Algumas perguntas comuns recebem resposta em cerca de um segundo, usando as tarefas e reuniões que já estão no relógio, sem chamar uma IA:

- "O que tenho na minha lista?": quantas tarefas estão em **Para você** e as três primeiras.
- "O que vem a seguir?": a primeira tarefa em **Para você**.
- "Tem algo urgente?": tarefas que vencem hoje ou estão atrasadas.
- "Qual é minha próxima reunião?": a próxima reunião nas próximas 24 horas e o horário.
- "Adicione … à minha lista" ou "Me lembre de …": adiciona uma tarefa, assim como **Adicionar tarefa**.

O relógio reconhece essas perguntas no idioma configurado nele. Toque em uma tarefa na resposta para abri-la ou em **Conversar** para continuar. Qualquer outra pergunta inicia **Conversar** na hora, então faça a pergunta novamente por lá. Se você fizer essas mesmas perguntas em **Adicionar tarefa**, o relógio responde em vez de criar uma tarefa.

## Converse ao vivo no pulso

Toque em **Conversar** na tela principal ou no bloco **Conversar**, ou faça outra pergunta ao assistente que abre ao manter o botão pressionado, para iniciar a conversa completa na barra lateral. Ela passa por **Para você** item por item, lê e altera rascunhos, adia tarefas, marca tarefas como feitas, adiciona tarefas, procura pessoas, projetos, reuniões e promessas, lembra de conversas anteriores e permite dizer "faça isso" e "relate um bug". Consulte [Conversa ao vivo](talk-live.md#on-your-watch).

Quando outro app abre The Machine, a conversa espera até você tocar em **Conversar**.

Abra qualquer tarefa no relógio e toque em **Conversar** para falar apenas sobre ela (por até 10 minutos; a conversa na barra lateral dura até 30 minutos e mostra uma contagem regressiva no último minuto).

O áudio usa o microfone e o alto-falante do relógio ou, se houver, fones Bluetooth conectados. Ele é transmitido pelo celular Android pareado. Fale durante a conversa para interromper. O microfone do relógio só fica ligado quando **Ao vivo** está ativado e o som não está no mudo. O áudio nunca é armazenado. Uma atividade em andamento mantém a conversa ativa com a tela apagada, e dizer tchau encerra a conversa.

Se a conexão com o celular cair por um momento, o relógio mostra **Reconectando…** e retoma a mesma conversa. Se a conversa já estiver aberta no computador, o relógio oferece a opção **Encerrar e começar aqui**.

O envio por voz segue as mesmas regras da sua Machine: o rascunho inteiro é lido em voz alta (destinatários, Cc, Cco, assunto, arquivos e texto), só um sim claro envia, **Desfazer** mostra uma contagem regressiva na tela do relógio e por voz, e rascunhos longos demais aguardam a tela do celular ou do computador.

O relógio não mostra rascunhos nem os marca como lidos. Você pode ler os rascunhos no celular ou no computador.

## Tarefas no pulso

Adicione a complicação **Tarefas** ao mostrador do relógio para ver quantas tarefas estão em **Para você**. O número é o mesmo que aparece em **Para você** no app. Toque para abrir o app no relógio. O bloco **Tarefas** mostra os títulos das três primeiras tarefas, e o app no relógio lista tudo em **Para você**, na mesma ordem do app. Perguntas do seu Fleet e tarefas que passam das primeiras 100 ficam no celular. No fim da lista, aparece quantas tarefas ficaram de fora.

Toque em uma tarefa para ler o título, o resumo de uma linha e a data de vencimento ("Vence amanhã", "Vence qui."). Depois, toque em **Conversar**, **Marcar como feito** ou **Adiar**. Não há um botão de envio direto no relógio. O envio só acontece pela leitura e confirmação em **Conversar**, ou pelo celular ou computador.

Para economizar bateria, o relógio nunca busca atualizações em intervalos fixos. O celular envia tarefas atualizadas quando sua Machine manda uma atualização, depois de uma ação e a cada 15 minutos enquanto há um relógio pareado, mesmo com o app fechado no celular. Se as tarefas estiverem desatualizadas, abrir o app, o bloco ou a complicação no relógio pede tarefas atualizadas ao celular.

## Gravar notas de reunião

Toque em **Gravar reunião** no relógio ou no bloco **Conversar**. A tela mostra um lembrete para avisar às pessoas da reunião que a gravação está ativada. A gravação só começa quando você toca em **Começar a gravar**.

Durante a gravação, o relógio mostra um cronômetro ao vivo, os botões **Pausar** e **Parar** e um indicador de atividade no mostrador. É possível gravar por até 2 horas. **Pausar** desliga o microfone e para o cronômetro. **Retomar** continua a mesma gravação.

O áudio é transmitido ao celular em trechos de 30 segundos. Sua Machine transcreve o áudio como faz com a [entrada por voz](voice-input.md), associa a gravação à reunião da agenda com que ela se sobrepõe (somente quando há exatamente uma) e cria notas de reunião e tarefas de follow-up. Se não houver nenhuma reunião sobreposta, as notas são salvas como suas.

Quando as notas ficam prontas, o celular e o relógio mostram **Notas prontas**. Uma tarefa chamada **Notas da gravação das 14:02** (ou **Notas de** seguido do nome da reunião) contém o resumo completo, e **Ler notas** abre as notas. Uma próxima etapa que ninguém mais assumiu fica para você.

O áudio é apagado do relógio e do celular assim que sua Machine confirma que recebeu cada trecho. Nada é enviado a terceiros fora do provedor de IA configurado na sua Machine.

## Ouvir o dia todo

Este é um experimento, desativado por padrão. Só fica disponível se você ativar `"wear_listen_all_day": true` em `config.json` na sua Machine. Ele não é oferecido em nenhum outro lugar. Depois de ativá-lo, a tela principal do relógio mostra **Ouvir o dia todo**.

Enquanto o relógio ouve, **Ouvindo o dia todo** aparece no topo da tela principal, com um ponto vermelho, e o mostrador exibe o ícone de atividade. Um toque pausa a escuta e desliga o microfone. **Parar de ouvir** encerra a escuta.

O relógio mantém apenas vozes: sons com o tom de alguém falando, que varia como a voz. Cada trecho de fala, que termina após um minuto de silêncio ou ao chegar a 10 minutos, é enviado à sua Machine. Um trecho gravado durante uma reunião da agenda é incluído nas notas dessa reunião.

Os demais trechos são guardados discretamente como conversas. Trechos separados por poucos minutos ou menos são agrupados em uma conversa, com uma transcrição e um conjunto de notas. Eles aparecem na busca, no seu Graph e na memória, como suas outras fontes, mas não criam uma tarefa "Notas da sua gravação". Só uma ação de follow-up de verdade vira tarefa, como algo que você prometeu fazer ou que alguém pediu, com a conversa como fonte.

Silêncio, ruídos como farfalhar, passos ou trânsito, zumbidos constantes como os de um ventilador ou de uma geladeira e sons curtos nunca saem do relógio. O mesmo vale para trechos com pouca fala ou músicas com poucas pausas, como muitas músicas pop. Conversas que vêm da TV ou acontecem com música baixa ao fundo são mantidas. Conversas por cima de uma música quase tão alta quanto a voz podem não ser mantidas. O áudio de cada trecho é apagado do relógio e do celular assim que sua Machine o recebe.

Depois de uma atualização do app, de reiniciar o relógio ou de o relógio parar o app para liberar memória, o Android não permite que o app ligue o microfone sozinho de novo. Nesse caso, o mostrador e as notificações do relógio mostram **Escuta interrompida após uma atualização** (ou após uma reinicialização). Toque uma vez para voltar a ouvir. Se você pausou ou parou a escuta, ela continua assim e nada é exibido.

Manter o microfone ligado consome bateria. Por isso, quando está tudo quieto, o relógio só verifica o som por meio segundo a cada 5 segundos, com o microfone desligado e o relógio em repouso no intervalo. Assim que detecta algo que pode ser uma voz, o microfone fica ligado até o trecho de fala terminar. Por isso, os primeiros 2 ou 3 segundos de uma conversa geralmente não são gravados. Às vezes, podem faltar até cerca de 5 segundos. De qualquer forma, falas curtas nunca seriam mantidas.

O microfone também desliga sozinho quando o relógio não está no pulso, está no modo hora de dormir ou no modo cinema. A tela principal mostra **Fora do pulso: microfone desligado** ou **Hora de dormir: microfone desligado**, e a escuta é retomada automaticamente quando o relógio volta ao pulso. Nem todos os relógios avisam os apps quando são tirados do pulso.

Para gastar menos dados no envio, o relógio comprime o áudio para cerca de um décimo do tamanho original (com o app do celular atualizado) e o envia em lotes a cada poucos minutos, em vez de a cada 30 segundos, ou imediatamente enquanto carrega. Por isso, as notas podem demorar alguns minutos para chegar.

Em **Parar de ouvir**, o relógio mostra o consumo de bateria por hora depois de 15 minutos de escuta. Em seguida, mostra o nível da bateria quando a escuta começou e o nível atual. O tempo no carregador não conta: a medição recomeça quando o relógio é retirado do carregador. Depois que você para a escuta, a última medição continua aparecendo. Avise as pessoas ao seu redor quando a escuta estiver ativada.

## Quando o celular não está por perto

Sem o celular por perto, o relógio mostra **Celular desconectado**. A conversa ao vivo em **Conversar** precisa do celular e não começa até que ele se reconecte. Ações como **Adicionar tarefa**, **Marcar como feito**, **Adiar** e trechos gravados de reuniões ficam na fila privada do relógio e são enviados automaticamente quando o celular se reconecta. Se não for possível acessar sua Machine, as ações continuam na fila e são enviadas quando a conexão voltar.

Uma gravação aguardando envio nunca é apagada automaticamente. **Gravar reunião** mostra a gravação com as opções **Enviar agora** e **Descartar**.

Tudo o que estiver aguardando pertence à Machine em que o celular estava conectado quando você criou o conteúdo. Se o celular estiver conectado a outra Machine, o relógio descarta o conteúdo e avisa você, em vez de enviá-lo para lá.
