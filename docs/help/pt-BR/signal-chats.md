---
title: Conversas do Signal
area: connections
summary: Suas conversas e grupos do Signal, lidos como dispositivo vinculado ao seu celular. As respostas só são enviadas depois da sua aprovação.
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, signal_store.py, machine/sending/signal_send.py
keywords: Signal, linked device, QR code
translated: aeff4b209d06c870
---
## O que ela lê

Seus chats e grupos, como em um dispositivo vinculado ao seu celular, como no Signal Desktop. O Signal não envia mensagens antigas para um novo dispositivo vinculado, então ela começa a ler as mensagens a partir do momento em que você faz o vínculo. Uma nova mensagem chega à sua Machine em cerca de 15 segundos.

Na [Caixa de entrada](inbox.md), marcas de verificação dentro de círculos aparecem ao lado do horário das mensagens que você envia. Uma significa que foi enviada, duas significam que foi entregue, e duas marcas preenchidas significam que foi lida. Em um grupo, essas confirmações podem vir de apenas uma pessoa. O Signal só compartilha confirmações de leitura quando as duas pessoas ativaram esse recurso.

Fotos, mensagens de voz e arquivos aparecem identificados pelo tipo ("Enviou uma foto"), nunca com o conteúdo. Mídias de visualização única não exibem conteúdo algum. As edições e exclusões refletem o que aconteceu no seu celular, e as mensagens temporárias desaparecem da sua Machine quando o prazo termina.

Uma pessoa marcada em um grupo aparece como "@" e o nome dela, ou o número, quando o chat não tem um nome para ela.

Stories, chamadas e Note to Self são ignorados. Nada é marcado como lido.

## O que ela pode enviar

Envie uma mensagem de texto em um chat existente. Quando você digita na conversa, sua mensagem é enviada sem citação. Um rascunho de tarefa cita a mensagem original somente se outra pessoa tiver escrito no mesmo chat desde então. As mensagens são enviadas uma por vez, com uma pausa entre elas.

Se uma tarefa chegou por e-mail, mas você conversa com essa pessoa pelo Signal, avise no chat da tarefa. The Machine encontra o chat existente com essa pessoa e muda o rascunho para o Signal, para você revisar e enviar. Ela nunca inicia um chat novo.

As reações aparecem na mensagem. Passe o cursor sobre ela ou mantenha o dedo pressionado para reagir pela sua conta vinculada do Signal. Escolha o mesmo emoji novamente para removê-lo ou escolha outro para substituí-lo.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e selecione Conversas do Signal.
2. No celular, abra o Signal, vá para Configurações, **Dispositivos vinculados**, **Vincular novo dispositivo** e escaneie o código.

Para escanear, você precisa de uma segunda tela: o Signal só vincula um dispositivo por código QR. Outra opção é executar `assistant connect signal` em um terminal e escanear o código exibido.

Sua Machine mantém as chaves do dispositivo vinculado nela. Elas nunca saem dela.

## Quando para de funcionar

Ela usa signal-cli, um cliente não oficial do Signal. Sua Machine baixa uma versão específica e verifica a soma de verificação antes de executá-la. O Signal pode deixar de aceitá-la a qualquer momento.

- **O Signal desvinculou esta Machine**: você removeu o vínculo no celular ou o Signal encerrou a conexão. Pressione **Reconectar** em **Conexões** e escaneie um novo código.
- **Atualize The Machine para o Signal**: o Signal não aceita mais o cliente do Signal desta Machine. Atualize The Machine.

## Remover

Abra **Conexões**, selecione Conversas do Signal, **Detalhes** e **Desconectar**. Sua Machine apaga as chaves e tudo o que armazenou para o Signal. Depois, remova o dispositivo também no celular: abra o Signal, Configurações, **Dispositivos vinculados**, toque em The Machine e desvincule-a.
