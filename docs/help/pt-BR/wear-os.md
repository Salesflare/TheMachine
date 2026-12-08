---
title: App para relógio Wear OS
area: getting-started
summary: Adicione tarefas por voz, converse com a The Machine, gerencie suas tarefas e grave notas de reunião no relógio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 0ded254bdf414e00
---
O app complementar para Wear OS vem com [The Machine para Android](mobile-app.md) no Google Play (Wear OS 4 ou posterior). Ele usa o login já existente no seu celular Android pareado, sem precisar parear ou fazer login no relógio.

O relógio nunca armazena o endereço da sua Machine, cookies ou credenciais. Todas as solicitações vão do relógio para o app do celular pela Wearable Data Layer do Google, e o celular se comunica com sua Machine.

## Configurar

1. Instale The Machine no seu celular Android pelo Google Play e faça login.
2. Abra o Google Play no relógio Wear OS e instale The Machine em Apps no seu celular.
3. Suas tarefas chegam automaticamente do celular, sem precisar abrir o app nele. Até as primeiras tarefas chegarem, o relógio mostra **Atualizando…**.
4. Opcional: adicione os blocos **Adicionar tarefa**, **Conversar** e **Tarefas**, além da complicação **Tarefas** no mostrador do relógio.

## Adicionar uma tarefa por voz

**Adicionar tarefa** é o primeiro botão na tela principal do relógio e também tem um bloco próprio. Toque nele e diga o que precisa ser feito. O relógio começa a ouvir imediatamente. Quando você parar de falar, sua Machine adicionará o que você disse como uma tarefa, como acontece com **Nova tarefa** no app. **Adicionada** mostra o título, e **Desfazer** fica disponível por alguns minutos. Para digitar, toque em **Teclado**. Na primeira vez, o relógio pedirá acesso ao microfone.

Se o celular não estiver por perto, a tarefa fica no relógio e vai para sua Machine quando o celular voltar.

## Converse ao vivo no pulso

Toque em **Conversar** na tela principal ou no bloco **Conversar**, ou defina The Machine como o app de assistente digital do relógio, ativado ao manter o botão pressionado, para iniciar a conversa completa pela barra lateral. Ela percorre **Para você** item por item, lê e altera rascunhos, adia tarefas, marca tarefas como feitas, adiciona tarefas, busca pessoas, projetos, reuniões e promessas, lembra conversas anteriores e entende comandos como "faça" e "relatar um bug". Saiba mais em [Converse ao vivo](talk-live.md#on-your-watch).

Quando outro app abre The Machine, a conversa aguarda você tocar em **Conversar**.

Abra qualquer tarefa no relógio e toque em **Conversar** para falar apenas sobre ela (por até 10 minutos; a conversa pela barra lateral dura até 30 minutos e mostra uma contagem regressiva no último minuto).

O áudio usa o microfone e o alto-falante do relógio ou, se houver, fones Bluetooth conectados. Ele é transmitido pelo celular Android pareado. Você pode interromper a conversa falando por cima. O microfone do relógio só fica ligado enquanto a conversa está **Ao vivo** e sem o áudio silenciado. O áudio nunca é armazenado. Uma atividade contínua mantém a conversa ativa com a tela apagada, e dizer adeus encerra a conversa.

Se a conexão com o celular cair por um instante, o relógio mostra **Reconectando…** e retoma a mesma conversa. Se a conversa já estiver aberta no computador, o relógio oferece a opção **Encerrar lá e começar aqui**.

O envio por voz segue as mesmas regras da sua Machine: o rascunho inteiro é lido em voz alta (destinatários, Cc, Cco, assunto, arquivos e texto), só é enviado após uma confirmação clara, e a contagem regressiva de **Desfazer** aparece na tela do relógio e pode ser acompanhada por voz. Rascunhos longos demais aguardam até que você use a tela do celular ou do computador.

## Tarefas no pulso

Adicione a complicação **Tarefas** ao mostrador do relógio para ver quantas tarefas estão em **Para você**. O número é o mesmo que aparece em **Para você** no app. Toque na complicação para abrir o app no relógio. O bloco **Tarefas** mostra os três primeiros títulos, e o app do relógio lista tudo em **Para você**, na mesma ordem do app. As solicitações do seu Fleet e as tarefas que passarem das primeiras 100 ficam no celular. O fim da lista informa quantas são.

Toque em qualquer tarefa para ler o título, o resumo de uma linha e a data de vencimento ("Vence amanhã", "Vence qui."). Depois, toque em **Conversar**, **Marcar como feita** ou **Adiar**. Não há um botão de envio direto no relógio. O envio só é feito pela leitura e confirmação durante uma conversa ou pelo celular ou computador.

Para economizar bateria, o relógio não busca atualizações em intervalos regulares. O celular envia tarefas atualizadas quando sua Machine envia uma atualização, após uma ação e a cada 15 minutos enquanto houver um relógio pareado, mesmo que o app do celular esteja fechado. Se você abrir o app, o bloco ou a complicação de tarefas que não são atualizadas há mais tempo, o relógio pedirá tarefas novas ao celular.

## Gravar notas de reunião

Toque em **Gravar reunião** no relógio ou no bloco **Conversar**. A tela lembra você de avisar às pessoas na reunião que a gravação está ativa. A gravação só começa quando você toca em **Começar gravação**.

Durante a gravação, o relógio mostra um cronômetro ao vivo, o botão **Parar** e um indicador de atividade contínua no mostrador, por até 2 horas.

O áudio é transmitido ao celular em trechos de 30 segundos. Sua Machine transcreve o áudio como faz com a [entrada por voz](voice-input.md), associa a gravação à reunião do calendário que coincidir com ela (somente quando houver exatamente uma) e cria notas da reunião e tarefas de follow-up. Se não houver nenhuma reunião coincidente, as notas são salvas como suas.

Quando as notas estiverem prontas, o celular e o relógio mostram **Notas prontas**, e uma tarefa chamada **Notas da gravação das 14:02** ou **Notas de** seguida do nome da reunião abre as notas. Uma próxima etapa que ninguém mais assumiu fica para você.

O áudio é apagado do relógio e do celular assim que sua Machine confirma o recebimento de cada trecho. Nenhum dado é enviado a terceiros, exceto ao provedor de IA configurado na sua Machine.

## Quando o celular não está por perto

Se o celular não estiver por perto, o relógio mostra **Celular desconectado**. A conversa ao vivo em **Conversar** precisa do celular e não começa até que ele se reconecte. Ações como **Adicionar tarefa**, **Marcar como feita**, **Adiar** e os trechos de gravação de reuniões ficam na fila privada do relógio e são enviados automaticamente quando o celular se reconecta. Se não for possível acessar sua Machine, eles ficam na fila e tentam novamente.

Uma gravação que aguarda envio nunca é apagada automaticamente. Em **Gravar reunião**, ela aparece com as opções **Enviar agora** e **Descartar**.

Tudo o que estiver na fila pertence à Machine em que seu celular estava conectado quando você criou o item. Se agora o celular estiver conectado a outra Machine, o relógio descarta o item e avisa você, em vez de enviá-lo para ela.
