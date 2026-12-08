---
title: App para relógios Wear OS
area: getting-started
summary: Adicione tarefas por voz, converse com a The Machine, gerencie suas principais tarefas e grave notas de reunião pelo relógio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 9698cdab09d470e3
---
O app complementar para Wear OS vem com [The Machine para Android](mobile-app.md) no Google Play (Wear OS 4 ou superior). Ele usa o login já existente no seu celular Android pareado, sem precisar parear ou fazer login separadamente no relógio.

O relógio nunca armazena o endereço da sua Machine, cookies ou credenciais. Todas as solicitações vão do relógio para o app do celular pela Wearable Data Layer do Google, e o celular se comunica com sua Machine.

## Configurar

1. Instale The Machine no seu celular Android pelo Google Play e faça login.
2. Abra o Google Play no relógio Wear OS e instale The Machine em Apps no seu celular.
3. Suas tarefas chegam automaticamente do celular, sem precisar abrir o app. Até as primeiras chegarem, o relógio mostra **Atualizando…**.
4. Opcional: adicione os blocos **Adicionar tarefa**, **Conversar** e **Tarefas**, além da complicação **Tarefas** no mostrador do relógio.

## Adicionar uma tarefa por voz

**Adicionar tarefa** é o primeiro botão na tela principal do relógio e também tem um bloco próprio. Pressione o botão, diga o que precisa ser feito e sua Machine adiciona isso como tarefa, como acontece com **Nova tarefa** no app. **Adicionada** mostra o título da tarefa, com a opção **Desfazer** disponível por alguns minutos.

Se o celular não estiver por perto, o relógio guarda a tarefa e a envia para sua Machine quando o celular estiver novamente por perto.

## Conversar ao vivo pelo relógio

Toque em **Conversar** na tela principal ou no bloco **Conversar**, ou defina The Machine como assistente digital do relógio, acessível ao manter o botão pressionado, para iniciar a conversa completa na barra lateral. A assistente percorre **Para você** item por item, lê e altera rascunhos, adia tarefas, marca tarefas como feitas, adiciona tarefas, busca pessoas, projetos, reuniões e promessas, lembra conversas anteriores e entende comandos como "fazer" e "relatar um bug". Veja [Converse ao vivo](talk-live.md#on-your-watch).

Quando outro app abre The Machine, a conversa espera você tocar em **Conversar**.

Abra qualquer tarefa no relógio e toque em **Conversar** para falar somente sobre ela (por até 10 minutos; a conversa na barra lateral dura até 30 minutos, com uma contagem regressiva no último minuto).

O áudio usa o microfone e o alto-falante do relógio ou, quando conectados, fones Bluetooth, com transmissão pelo celular Android pareado. Fale durante a conversa para interromper. O microfone do relógio só fica ligado enquanto a conversa está **Ao vivo** e sem áudio silenciado. O áudio nunca é armazenado. Uma atividade em andamento mantém a conversa ativa com a tela apagada, e dizer tchau encerra a conversa.

Se a conexão com o celular cair por um momento, o relógio mostra **Reconectando…** e retoma a mesma conversa. Se a conversa já estiver aberta no computador, o relógio oferece **Encerrar e começar aqui**.

O envio por voz segue as mesmas regras da sua Machine: o rascunho inteiro é lido em voz alta (destinatários, Cc, Cco, assunto, arquivos e texto), só é enviado após uma confirmação clara, a contagem regressiva de **Desfazer** aparece na tela do relógio e também é informada por voz, e rascunhos longos demais aguardam você usar a tela do celular ou do computador.

## Tarefas no relógio

Adicione a complicação **Tarefas** ao mostrador do relógio para ver quantas tarefas estão em **Para você**. É o mesmo número exibido em **Para você** no app. Toque nele para abrir o app no relógio. O bloco **Tarefas** mostra os títulos das 3 principais tarefas.

Toque em qualquer tarefa para ver o título, um resumo de uma linha e o prazo ("Vence amanhã", "Vence qui."), e depois toque em **Conversar**, **Marcar como feita** ou **Adiar**. Não há um botão **Enviar** diretamente no relógio. O envio só acontece depois da leitura e confirmação em uma conversa ou pelo celular ou computador.

Para economizar bateria, o relógio nunca busca atualizações em intervalos programados. O celular envia tarefas atualizadas quando sua Machine manda uma atualização, depois de uma ação e a cada 15 minutos enquanto houver um relógio pareado, mesmo que o app do celular esteja fechado. Se as tarefas estiverem desatualizadas há mais tempo, abrir o app do relógio, o bloco ou a complicação pede novas tarefas ao celular.

## Gravar notas de reunião

Toque em **Gravar reunião** no relógio ou no bloco **Conversar**. A tela lembra você de avisar às pessoas na reunião que a gravação está ligada. A gravação só começa quando você toca em **Começar a gravação**.

Durante a gravação, o relógio mostra um cronômetro ao vivo, o botão **Parar** e um indicador de atividade no mostrador, por até 2 horas.

O áudio é transmitido ao celular em trechos de 30 segundos. Sua Machine transcreve o áudio como faz com a [entrada por voz](voice-input.md), associa a gravação à reunião do calendário que coincidir com esse horário (somente quando houver exatamente uma) e cria notas de reunião e tarefas de follow-up. Se não houver nenhuma reunião nesse horário, as notas são salvas como pessoais.

Quando as notas ficam prontas, o celular e o relógio mostram **Notas prontas**, e uma tarefa chamada **Notas da gravação das 14:02** (ou **Notas de** seguida do nome da reunião) abre as notas. Uma próxima etapa que ninguém mais assumiu fica com você.

O áudio é apagado do relógio e do celular assim que sua Machine confirma o recebimento de cada trecho. Nada é enviado a terceiros, exceto ao provedor de IA configurado para sua Machine.

## Quando o celular não está por perto

Se o celular não estiver por perto, o relógio mostra **Celular desconectado**. A conversa **Conversar** ao vivo precisa do celular e não começa até que ele se reconecte. Ações como **Adicionar tarefa**, **Marcar como feita**, **Adiar** e os trechos de reuniões gravadas ficam na fila do relógio, em segurança, e são enviados automaticamente quando o celular se reconecta. Se sua Machine não estiver acessível, eles continuam na fila e novas tentativas são feitas.

Uma gravação que está aguardando envio nunca é apagada automaticamente. **Gravar reunião** mostra a gravação com as opções **Enviar agora** e **Descartar**.

Tudo que está aguardando pertence à Machine em que o celular estava conectado quando você criou o item. Se agora o celular estiver conectado a outra Machine, o relógio descarta o item e avisa você, em vez de enviá-lo para lá.
