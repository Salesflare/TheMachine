---
title: Aplicativo para relógios Wear OS
area: getting-started
summary: Adicione tarefas por voz, converse com a The Machine, gerencie suas tarefas e grave notas de reunião pelo relógio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: c64e342e47a0ec33
---
O app complementar para Wear OS vem com [The Machine para Android](mobile-app.md) no Google Play (Wear OS 4 ou posterior). Ele usa o login já existente no seu celular Android pareado, sem precisar parear ou fazer login no relógio.

O relógio nunca armazena o endereço da sua Machine, cookies ou credenciais. Todas as solicitações vão do relógio para o app do celular pela Wearable Data Layer do Google, e o celular se comunica com sua Machine.

## Configure

1. Instale a The Machine no seu celular Android pelo Google Play e faça login.
2. Abra o Google Play no relógio Wear OS e instale a The Machine em Apps no seu celular.
3. Suas tarefas chegam automaticamente do celular, sem precisar abrir o app. Até chegarem as primeiras, o relógio mostra **Atualizando…**.
4. Opcional: adicione os blocos **Adicionar uma tarefa**, **Conversar** e **Tarefas**, além da complicação **Tarefas** no mostrador do relógio.

## Adicione uma tarefa por voz

**Adicionar uma tarefa** é o primeiro botão na tela principal do relógio e também tem um bloco próprio. Pressione o botão e diga o que precisa ser feito: o relógio começa a ouvir na hora e, quando você para de falar, sua Machine adiciona o que você disse como tarefa, assim como **Nova tarefa** no app. **Adicionada** mostra o título. Por alguns minutos, **Desfazer** remove a tarefa como se ela nunca tivesse sido adicionada. Para digitar, pressione **Teclado**. Na primeira vez, o relógio pedirá acesso ao microfone.

Se o celular não estiver por perto, o relógio guarda a tarefa e a envia para sua Machine quando o celular voltar.

## Converse ao vivo no pulso

Toque em **Conversar** na tela principal ou no bloco **Conversar**, ou defina a The Machine como assistente digital do relógio ao manter o botão pressionado, para iniciar a conversa completa pela barra lateral. Ela percorre **Para você** item por item, lê e altera rascunhos, adia tarefas, marca tarefas como feitas, adiciona tarefas, busca pessoas, projetos, reuniões e promessas, lembra conversas anteriores e aceita comandos como “fazer” e “informar um bug”. Veja [Converse ao vivo](talk-live.md#on-your-watch).

Quando outro app abre a The Machine, a conversa espera até você tocar em **Conversar**.

Abra qualquer tarefa no relógio e toque em **Conversar** para falar somente sobre ela (por até 10 minutos; a conversa pela barra lateral dura até 30 minutos e mostra uma contagem regressiva no último minuto).

O áudio usa o microfone e o alto-falante do relógio ou, se estiverem conectados, fones Bluetooth, com transmissão pelo celular Android pareado. Fale durante a conversa para interrompê-la. O microfone do relógio só fica ligado quando **Ao vivo** está ativo e o áudio não está silenciado. O áudio nunca é armazenado. Uma atividade em andamento mantém a conversa ativa com a tela desligada. Diga tchau para encerrá-la.

Se a conexão com o celular cair por um momento, o relógio mostra **Reconectando…** e retoma a mesma conversa. Se a conversa já estiver aberta no computador, o relógio oferece **Encerrar e começar aqui**.

O envio por voz segue as mesmas regras da sua Machine: o rascunho inteiro é lido em voz alta (destinatários, Cc, Cco, assunto, arquivos e texto), só um “sim” claro envia, **Desfazer** mostra uma contagem regressiva na tela do relógio e por voz, e rascunhos longos demais esperam até você usar a tela do celular ou do computador.

O relógio não mostra rascunhos nem os marca como vistos. Você pode ler os rascunhos no celular ou no computador.

## Tarefas no pulso

Adicione a complicação **Tarefas** ao mostrador do relógio para ver quantas tarefas estão em **Para você**: o número é o mesmo que aparece em **Para você** no app. Toque para abrir o app no relógio. O bloco **Tarefas** mostra os 3 primeiros títulos, e o app do relógio lista todos os itens de **Para você** na mesma ordem do app. Os pedidos do Fleet e as tarefas que passarem das 100 primeiras ficam no celular; no fim da lista, o relógio informa quantas são.

Toque em qualquer tarefa para ler o título, o resumo de uma linha e o prazo (“Vence amanhã”, “Vence qui.”). Depois, toque em **Conversar**, **Marcar como feita** ou **Adiar**. Não há um botão Enviar no relógio: o envio só acontece pela leitura e confirmação em voz alta durante a conversa ou pelo celular ou computador.

Para economizar bateria, o relógio não busca atualizações em intervalos regulares. O celular envia tarefas atualizadas quando sua Machine envia uma atualização, depois de uma ação e a cada 15 minutos enquanto houver um relógio pareado, mesmo com o app do celular fechado. Se as tarefas estiverem desatualizadas há mais tempo, abrir o app, o bloco ou a complicação no relógio faz com que ele peça as tarefas atualizadas ao celular.

## Grave notas de reunião

Toque em **Gravar reunião** no relógio ou no bloco **Conversar**. A tela lembra você de avisar as pessoas na reunião de que a gravação está ligada. A gravação só começa quando você pressiona **Iniciar gravação**.

Durante a gravação, o relógio mostra um cronômetro ao vivo, os botões **Pausar** e **Parar** e um indicador de atividade no mostrador. A gravação pode durar até 2 horas. **Pausar** desliga o microfone e para o cronômetro. **Retomar** continua a mesma gravação.

O áudio é transmitido ao celular em clipes de 30 segundos. Sua Machine transcreve o áudio como faz com a [entrada por voz](voice-input.md), associa a gravação à reunião da agenda que coincidir com ela (somente quando houver exatamente uma) e escreve as notas da reunião e tarefas de follow-up. Se não houver nenhuma reunião coincidente, as notas são salvas como pessoais.

Quando as notas estiverem prontas, o celular e o relógio mostram **Notas prontas**, e uma tarefa chamada **Notas da gravação das 14:02** (ou **Notas da** seguida do nome da reunião) abre as notas. Uma próxima etapa que ninguém mais assumiu fica com você.

O áudio é apagado do relógio e do celular assim que sua Machine confirma que recebeu cada clipe. Nada é enviado a terceiros, fora do provedor de IA configurado para sua Machine.

## Quando o celular estiver longe

Se o celular não estiver por perto, o relógio mostra **Celular desconectado**. A conversa ao vivo em **Conversar** precisa do celular e não começa até que ele se reconecte. Ações como **Adicionar uma tarefa**, **Marcar como feita**, **Adiar** e os clipes de reuniões gravadas ficam na fila do relógio, protegidos, e são enviados automaticamente quando o celular se reconecta. Se não for possível acessar sua Machine, eles ficam na fila e tentam novamente.

Uma gravação aguardando envio nunca é apagada automaticamente. **Gravar reunião** mostra a gravação com as opções **Enviar agora** e **Descartar**.

Tudo o que estiver na fila pertence à Machine em que o celular estava conectado quando você criou o item. Se o celular estiver conectado a outra Machine agora, o relógio descarta o item e avisa você, em vez de enviá-lo para ela.
