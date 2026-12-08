---
title: App para relógio Wear OS
area: getting-started
summary: Adicione tarefas por voz, converse com a The Machine, gerencie suas principais tarefas e grave notas de reuniões pelo relógio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: ce88186b5d682e7d
---
O app complementar para Wear OS vem com [The Machine para Android](mobile-app.md) no Google Play (Wear OS 4 ou posterior). Ele usa a sessão iniciada no seu celular Android pareado, sem precisar parear ou fazer login no relógio.

O relógio nunca armazena o endereço da sua Machine, cookies ou credenciais. Todas as solicitações passam do relógio para o app no celular pela Wearable Data Layer do Google, e o celular se comunica com a sua Machine.

## Configurar

1. Instale The Machine no seu celular Android pelo Google Play e faça login.
2. Abra o Google Play no relógio Wear OS e instale The Machine em Apps no seu celular.
3. Suas tarefas chegam automaticamente do celular, sem precisar abrir o app nele. Até as primeiras tarefas chegarem, o relógio mostra **Atualizando…**.
4. Opcional: adicione os blocos **Adicionar tarefa**, **Conversar** e **Tarefas**, além da complicação **Tarefas** no mostrador do relógio.

## Adicionar uma tarefa por voz

**Adicionar tarefa** é o primeiro botão na tela principal do relógio e também tem um bloco próprio. Toque nele e diga o que precisa ser feito. Sua Machine adiciona isso como uma tarefa, assim como **Nova tarefa** faz no app. **Adicionada** mostra o título da tarefa, com a opção **Desfazer** disponível por alguns minutos.

Se o celular não estiver por perto, o relógio guarda a tarefa e a envia para sua Machine quando o celular voltar.

## Converse ao vivo pelo relógio

Toque em **Conversar** na tela principal ou no bloco **Conversar**, ou defina The Machine como o app de assistente digital do relógio ao manter o botão pressionado, para iniciar a conversa completa do Talk na barra lateral. Ela percorre **Para você** item por item, lê e altera rascunhos, adia tarefas, marca tarefas como feitas, adiciona tarefas, procura pessoas, projetos, reuniões e promessas, lembra conversas anteriores e aceita comandos como "faça" e "relate um bug". Saiba mais em [Converse ao vivo](talk-live.md#on-your-watch).

Quando outro app abre The Machine, o Talk espera até você tocar em **Conversar**.

Abra qualquer tarefa no relógio e toque em **Conversar** para falar apenas sobre ela (por até 10 minutos; a conversa do Talk na barra lateral dura até 30 minutos e mostra uma contagem regressiva no último minuto).

O áudio usa o microfone e o alto-falante do relógio ou, se estiverem conectados, fones Bluetooth. A transmissão passa pelo celular Android pareado. Você pode interromper falando. O microfone do relógio só fica ativo quando **Ao vivo** está ligado e o som não está no mudo. O áudio nunca é armazenado. Uma atividade em andamento mantém o Talk ativo com a tela apagada, e dizer tchau encerra a conversa.

Se a conexão com o celular cair por um momento, o relógio mostra **Reconectando…** e retoma a mesma conversa do Talk. Se o Talk já estiver aberto no computador, o relógio oferece a opção **Encerrar e iniciar aqui**.

O envio por voz segue as mesmas regras da sua Machine: todo o rascunho é lido em voz alta (destinatários, Cc, Cco, assunto, arquivos e texto), só é enviado após uma confirmação clara, a contagem regressiva de **Desfazer** aparece na tela do relógio e por voz, e rascunhos muito longos aguardam a tela do celular ou do computador.

## Tarefas no relógio

Adicione a complicação **Tarefas** ao mostrador do relógio para ver quantas tarefas estão em **Para você**. O número é o mesmo que aparece em **Para você** no app. Toque nele para abrir o app no relógio. O bloco **Tarefas** mostra os títulos das 3 principais tarefas.

Toque em qualquer tarefa para ver o título, um resumo de uma linha e o prazo ("Vence amanhã", "Vence na quinta") e, depois, toque em **Conversar**, **Marcar como feita** ou **Adiar**. Não há um botão **Enviar** no relógio. O envio só acontece depois da leitura e confirmação pelo Talk ou pelo celular ou computador.

Para economizar bateria, o relógio nunca busca atualizações em intervalos regulares. O celular envia tarefas atualizadas quando sua Machine manda uma atualização, depois de uma ação e a cada 15 minutos enquanto houver um relógio pareado, mesmo com o app fechado. Se as tarefas estiverem desatualizadas há mais tempo, abrir o app, o bloco ou a complicação no relógio faz com que ele peça novas tarefas ao celular.

## Gravar notas de reunião

Toque em **Gravar reunião** no relógio ou no bloco **Conversar**. A tela mostra um lembrete para avisar às pessoas da reunião que a gravação está ativada. A gravação só começa quando você toca em **Iniciar gravação**.

Durante a gravação, o relógio mostra um cronômetro ao vivo, o botão **Parar** e um indicador de gravação em andamento no mostrador, por até 2 horas.

O áudio é transmitido ao celular em trechos de 30 segundos. Sua Machine transcreve o áudio como faz com a [entrada por voz](voice-input.md), associa a gravação à reunião da agenda que coincide com ela (somente quando há exatamente uma) e cria notas de reunião e tarefas de follow-up. Se não houver nenhuma reunião coincidente, as notas serão salvas como pessoais.

O áudio é apagado do relógio e do celular assim que sua Machine confirma o recebimento de cada trecho. Nenhum dado é enviado a terceiros fora do provedor de IA configurado para sua Machine.

## Quando o celular não estiver por perto

Se o celular não estiver por perto, o relógio mostra **Celular desconectado**. O **Talk** ao vivo precisa do celular e só inicia quando a conexão for restabelecida. Ações como **Adicionar tarefa**, **Marcar como feita**, **Adiar** e os trechos de reuniões gravadas ficam na fila, armazenados com privacidade no relógio, e são enviados automaticamente quando o celular se reconecta. Se não for possível acessar sua Machine, eles continuam na fila e tentam novamente.

Uma gravação aguardando envio nunca é apagada automaticamente. **Gravar reunião** mostra a gravação na lista, com as opções **Enviar agora** e **Descartar**.

Tudo o que estiver aguardando pertence à Machine em que o celular estava conectado quando você criou o conteúdo. Se o celular estiver conectado a outra Machine, o relógio descarta o conteúdo e avisa, em vez de enviá-lo para ela.
