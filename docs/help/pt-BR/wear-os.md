---
title: App para relógios Wear OS
area: getting-started
summary: Adicione tarefas por voz, receba respostas na hora, converse com a The Machine, grave notas de reuniões e ouça o dia todo (em fase experimental) pelo relógio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: c5b2e0215267dc3c
---
O app complementar para Wear OS vem com [The Machine para Android](mobile-app.md) no Google Play (Wear OS 4 ou superior). Ele usa o login já existente no celular Android pareado, sem precisar parear ou fazer login no relógio.

O relógio nunca armazena o endereço da sua Machine, cookies ou credenciais. Todas as solicitações vão do relógio para o app no celular pela Wearable Data Layer do Google, e o celular se comunica com sua Machine.

## Configurar

1. Instale The Machine no seu celular Android pelo Google Play e faça login.
2. Abra o Google Play no relógio Wear OS e instale The Machine em Apps no seu celular.
3. Suas tarefas chegam automaticamente do celular, sem precisar abrir o app no celular. Até as primeiras tarefas chegarem, o relógio mostra **Atualizando…**.
4. Opcional: adicione o bloco **Adicionar tarefa**, o bloco **Conversar**, o bloco **Tarefas** e a complicação **Tarefas** ao mostrador do relógio.

## Adicionar uma tarefa por voz

**Adicionar tarefa** é o primeiro botão na tela principal do relógio e também tem seu próprio bloco. Pressione o botão e diga o que precisa ser feito. O relógio começa a ouvir na hora e, quando você para de falar, sua Machine adiciona o que você disse como tarefa, da mesma forma que **Nova tarefa** no app. **Adicionada** mostra o título da tarefa. Por alguns minutos, **Desfazer** remove a tarefa como se ela nunca tivesse sido adicionada. Para digitar, pressione **Teclado**. Na primeira vez, o relógio pedirá acesso ao microfone.

Se o celular não estiver por perto, a tarefa fica no relógio e é enviada para sua Machine quando o celular estiver de volta.

## Respostas na hora

Defina The Machine como app de assistente digital do relógio e mantenha o botão pressionado para fazer uma pergunta. Algumas perguntas comuns recebem resposta em cerca de um segundo, com base nas tarefas e reuniões que já estão no relógio, sem fazer uma chamada de IA:

- "O que tem na minha lista?": quantas tarefas estão em **Para você** e as três primeiras.
- "O que vem agora?": a primeira tarefa em **Para você**.
- "Tem algo urgente?": tarefas com prazo para hoje ou atrasadas.
- "Quando é minha próxima reunião?": a próxima reunião nas 24 horas seguintes e o horário.
- "Adicione … à minha lista" ou "Me lembre de …": adiciona uma tarefa, como **Adicionar tarefa**.

O relógio reconhece essas perguntas no próprio idioma. Toque em uma tarefa na resposta para abri-la ou em **Conversar** para continuar. Qualquer outra pergunta inicia **Conversar** na hora. Faça a pergunta novamente por lá. Se você fizer essas mesmas perguntas em **Adicionar tarefa**, receberá uma resposta em vez de criar uma tarefa.

## Converse ao vivo no pulso

