---
title: App para relógios Wear OS
area: getting-started
summary: Adicione tarefas por voz, receba respostas instantâneas, converse com a The Machine, grave notas de reunião e ouça o dia todo (em fase experimental) no relógio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 67f61e319fbdac6f
---
O app complementar para Wear OS vem com [The Machine para Android](mobile-app.md) no Google Play (Wear OS 4 ou posterior). Ele usa o login já existente no celular Android pareado, sem precisar parear ou fazer login separadamente no relógio.

O relógio nunca armazena o endereço da sua Machine, cookies ou credenciais. Todas as solicitações vão do relógio para o app no celular pela Wearable Data Layer do Google, e o celular se comunica com sua Machine.

## Configurar

1. Instale The Machine no celular Android pelo Google Play e faça login.
2. Abra o Google Play no relógio Wear OS e instale The Machine em Apps no seu celular.
3. Suas tarefas chegam automaticamente do celular, sem precisar abrir o app nele. Até as primeiras tarefas chegarem, o relógio mostra **Atualizando…**.
4. Opcional: adicione os blocos **Adicionar tarefa**, **Conversa** e **Tarefas**, além da complicação **Tarefas** no mostrador do relógio.

## Adicionar uma tarefa por voz

**Adicionar tarefa** é o primeiro botão na tela principal do relógio e também tem um bloco próprio. Toque nele e diga o que precisa ser feito: o relógio começa a ouvir na hora. Quando você parar de falar, sua Machine adiciona o que foi dito como uma tarefa, assim como **Nova tarefa** no app. **Adicionada** mostra o título. Por alguns minutos, **Desfazer** remove a tarefa como se ela nunca tivesse sido adicionada. Para digitar, toque em **Teclado**. Na primeira vez, o relógio pede acesso ao microfone.

Se o celular não estiver por perto, o relógio mantém a tarefa e a envia para sua Machine quando o celular voltar.

## Respostas instantâneas

Defina The Machine como app de assistente digital do relógio e mantenha o botão pressionado para fazer uma pergunta. Algumas perguntas comuns recebem resposta em cerca de um segundo, usando as tarefas e reuniões já no relógio, sem chamar a IA:

- “O que tem na minha lista?”: quantas tarefas estão em **Para você** e as três primeiras.
- “O que vem agora?”: a primeira tarefa em **Para você**.
- “Tem algo urgente?”: tarefas que vencem hoje ou estão atrasadas.
- “Quando é minha próxima reunião?”: a próxima reunião nas 24 horas seguintes e o horário.
- “Adicione … à minha lista” ou “Me lembre de …”: adiciona uma tarefa, assim como **Adicionar tarefa**.

O relógio reconhece essas perguntas no próprio idioma. Toque em uma tarefa na resposta para abri-la ou em **Conversa** para continuar. Qualquer outra pergunta inicia **Conversa** na hora. Faça a pergunta de novo por lá. As mesmas perguntas feitas em **Adicionar tarefa** recebem uma resposta, em vez de virarem uma tarefa.

## Converse ao vivo no pulso

