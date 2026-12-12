---
title: Chats do Signal
area: connections
summary: Seus chats e grupos do Signal, acessados como em um dispositivo vinculado ao seu celular. As respostas só são enviadas depois da sua aprovação.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: a507ab1e3671faa1
---
## O que ela lê

Sua Machine acessa seus chats e grupos como um dispositivo vinculado ao seu celular, assim como no Signal Desktop. O Signal não envia mensagens antigas para um novo dispositivo vinculado, então sua Machine começa a ler as mensagens a partir do momento em que você a vincula. Uma nova mensagem chega à sua Machine em cerca de 15 segundos.

Na [Caixa de entrada](inbox.md), marcas de confirmação circuladas aparecem ao lado do horário das mensagens que você envia. Uma significa que a mensagem foi enviada, duas significam que foi entregue e duas marcas preenchidas significam que foi lida. Em um grupo, essas confirmações podem vir de apenas uma pessoa. O Signal só compartilha confirmações de leitura quando as duas pessoas ativam esse recurso.

Fotos, mensagens de voz e arquivos aparecem identificados pelo tipo ("Enviou uma foto"), nunca com o conteúdo. Mídias de visualização única não mantêm nenhum conteúdo. As edições e exclusões refletem o que aconteceu no seu celular, e as mensagens temporárias somem da sua Machine quando o temporizador termina.

Stories, chamadas e Note to Self são ignorados. Nada é marcado como lido.

## O que ela pode enviar

Envie uma mensagem de texto para um chat existente. Quando você digita no chat, sua mensagem é enviada sem citação. Um rascunho de tarefa cita a mensagem original somente se outra pessoa tiver escrito no mesmo chat desde então. As mensagens são enviadas uma de cada vez, com uma pausa entre elas.

Se uma tarefa chegar por e-mail, mas você conversar com essa pessoa pelo Signal, diga isso no chat da tarefa. Sua Machine encontra o chat existente com essa pessoa e muda o rascunho para o Signal, para você revisar e enviar. Ela nunca inicia um novo chat.

As reações aparecem na mensagem. Passe o cursor sobre ela ou toque e segure para reagir usando sua conta vinculada do Signal. Escolha o mesmo emoji novamente para removê-lo ou escolha outro para substituí-lo.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e escolha Chats do Signal.
2. No celular, abra o Signal, vá para Configurações, **Dispositivos vinculados**, **Vincular novo dispositivo** e leia o código.

Para ler o código, você precisa de uma segunda tela: o Signal só vincula dispositivos por código QR. Ou execute `assistant connect signal` em um terminal e leia o código exibido.

Sua Machine mantém as chaves do dispositivo vinculado nela. Elas nunca saem dela.

## Quando para de funcionar

O recurso usa signal-cli, um cliente não oficial do Signal. Sua Machine baixa uma versão específica e verifica a soma de verificação antes de executá-la. O Signal pode parar de aceitá-lo a qualquer momento.

- **O Signal desvinculou esta Machine**: você removeu a Machine pelo celular ou o Signal encerrou o vínculo. Pressione **Reconectar** em **Conexões** e leia um novo código.
- **Atualize The Machine para o Signal**: o Signal não aceita mais este cliente do Signal. Atualize The Machine.

## Remover

Em **Conexões**, abra Chats do Signal, vá para **Detalhes** e toque em **Desconectar**. Sua Machine apaga as chaves e tudo o que armazenou para o Signal. Depois, remova-a também pelo celular: abra o Signal, vá para Configurações, **Dispositivos vinculados**, toque em The Machine e desvincule-a.
