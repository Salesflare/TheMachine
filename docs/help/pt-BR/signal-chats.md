---
title: Conversas do Signal
area: connections
summary: Suas conversas e grupos do Signal, lidos como um dispositivo vinculado ao seu celular. As respostas só são enviadas depois que você aprova.
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 11a6e47b7b35e32c
---
## O que ela lê

Suas conversas e grupos, como um dispositivo vinculado ao seu celular, assim como no Signal Desktop. O Signal não envia mensagens antigas para um novo dispositivo vinculado, então ela começa a ler a partir do momento em que você a vincula. Uma nova mensagem chega à sua Machine em cerca de 15 segundos.

Na [Caixa de entrada](inbox.md), marcas de confirmação circuladas aparecem ao lado do horário das mensagens que você envia. Uma significa que a mensagem foi enviada, duas significam que foi entregue e duas marcas preenchidas significam que foi lida. Em um grupo, essas confirmações podem vir de apenas um membro. O Signal só compartilha confirmações de leitura quando as duas pessoas ativaram esse recurso.

Fotos, mensagens de voz e arquivos aparecem identificados pelo tipo ("Enviou uma foto"), nunca com o conteúdo. Mídias de visualização única não têm conteúdo armazenado. Edições e exclusões refletem o que aconteceu no seu celular, e as mensagens temporárias desaparecem da sua Machine quando o tempo acaba.

Uma pessoa marcada em um grupo aparece como "@" seguido do nome ou, quando não há um nome para ela na conversa, do número.

Stories, chamadas e Note to Self são ignorados. Nada é marcado como lido.

## O que ela pode enviar

Envie um texto para uma conversa existente. Quando você digita na conversa, sua mensagem é enviada sem citação. Um rascunho de tarefa cita a mensagem original apenas se outra pessoa tiver escrito na mesma conversa depois dela. As mensagens são enviadas uma de cada vez, com uma pausa entre elas.

Se uma tarefa chegou por e-mail, mas você conversa com essa pessoa pelo Signal, diga isso no chat da tarefa. The Machine encontra a conversa existente com essa pessoa e muda o rascunho para Signal, para você revisar e enviar. Ela nunca inicia uma conversa nova.

As reações aparecem na mensagem. Passe o cursor sobre ela ou mantenha-a pressionada para reagir usando sua conta vinculada do Signal. Escolha o mesmo emoji para removê-lo ou outro para substituí-lo.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e selecione Conversas do Signal.
2. No celular, abra Configurações no Signal, toque em **Dispositivos vinculados**, **Vincular novo dispositivo** e leia o código.

Para ler o código, você precisa de uma segunda tela: o Signal só vincula um dispositivo por QR code. Ou execute `assistant connect signal` em um terminal e leia o código exibido.

Sua Machine mantém as chaves do dispositivo vinculado nela. Elas nunca saem dela.

## Quando para de funcionar

Esse recurso usa signal-cli, um cliente não oficial do Signal. Sua Machine baixa uma versão específica e verifica a soma de verificação antes de executá-la. O Signal pode deixar de aceitá-la a qualquer momento.

- **O Signal desvinculou esta Machine**: você a removeu no celular ou o Signal encerrou o vínculo. Pressione **Reconectar** em **Conexões** e leia um novo código.
- **Atualize The Machine para o Signal**: o Signal não aceita mais o cliente do Signal usado pela sua Machine. Atualize The Machine.

## Remover

Em **Conexões**, abra Conversas do Signal, toque em **Detalhes** e depois em **Desconectar**. Sua Machine apaga as chaves e tudo o que armazenou para o Signal. Remova-a também no celular: abra o Signal, vá para Configurações, toque em **Dispositivos vinculados**, selecione The Machine e desvincule-a.