Toque em **Conversa** na tela principal ou no bloco **Conversa**, ou faça outra pergunta ao assistente mantendo o botão pressionado, para iniciar a conversa completa na barra lateral. Ela percorre **Para você** tarefa por tarefa, lê e altera rascunhos, adia tarefas, marca tarefas como feitas, adiciona tarefas, pesquisa pessoas, projetos, reuniões e promessas, lembra conversas anteriores e aceita pedidos como “fazer” e “relatar um bug”. Consulte [Conversa ao vivo](talk-live.md#on-your-watch).

Quando outro app abre The Machine, a conversa espera você tocar em **Conversa**.

Abra qualquer tarefa no relógio e toque em **Conversa** para falar apenas sobre ela (por até 10 minutos; a conversa na barra lateral dura até 30 minutos, com contagem regressiva no último minuto).

O áudio usa o microfone e o alto-falante do relógio ou, se houver, fones Bluetooth conectados. Ele é transmitido pelo celular Android pareado. Fale por cima para interromper. O microfone do relógio só fica ligado durante **Ao vivo** e quando não está no mudo. O áudio nunca é armazenado. Uma atividade em andamento mantém a conversa ativa com a tela apagada. Dizer tchau encerra a conversa.

Se a conexão com o celular cair por alguns instantes, o relógio mostra **Reconectando…** e retoma a mesma conversa. Se a conversa já estiver aberta no computador, o relógio oferece **Encerrar e começar aqui**.

O envio por voz segue as mesmas regras da sua Machine: o rascunho inteiro é lido em voz alta (destinatários, Cc, Cco, assunto, arquivos e texto), só um “sim” bem claro envia, **Desfazer** mostra uma contagem regressiva na tela do relógio e por voz, e rascunhos muito longos ficam aguardando você usar a tela do celular ou do computador.

O relógio não mostra rascunhos nem os marca como vistos. Você pode ler os rascunhos no celular ou no computador.

## Tarefas no pulso

Adicione a complicação **Tarefas** ao mostrador do relógio para ver quantas tarefas estão em **Para você**. É o mesmo número que aparece em **Para você** no app. Toque para abrir o app no relógio. O bloco **Tarefas** mostra os títulos das três primeiras tarefas, e o app do relógio lista todas as tarefas em **Para você**, na mesma ordem do app. Pedidos do seu Fleet e tarefas depois das 100 primeiras ficam no celular. No fim da lista, aparece a quantidade.

Toque em uma tarefa para ler o título, o resumo de uma linha e o prazo (“Vence amanhã”, “Vence qui.”). Depois, toque em **Conversa**, **Marcar como feita** ou **Adiar**. Não há um botão de envio direto no relógio. O envio só acontece pela leitura e confirmação em Conversa, ou pelo celular ou computador.

Para economizar bateria, o relógio nunca busca atualizações em intervalos fixos. O celular envia tarefas atualizadas quando sua Machine manda uma atualização, depois de uma ação e a cada 15 minutos enquanto há um relógio pareado, mesmo com o app fechado. Se as tarefas estiverem desatualizadas há mais tempo, abrir o app, o bloco ou a complicação pede novas tarefas ao celular.

## Gravar notas de reunião

Toque em **Gravar reunião** no relógio ou no bloco **Conversa**. A tela lembra você de avisar as pessoas na reunião que a gravação está ativada. A gravação só começa quando você toca em **Iniciar gravação**.

Durante a gravação, o relógio mostra um cronômetro ao vivo, os botões **Pausar** e **Parar**, além de um indicador de atividade no mostrador. É possível gravar por até 2 horas. **Pausar** desliga o microfone e para o cronômetro. **Retomar** continua a mesma gravação.

O áudio é transmitido ao celular em trechos de 30 segundos. Sua Machine transcreve o áudio como faz com a [entrada de voz](voice-input.md), associa a gravação à reunião do calendário que coincidir com ela (somente se houver exatamente uma) e cria notas da reunião e tarefas de follow-up. Se não houver uma única reunião no mesmo horário, as notas são salvas como suas.

Quando as notas estiverem prontas, o celular e o relógio mostram **Notas prontas**, e uma tarefa chamada **Notas da sua gravação das 14:02** (ou **Notas de** seguida do nome da reunião) abre as notas. Uma próxima etapa que ninguém mais assumiu fica com você.

O áudio é excluído do relógio e do celular assim que sua Machine confirma que recebeu cada trecho. Nada é enviado a terceiros, exceto ao provedor de IA configurado na sua Machine.

## Ouvir o dia todo

Este recurso é experimental e fica desativado até você ativá-lo com `"wear_listen_all_day": true` nas `config.json` da sua Machine. Ele não é oferecido em nenhum outro lugar. Depois de ativá-lo, a tela principal do relógio mostra **Ouvir o dia todo**.

Enquanto está ouvindo, **Ouvindo o dia todo** aparece no início da tela principal, com um ponto vermelho, e o mostrador exibe o ícone de atividade. Toque uma vez para pausar e desligar o microfone. **Parar de ouvir** encerra a função.

O relógio mantém apenas a voz: sons com o tom de alguém falando. Cada trecho de fala, que termina após um minuto de silêncio ou ao chegar a 10 minutos, é enviado à sua Machine como uma gravação de reunião. Se um trecho acontecer durante uma reunião do calendário, ele é incluído nas notas dessa reunião. Os demais geram notas e tarefas próprias.

Silêncio, ruídos como folhas amassando, passos ou trânsito e sons curtos nunca saem do relógio. O áudio de cada trecho é excluído do relógio e do celular assim que sua Machine o recebe.

Depois de uma atualização do app, de reiniciar o relógio ou se o relógio parar o app para liberar memória, o Android não permite que o app ligue o microfone sozinho novamente. Nesse caso, o mostrador e as notificações do relógio mostram **A escuta parou após uma atualização** (ou após uma reinicialização). Toque uma vez para voltar a ouvir. Se você pausou ou parou a escuta, ela continua assim e nenhuma mensagem aparece.

O microfone fica ligado o dia todo, o que consome bateria. Em **Parar de ouvir**, o relógio mostra o nível da bateria quando a escuta começou, o nível atual e o consumo por hora depois de 15 minutos. Depois que você parar, a última medição continua aparecendo. Avise as pessoas ao seu redor quando a escuta estiver ativada.

## Quando o celular estiver longe

Se o celular não estiver por perto, o relógio mostra **Celular desconectado**. A **Conversa** ao vivo precisa do celular e não começa até que ele se reconecte. Ações como **Adicionar tarefa**, **Marcar como feita**, **Adiar** e trechos gravados de reuniões ficam na fila do relógio, em segurança, e são enviados automaticamente quando o celular se reconecta. Se sua Machine não estiver disponível, as ações continuam na fila e o relógio tenta enviá-las novamente.

Uma gravação aguardando envio nunca é excluída automaticamente. **Gravar reunião** mostra a gravação com as opções **Enviar agora** e **Descartar**.

Tudo o que estiver aguardando pertence à Machine em que o celular estava conectado quando você criou o item. Se agora o celular estiver conectado a outra Machine, o relógio descarta o item e avisa você, em vez de enviá-lo para lá.
