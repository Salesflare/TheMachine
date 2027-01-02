---
title: Conversas do Signal
area: connections
summary: Suas conversas e grupos do Signal, lidos como em um dispositivo conectado ao seu celular. As respostas só são enviadas depois que você aprova.
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, machine/chat_stores/signal_store.py, machine/sending/signal_send.py
keywords: Signal, linked device, QR code
translated: 3c3e5e29b3450924
---
## O que ela lê

Suas conversas e grupos, como em um dispositivo conectado ao seu celular, igual ao Signal Desktop. O Signal não envia mensagens antigas para um novo dispositivo conectado, então ela começa a ler a partir do momento em que você faz a vinculação. Uma nova mensagem chega à sua Machine em cerca de 15 segundos.

Na [Caixa de entrada](inbox.md), marcas de confirmação circuladas aparecem ao lado do horário das mensagens que você envia. Uma significa que foi enviada, duas que foi entregue e duas marcas preenchidas que foi lida. Em um grupo, essas confirmações podem vir de apenas um dos membros. O Signal só compartilha confirmações de leitura quando as duas pessoas ativaram esse recurso.

Fotos, mensagens de voz e arquivos aparecem identificados pelo tipo ("Enviou uma foto"), nunca com o conteúdo. Mídias de visualização única não deixam nenhum conteúdo. As edições e exclusões acompanham o que aconteceu no seu celular, e as mensagens temporárias desaparecem da sua Machine quando o tempo acaba.

A conversa aparece com o nome da pessoa ou do grupo. Se o Signal descobrir o nome depois, ele também aparece nas mensagens anteriores.

Quando alguém é mencionado em um grupo, aparece como "@" seguido do nome ou do número, se a conversa não tiver um nome para essa pessoa.

Stories, chamadas e Note to Self são ignorados. Nada é marcado como lido.

## O que ela pode enviar

Envie uma mensagem de texto para uma conversa existente. Quando você digita na conversa, a mensagem é enviada sem citação. Um rascunho de tarefa cita a mensagem original somente se outra pessoa tiver escrito na mesma conversa desde então. As mensagens são enviadas uma de cada vez, com uma pausa entre elas.

Se uma tarefa chegou por e-mail, mas você conversa com essa pessoa pelo Signal, diga isso no chat da tarefa. A The Machine encontra a conversa existente com essa pessoa e muda o rascunho para o Signal, para você revisar e enviar. Ela nunca inicia uma conversa nova.

As reações aparecem na mensagem. Passe o cursor sobre ela ou toque e segure para reagir pela sua conta do Signal vinculada. Selecione **Remover reação** para desfazer a reação ou escolha outra para substituí-la.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e escolha Conversas do Signal.
2. No celular, abra o Signal, vá para Configurações, **Dispositivos vinculados**, **Vincular novo dispositivo** e escaneie o código.

Para escanear, você precisa de uma segunda tela: o Signal só permite vincular um dispositivo por código QR. Ou execute `assistant connect signal` em um terminal e escaneie o código exibido.

A sua Machine mantém as chaves do dispositivo conectado nela. Elas nunca saem dela.

## Quando a conexão para de funcionar

Ela usa signal-cli, um cliente não oficial do Signal. A sua Machine baixa uma versão específica e verifica a soma de verificação antes de executá-la. O Signal pode parar de aceitá-la a qualquer momento.

- **O Signal desvinculou esta Machine**: você a removeu pelo celular ou o Signal encerrou a vinculação. Pressione **Reconectar** em **Conexões** e escaneie um novo código.
- **Atualize The Machine para o Signal**: o Signal não aceita mais o cliente do Signal usado por esta Machine. Atualize The Machine.

## Remover

Em **Conexões**, abra Conversas do Signal, toque em **Detalhes** e depois em **Desconectar**. A sua Machine apaga as chaves e tudo o que guardou para o Signal. Depois, remova-a também pelo celular: abra o Signal, vá para Configurações, toque em **Dispositivos vinculados**, toque em The Machine e desvincule-a.
