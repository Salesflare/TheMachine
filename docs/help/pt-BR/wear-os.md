---
title: App para relógio Wear OS
area: getting-started
summary: Adicione tarefas por voz, converse com a The Machine, gerencie suas tarefas e grave notas de reuniões no relógio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 1d880e7630d95f5a
---
O app complementar para Wear OS vem com [The Machine para Android](mobile-app.md) no Google Play (Wear OS 4 ou posterior). Ele usa a sessão iniciada no seu celular Android pareado, sem precisar parear ou fazer login separadamente no relógio.

O relógio nunca armazena o endereço da sua Machine, cookies ou credenciais. Todas as solicitações vão do relógio para o app do celular pela Wearable Data Layer do Google, e o celular se comunica com a sua Machine.

## Configure

1. Instale The Machine no seu celular Android pelo Google Play e faça login.
2. Abra o Google Play no relógio Wear OS e instale The Machine em Apps no seu celular.
3. Suas tarefas chegam automaticamente do celular, sem precisar abrir o app. Até as primeiras chegarem, o relógio mostra **Atualizando…**.
4. Opcional: adicione os blocos **Adicionar tarefa**, **Conversar** e **Tarefas**, além da complicação **Tarefas** ao mostrador do relógio.

## Adicione uma tarefa por voz

**Adicionar tarefa** é o primeiro botão na tela principal do relógio e também tem um bloco próprio. Pressione o botão e diga o que precisa ser feito. O relógio começa a ouvir na hora e, quando você parar de falar, sua Machine adiciona o que foi dito como tarefa, assim como **Nova tarefa** faz no app. **Adicionada** mostra o título. Durante alguns minutos, **Desfazer** remove a tarefa como se ela nunca tivesse sido adicionada. Para digitar, pressione **Teclado**. Na primeira vez, o relógio pede acesso ao microfone.

Se o celular não estiver por perto, a tarefa fica no relógio e é enviada para sua Machine quando o celular voltar.

## Converse ao vivo no pulso

Toque em **Conversar** na tela principal ou no bloco **Conversar**, ou configure The Machine como o app de assistente digital do relógio, ativado ao manter o botão pressionado, para iniciar a conversa completa pela barra lateral. Ela percorre **Para você** item por item, lê e altera rascunhos, adia tarefas, marca tarefas como feitas, adiciona tarefas, busca pessoas, projetos, reuniões e promessas, lembra de conversas anteriores e aceita comandos como "fazer" e "relatar um bug". Consulte [Converse ao vivo](talk-live.md#on-your-watch).

Quando outro app abre The Machine, a conversa aguarda você tocar em **Conversar**.

Abra qualquer tarefa no relógio e toque em **Conversar** para falar apenas sobre ela (por até 10 minutos; a conversa pela barra lateral dura até 30 minutos e mostra uma contagem regressiva no último minuto).

O áudio usa o microfone e o alto-falante do relógio ou, se estiverem conectados, fones Bluetooth. Ele é transmitido pelo celular Android pareado. Você pode interromper a conversa falando. O microfone do relógio só fica ligado quando **Ao vivo** está ativo e sem áudio silenciado. O áudio nunca é armazenado. Uma atividade em andamento mantém a conversa ativa com a tela apagada. Dizer tchau encerra a conversa.

Se a conexão com o celular cair por um instante, o relógio mostra **Reconectando…** e retoma a mesma conversa. Se a conversa já estiver aberta no computador, o relógio oferece **Encerrar e começar aqui**.

O envio por voz segue as mesmas regras da sua Machine: o rascunho inteiro é lido em voz alta (destinatários, Cc, Bcc, assunto, arquivos e texto), só um sim claro envia, **Desfazer** mostra uma contagem regressiva na tela do relógio e por voz, e rascunhos longos demais aguardam na tela do celular ou do computador.

## Tarefas no pulso

Adicione a complicação **Tarefas** ao mostrador do relógio para ver quantas tarefas estão em **Para você**. O app mostra a mesma quantidade em **Para você**. Toque na complicação para abrir o app no relógio. O bloco **Tarefas** mostra os 3 primeiros títulos, e o app do relógio lista tudo que está em **Para você**, na mesma ordem do app. As solicitações do seu Fleet e as tarefas além das primeiras 100 ficam no celular. No fim da lista, aparece a quantidade que ficou de fora.

Toque em qualquer tarefa para ler o título, o resumo de uma linha e o prazo ("Vence amanhã", "Vence qui."). Depois, toque em **Conversar**, **Marcar como feita** ou **Adiar**. Não há um botão direto de envio no relógio. O envio só acontece após a leitura e a confirmação pela conversa, ou pelo celular ou computador.

Para economizar bateria, o relógio nunca busca atualizações em intervalos regulares. O celular envia tarefas atualizadas quando sua Machine manda uma atualização, após uma ação e a cada 15 minutos enquanto houver um relógio pareado, mesmo que o app do celular esteja fechado. Se você abrir o app, o bloco ou a complicação e as tarefas tiverem mais de 15 minutos, o relógio pede novas tarefas ao celular.

## Grave notas de reunião

Toque em **Gravar reunião** no relógio ou no bloco **Conversar**. A tela lembra você de avisar as pessoas na reunião de que a gravação está ativa. A gravação só começa quando você pressiona **Começar a gravar**.

Durante a gravação, o relógio mostra um cronômetro ao vivo, o botão **Parar** e um indicador de atividade no mostrador, por até 2 horas.

O áudio é transmitido ao celular em trechos de 30 segundos. Sua Machine transcreve o áudio como faz com a [entrada por voz](voice-input.md), associa a gravação à reunião do calendário que coincidir com o horário (somente quando houver exatamente uma) e cria notas da reunião e tarefas de follow-up. Se não houver nenhuma reunião nesse horário, as notas são salvas como suas.

Quando as notas estiverem prontas, seu celular e relógio mostram **Notas prontas**, e uma tarefa **Notas da gravação das 14:02** (ou **Notas de** seguido do nome da reunião) abre as notas. Uma próxima etapa que ninguém mais assumiu fica com você.

O áudio é apagado do relógio e do celular assim que sua Machine confirma o recebimento de cada trecho. Nada é enviado a terceiros, exceto ao provedor de IA configurado para sua Machine.

## Quando o celular não está por perto

Se o celular não estiver por perto, o relógio mostra **Telefone desconectado**. A conversa ao vivo em **Conversar** precisa do celular e não começa até que ele se reconecte. Ações como **Adicionar tarefa**, **Marcar como feita**, **Adiar** e trechos de gravações de reuniões ficam em uma fila privada no relógio e são enviados automaticamente quando o celular se reconecta. Se não for possível conectar à sua Machine, eles ficam na fila e novas tentativas são feitas.

Uma gravação aguardando envio nunca é apagada automaticamente. **Gravar reunião** mostra a gravação com as opções **Enviar agora** e **Descartar**.

Tudo que está aguardando pertence à Machine em que seu celular estava conectado quando você criou o item. Se agora o celular estiver conectado a outra Machine, o relógio descarta o item e avisa você, em vez de enviá-lo para lá.
