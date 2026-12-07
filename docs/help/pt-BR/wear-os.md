---
title: App de relógio para Wear OS
area: getting-started
summary: Converse com a The Machine, cuide das suas principais tarefas e grave notas de reunião em um relógio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: b9344e7aafa97fc2
---
O app complementar para Wear OS vem com [The Machine para Android](mobile-app.md) no Google Play (Wear OS 4 ou posterior). Ele usa a sessão já iniciada no seu celular Android pareado, sem precisar parear nem fazer login no relógio.

O relógio nunca armazena o endereço da sua Machine, cookies ou credenciais. Todas as solicitações vão do relógio para o app no celular pela Wearable Data Layer do Google, e o celular se comunica com a sua Machine.

## Configurar

1. Instale a The Machine no seu celular Android pelo Google Play e faça login.
2. Abra o Google Play no relógio Wear OS e instale a The Machine em Apps no seu celular.
3. Abra a The Machine no relógio uma vez. As tarefas chegam automaticamente do celular.
4. Opcional: adicione o bloco **Conversa**, o bloco **Tarefas** e a complicação **Tarefas** ao mostrador do relógio.

## Converse ao vivo no pulso

Toque em **Conversa** na tela principal ou no bloco **Conversa**, ou defina a The Machine como app de assistente digital do relógio ao manter o botão pressionado, para iniciar a conversa completa na barra lateral. Ela percorre **Para você** item por item, lê e altera rascunhos, adia tarefas, marca tarefas como feitas, adiciona tarefas, procura pessoas, projetos, reuniões e promessas, lembra conversas anteriores e aceita comandos como "fazer" e "relatar um bug". Veja [Converse ao vivo](talk-live.md#on-your-watch).

Quando outro app abre a The Machine, a conversa espera você tocar em **Conversa**.

Abra qualquer tarefa no relógio e toque em **Conversa** para falar somente sobre ela (por até 10 minutos; a conversa na barra lateral dura até 30 minutos e mostra uma contagem regressiva no último minuto).

O áudio usa o microfone e o alto-falante do relógio ou, se houver, fones Bluetooth conectados, e é transmitido pelo celular Android pareado. Fale durante a conversa para interrompê-la. O microfone do relógio fica ativo somente quando **Ao vivo** está ligado e o áudio não está silenciado. O áudio nunca é armazenado. Uma atividade em andamento mantém a conversa ativa com a tela desligada. Dizer "tchau" encerra a conversa.

O envio por voz segue as mesmas regras da sua Machine: o rascunho inteiro é lido em voz alta (destinatários, Cc, Bcc, assunto, arquivos e texto), só um "sim" claro envia, **Desfazer** faz a contagem regressiva na tela do relógio e por voz, e rascunhos muito longos aguardam até que você use a tela do celular ou do computador.

## Tarefas no pulso

Adicione a complicação **Tarefas** ao mostrador do relógio para ver quantas tarefas estão em **Para você**. O bloco **Tarefas** mostra os títulos das 3 principais.

Toque em qualquer tarefa para ler o título, o resumo de uma linha e a data de vencimento ("Vence amanhã", "Vence qui."). Depois, toque em **Conversa**, **Marcar como feito** ou **Adiar**. Não há um botão de envio direto no relógio. O envio só acontece depois que a conversa lê o conteúdo e você confirma, ou pelo celular ou computador.

Para economizar bateria, o relógio nunca busca atualizações em intervalos regulares. O celular envia tarefas atualizadas quando chegam notificações, depois de uma ação e, no máximo, a cada 15 minutos enquanto houver um relógio pareado.

## Gravar notas de reunião

Toque em **Gravar reunião** no relógio ou no bloco **Conversa**. A tela mostra um lembrete para avisar as pessoas da reunião de que a gravação está ativa. A gravação só começa quando você toca em **Iniciar gravação**.

Durante a gravação, o relógio mostra um cronômetro ao vivo, o botão **Parar** e um indicador de atividade no mostrador, por até 2 horas.

O áudio é transmitido ao celular em trechos de 30 segundos. Sua Machine o transcreve como faz com a [entrada por voz](voice-input.md), associa a gravação à reunião do calendário que coincide com esse horário (somente quando há exatamente uma) e cria notas da reunião e tarefas de follow-up. Se não houver uma única reunião coincidente, as notas são salvas como suas.

O áudio é apagado do relógio e do celular assim que sua Machine confirma o recebimento de cada trecho. Nada é enviado a terceiros, exceto ao provedor de IA configurado na sua Machine.

## Quando o celular não está por perto

Se o celular não estiver por perto, o relógio mostrará **Celular desconectado**. A **Conversa** ao vivo precisa do celular e não começa até que a conexão seja restabelecida. Ações como **Marcar como feito**, **Adiar** e trechos de reuniões gravadas ficam na fila privada do relógio e são enviadas automaticamente quando o celular se reconecta. Se não for possível acessar sua Machine, as ações ficam na fila e tentam novamente.

Uma gravação aguardando envio nunca é apagada automaticamente. Em **Gravar reunião**, ela aparece com as opções **Enviar agora** e **Descartar**.

Tudo o que estiver aguardando pertence à Machine em que seu celular estava conectado quando você criou o item. Se agora o celular estiver conectado a outra Machine, o relógio descarta o item e avisa você, em vez de enviá-lo para essa outra Machine.
