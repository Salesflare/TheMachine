---
title: App da The Machine para Wear OS
area: getting-started
summary: Adicione tarefas por voz, converse com a The Machine, gerencie suas tarefas e grave notas de reunião pelo relógio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 229bf4a85c0a9134
---
O app complementar para Wear OS vem com [The Machine para Android](mobile-app.md) no Google Play (Wear OS 4 ou posterior). Ele usa o login existente no seu celular Android pareado, sem precisar parear ou fazer login separadamente no relógio.

O relógio nunca armazena o endereço da sua Machine, cookies nem credenciais. Todas as solicitações vão do relógio para o app no celular pelo Wearable Data Layer do Google, e o celular se comunica com sua Machine.

## Configurar

1. Instale The Machine no seu celular Android pelo Google Play e faça login.
2. Abra o Google Play no relógio Wear OS e instale The Machine em Apps no seu celular.
3. Suas tarefas chegam automaticamente do celular, sem precisar abrir o app no celular. Até as primeiras tarefas chegarem, o relógio mostra **Atualizando…**.
4. Opcional: adicione os blocos **Adicionar tarefa**, **Conversar** e **Tarefas**, além da complicação **Tarefas** no mostrador do relógio.

## Adicionar uma tarefa por voz

**Adicionar tarefa** é o primeiro botão na tela principal do relógio e também tem seu próprio bloco. Pressione-o e diga o que precisa ser feito: o relógio começa a ouvir na hora. Quando você parar de falar, sua Machine adiciona o que você disse como uma tarefa, assim como **Nova tarefa** faz no app. **Adicionada** mostra o título da tarefa. Por alguns minutos, **Desfazer** remove a tarefa como se ela nunca tivesse sido adicionada. Para digitar, pressione **Teclado**. Na primeira vez, o relógio pede acesso ao microfone.

Se o celular não estiver por perto, a tarefa fica no relógio e vai para sua Machine quando o celular voltar.

## Converse ao vivo no pulso

Toque em **Conversar** na tela principal ou no bloco **Conversar**, ou defina The Machine como o app de assistente digital do relógio ao manter o botão pressionado, para iniciar a conversa completa na barra lateral. Ela percorre **Para você** item por item, lê e altera rascunhos, adia tarefas, marca tarefas como feitas, adiciona tarefas, procura pessoas, projetos, reuniões e promessas, lembra conversas anteriores e aceita os comandos “fazer” e “relatar um bug”. Saiba mais em [Converse ao vivo](talk-live.md#on-your-watch).

Quando outro app abre The Machine, a conversa espera você tocar em **Conversar**.

Abra qualquer tarefa no relógio e toque em **Conversar** para falar somente sobre ela (por até 10 minutos; a conversa na barra lateral dura até 30 minutos e mostra uma contagem regressiva no último minuto).

O áudio usa o microfone e o alto-falante do relógio ou, quando disponíveis, fones Bluetooth conectados. Ele é transmitido pelo celular Android pareado. Fale por cima para interromper. O microfone do relógio só fica ligado quando **Ao vivo** está ativo e o som não está silenciado. O áudio nunca é armazenado. Uma atividade em andamento mantém a conversa ativa com a tela apagada, e dizer tchau encerra a conversa.

Se a conexão com o celular cair por um instante, o relógio mostra **Reconectando…** e retoma a mesma conversa. Se a conversa já estiver aberta no computador, o relógio oferece **Encerrar e começar aqui**.

O envio por voz segue as mesmas regras da sua Machine: o rascunho inteiro é lido em voz alta (destinatários, Cc, Cco, assunto, arquivos e texto), só é enviado após uma confirmação clara, **Desfazer** mostra uma contagem regressiva na tela do relógio e por voz, e rascunhos muito longos aguardam até você usar a tela do celular ou do computador.

## Tarefas no pulso

Adicione a complicação **Tarefas** ao mostrador do relógio para ver quantas tarefas estão em **Para você**. O número é o mesmo que aparece em **Para você** no app. Toque nele para abrir o app no relógio. O bloco **Tarefas** mostra os três primeiros títulos, e o app no relógio lista todos os itens de **Para você** na mesma ordem do app. As solicitações do seu Fleet e as tarefas que passarem das primeiras 100 ficam no celular. No fim da lista, você vê quantas ficaram de fora.

Toque em qualquer tarefa para ler o título, o resumo de uma linha e o prazo ("Vence amanhã", "Vence qui."), e depois toque em **Conversar**, **Marcar como feito** ou **Adiar**. Não há um botão **Enviar** direto no relógio. O envio só acontece após a leitura e confirmação na conversa, ou pelo celular ou computador.

Para economizar bateria, o relógio nunca busca atualizações em intervalos fixos. O celular envia tarefas atualizadas quando sua Machine manda uma atualização, depois de uma ação e a cada 15 minutos enquanto há um relógio pareado, mesmo com o app fechado. Se as tarefas estiverem desatualizadas há mais tempo, abrir o app, o bloco ou a complicação no relógio solicita novas tarefas ao celular.

## Gravar notas de reunião

Toque em **Gravar reunião** no relógio ou no bloco **Conversar**. A tela lembra você de avisar as pessoas na reunião que a gravação está ativa. A gravação só começa quando você pressiona **Começar a gravar**.

Durante a gravação, o relógio mostra um cronômetro ao vivo, os botões **Pausar** e **Parar**, além de um indicador de atividade no mostrador. É possível gravar por até 2 horas. **Pausar** desliga o microfone e para o cronômetro. **Retomar** continua a mesma gravação.

O áudio é transmitido ao celular em trechos de 30 segundos. Sua Machine transcreve o áudio como faz com a [entrada de voz](voice-input.md), associa a transcrição à reunião do calendário que coincidir com o horário (somente se houver exatamente uma) e cria notas da reunião e tarefas de follow-up. Se não houver uma única reunião no mesmo horário, as notas são salvas como suas.

Quando as notas estiverem prontas, o celular e o relógio mostram **Notas prontas**, e uma tarefa chamada **Notas da gravação das 14:02** (ou **Notas de** seguido do nome da reunião) abre as notas. Uma próxima etapa que ninguém mais assumiu fica com você.

O áudio é apagado do relógio e do celular assim que sua Machine confirma que recebeu cada trecho. Nada é enviado a terceiros, exceto ao provedor de IA configurado para sua Machine.

## Quando o celular não está por perto

Se o celular não estiver por perto, o relógio mostra **Celular desconectado**. A **Conversa** ao vivo precisa do celular e não começa até que ele se reconecte. Ações como **Adicionar tarefa**, **Marcar como feito**, **Adiar** e trechos de gravação de reuniões ficam na fila privada do relógio e são enviados automaticamente quando o celular se reconecta. Se não for possível acessar sua Machine, eles continuam na fila e tentam novamente.

Uma gravação que esteja aguardando para ser enviada nunca é apagada automaticamente. **Gravar reunião** mostra a gravação com as opções **Enviar agora** e **Descartar**.

Tudo o que estiver na fila pertence à Machine em que o celular estava conectado quando você criou o item. Se agora o celular estiver conectado a outra Machine, o relógio descarta o item e avisa você, em vez de enviá-lo para lá.
