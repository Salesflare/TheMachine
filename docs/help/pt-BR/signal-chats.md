---
title: Conversas do Signal
area: connections
summary: Suas conversas e grupos do Signal, lidos como um dispositivo vinculado ao seu celular. As respostas só são enviadas depois da sua aprovação.
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, machine/chat_stores/signal_store.py, machine/sending/signal_send.py
keywords: Signal, linked device, QR code
translated: e184ede095f018e8
---
## O que ela lê

Suas conversas e grupos, como em um dispositivo vinculado ao seu celular, parecido com o Signal Desktop. O Signal não envia mensagens antigas para um novo dispositivo vinculado, então ela começa a ler a partir do momento em que você faz a conexão. Uma nova mensagem chega à sua Machine em cerca de 15 segundos.

Na [Caixa de entrada](inbox.md), aparecem marcas de verificação circuladas ao lado do horário das mensagens que você envia. Uma significa que foi enviada, duas significam que foi entregue, e duas marcas preenchidas significam que foi lida. Em um grupo, essas confirmações podem vir de apenas uma pessoa. O Signal só compartilha confirmações de leitura quando as duas pessoas ativaram esse recurso.

Fotos, mensagens de voz e arquivos aparecem identificados pelo tipo ("Enviou uma foto"), nunca com o conteúdo. Mídias de visualização única não mantêm nenhum conteúdo. Edições e exclusões refletem o que aconteceu no seu celular, e as mensagens temporárias desaparecem da sua Machine quando o tempo acaba.

Quando alguém é mencionado em um grupo, aparece como "@" e o nome da pessoa, ou o número dela se a conversa não tiver um nome para ela.

Stories, chamadas e Note to Self são ignorados. Nada é marcado como lido.

## O que ela pode enviar

Envie uma mensagem de texto em uma conversa existente. Quando você digita na conversa, sua mensagem é enviada sem citação. Um rascunho de tarefa cita a mensagem original somente se outra pessoa tiver escrito na mesma conversa desde então. As mensagens são enviadas uma de cada vez, com uma pausa entre elas.

Se uma tarefa chegou por e-mail, mas você conversa com essa pessoa pelo Signal, diga isso no chat da tarefa. A The Machine encontra a conversa existente com essa pessoa e muda o rascunho para o Signal, para você revisar e enviar. Ela nunca inicia uma conversa nova.

As reações aparecem na mensagem. Passe o cursor sobre ela ou mantenha a mensagem pressionada para reagir pela sua conta vinculada do Signal. Escolha o mesmo emoji de novo para removê-lo ou escolha outro para substituí-lo.

## Conectar

1. No painel, abra **Conexões**, depois **Chat** e escolha Conversas do Signal.
2. No celular, abra o Signal, vá até Configurações, **Dispositivos vinculados**, **Vincular novo dispositivo** e escaneie o código.

Para escanear, você precisa de uma segunda tela: o Signal só permite vincular um dispositivo por código QR. Outra opção é executar `assistant connect signal` em um terminal e escanear o código exibido.

Sua Machine guarda as chaves do dispositivo vinculado nela mesma. Elas nunca saem dela.

## Quando a conexão é interrompida

O recurso usa signal-cli, um cliente não oficial do Signal. Sua Machine baixa uma versão específica e verifica a soma de verificação antes de executá-la. O Signal pode deixar de aceitá-la a qualquer momento.

- **O Signal desvinculou esta Machine**: você removeu a conexão no celular ou o Signal encerrou o vínculo. Pressione **Reconectar** em **Conexões** e escaneie um novo código.
- **Atualize The Machine para o Signal**: o Signal não aceita mais o cliente do Signal desta Machine. Atualize The Machine.

## Remover

Abra **Conexões**, escolha Conversas do Signal, **Detalhes** e **Desconectar**. Sua Machine apaga as chaves e os dados que guardou para o Signal. Depois, remova o dispositivo também no celular: abra o Signal, vá até Configurações, **Dispositivos vinculados**, toque em The Machine e desvincule-a.