Toque em **Conversar** na tela principal ou no bloco **Conversar**, ou faça outra pergunta ao assistente mantendo o botão pressionado, para iniciar a conversa completa na barra lateral. Ela percorre **Para você** tarefa por tarefa, lê e altera rascunhos, adia tarefas, marca como feitas, adiciona tarefas, pesquisa pessoas, projetos, reuniões e promessas, lembra de conversas anteriores e aceita comandos como "faça isso" e "relate um bug". Consulte [Conversa ao vivo](talk-live.md#on-your-watch).

Quando outro app abre The Machine, a conversa espera até você tocar em **Conversar**.

Abra qualquer tarefa no relógio e toque em **Conversar** para falar apenas sobre ela (por até 10 minutos; a conversa na barra lateral dura até 30 minutos e mostra uma contagem regressiva no último minuto).

O áudio usa o microfone e o alto-falante do relógio ou, se estiverem conectados, fones Bluetooth. A transmissão passa pelo celular Android pareado. Você pode interromper falando. O microfone do relógio só fica ligado enquanto **Ao vivo** está ativo e o áudio não está silenciado. O áudio nunca é armazenado. Uma atividade em andamento mantém a conversa ativa com a tela apagada. Dizer tchau encerra a conversa.

Se a conexão com o celular cair por um momento, o relógio mostra **Reconectando…** e retoma a mesma conversa. Se a conversa já estiver aberta no computador, o relógio oferece **Encerrar e começar aqui**.

O envio por voz segue as mesmas regras da sua Machine: o rascunho inteiro é lido em voz alta (destinatários, Cc, Bcc, assunto, arquivos e texto), só uma confirmação clara envia a mensagem, **Desfazer** mostra uma contagem regressiva na tela do relógio e por voz, e rascunhos longos demais aguardam até você usar a tela do celular ou do computador.

O relógio não mostra rascunhos nem os marca como vistos. Você pode ler os rascunhos no celular ou no computador.

## Tarefas no pulso

Adicione a complicação **Tarefas** ao mostrador do relógio para ver quantas tarefas estão em **Para você**. O número é o mesmo que aparece em **Para você** no app. Toque para abrir o app no relógio. O bloco **Tarefas** mostra os títulos das três primeiras tarefas, e o app no relógio lista todas as tarefas de **Para você**, na mesma ordem do app. As perguntas sobre o seu Fleet e as tarefas além das 100 primeiras ficam no celular. No fim da lista, o relógio informa quantas tarefas ficaram de fora.

Toque em qualquer tarefa para ler o título, o resumo de uma linha e o prazo ("Vence amanhã", "Vence qui."). Depois, toque em **Conversar**, **Marcar como feito** ou **Adiar**. Não há um botão Enviar no relógio. O envio só acontece depois da leitura e confirmação em Conversar ou pelo celular ou computador.

Para economizar bateria, o relógio não busca atualizações em intervalos fixos. O celular envia tarefas atualizadas quando sua Machine envia uma atualização, após uma ação e a cada 15 minutos enquanto houver um relógio pareado, mesmo que o app no celular esteja fechado. Se as tarefas estiverem desatualizadas há mais tempo, abrir o app, o bloco ou a complicação no relógio solicita tarefas atualizadas ao celular.

## Gravar notas de reuniões

Toque em **Gravar reunião** no relógio ou no bloco **Conversar**. A tela lembra você de avisar às pessoas na reunião que a gravação está ativa. A gravação só começa quando você pressiona **Iniciar gravação**.

Durante a gravação, o relógio mostra um cronômetro ao vivo, os botões **Pausar** e **Parar** e um indicador de atividade no mostrador. A gravação pode durar até 2 horas. **Pausar** desliga o microfone e para o cronômetro. **Retomar** continua a mesma gravação.

O áudio é transmitido para o celular em trechos de 30 segundos. Sua Machine transcreve o áudio como faz com a [entrada por voz](voice-input.md), associa a gravação à reunião da agenda que coincidir com esse horário (somente se houver exatamente uma) e cria notas da reunião e tarefas de follow-up. Se não houver nenhuma reunião nesse horário, as notas são salvas como suas.

Quando as notas estiverem prontas, o celular e o relógio mostram **Notas prontas**, e uma tarefa chamada **Notas da gravação das 14:02** (ou **Notas de** seguida do nome da reunião) abre as notas. Uma próxima etapa que ninguém mais assumiu fica atribuída a você.

O áudio é apagado do relógio e do celular assim que sua Machine confirma que recebeu cada trecho. Nada é enviado a terceiros além do provedor de IA configurado na sua Machine.

## Ouvir o dia todo

Este recurso experimental fica desativado até você ativá-lo usando `"wear_listen_all_day": true` em `config.json` na sua Machine. Ele não aparece em nenhum outro lugar. Depois de ativá-lo, a tela principal do relógio mostra **Ouvir o dia todo**.

Enquanto o relógio estiver ouvindo, **Ouvindo o dia todo** aparece primeiro na tela principal, com um ponto vermelho, e o mostrador exibe o ícone de atividade. Toque uma vez para pausar e desligar o microfone. **Parar de ouvir** encerra a escuta.

O relógio mantém apenas vozes: sons com o tom de alguém falando. Cada trecho de fala, que termina após um minuto de silêncio ou depois de 10 minutos, é enviado para sua Machine. Um trecho gravado durante uma reunião da agenda é incluído nas notas dessa reunião.

Os outros trechos são mantidos discretamente como conversas. Trechos separados por alguns minutos ou menos são agrupados em uma conversa, com uma transcrição e um conjunto de notas. Eles aparecem na busca, no seu Graph e na memória, como suas outras fontes, mas não criam uma tarefa chamada "Notas da sua gravação". Só uma etapa real de follow-up vira tarefa, como algo que você prometeu fazer ou que alguém pediu que você fizesse, com a conversa como fonte.

Silêncio, ruídos como algo farfalhando, passos ou trânsito e sons curtos nunca saem do relógio. O áudio de cada trecho é apagado do relógio e do celular assim que sua Machine o recebe.

Após uma atualização do app, a reinicialização do relógio ou se o relógio interromper a escuta para liberar memória, o Android não permite que um app ligue o microfone de novo sozinho. Nesse caso, o mostrador e as notificações do relógio exibem **Escuta interrompida após uma atualização** (ou após uma reinicialização). Toque uma vez para começar a ouvir novamente. Se você pausou ou interrompeu a escuta, ela continua assim e nenhuma mensagem é exibida.

Manter o microfone ligado o dia todo consome bateria. Em **Parar de ouvir**, o relógio mostra o nível da bateria quando a escuta começou, o nível atual e o consumo por hora depois de 15 minutos. Depois que você para, o relógio mantém a última leitura. Avise às pessoas ao seu redor quando a escuta estiver ativada.

## Quando o celular estiver longe

Se o celular não estiver por perto, o relógio mostra **Celular desconectado**. **Conversar** ao vivo precisa do celular e não começa até que ele se reconecte. Ações como **Adicionar tarefa**, **Marcar como feito**, **Adiar** e trechos de gravações de reuniões ficam na fila privada do relógio e são enviados automaticamente quando o celular se reconecta. Se sua Machine estiver indisponível, eles ficam na fila e o relógio tenta enviar de novo.

Uma gravação que está aguardando envio nunca é apagada automaticamente. **Gravar reunião** mostra a gravação com as opções **Enviar agora** e **Descartar**.

Tudo o que estiver aguardando envio pertence à Machine em que o celular estava conectado quando você criou esse conteúdo. Se o celular estiver conectado a outra Machine, o relógio descarta o conteúdo e avisa você, em vez de enviá-lo para lá.
