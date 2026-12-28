---
title: Conversas do Telegram
area: connections
summary: Suas conversas e pequenos grupos do Telegram, lidos como um dispositivo da sua própria conta. As respostas só são enviadas depois da sua aprovação.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, machine/chat_stores/telegram_store.py, next_actions.py
translated: c816861f7d1c3928
---
## O que ela lê

Seus chats privados e grupos com até 50 pessoas, como um dispositivo conectado à sua própria conta do Telegram, assim como o Telegram Desktop. Ao conectar, ela lê as mensagens dos últimos 7 dias e, depois, as que chegam, inclusive enquanto sua Machine está desligada. Uma nova mensagem chega à sua Machine em cerca de 15 segundos.

Na [Caixa de entrada](inbox.md), uma marca significa que o Telegram recebeu a mensagem. Duas marcas significam que alguém leu. Em um grupo, pode ser qualquer outro participante. O Telegram não mostra uma marca de entrega separada.

Ela nunca lê canais, bots, Mensagens salvas nem as mensagens de serviço do próprio Telegram. Conversas silenciadas e arquivadas também são ignoradas.

Ela não altera seu status de leitura nem seu status online: nada é marcado como lido, e seu celular continua mostrando as mensagens novas como novas.

Isso é separado do [Telegram](telegram.md), em que seu próprio bot envia suas tarefas.

## O que ela pode enviar

Uma mensagem de texto em uma conversa existente, só depois que você a aprovar na tarefa. As mensagens são enviadas uma por vez, com uma pausa entre elas.

Se uma tarefa chegou por e-mail, mas você conversa com essa pessoa pelo Telegram, avise no chat da tarefa. A The Machine encontra a conversa que você já tem com essa pessoa e muda o rascunho para o Telegram, para você revisar e enviar. Ela nunca inicia uma conversa nova.

Passe o cursor sobre uma mensagem ou mantenha o dedo pressionado nela para reagir pela sua conta vinculada do Telegram. Selecione o emoji de novo para removê-lo ou escolha outro para substituí-lo. A conversa pode limitar quais emojis aceita.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e escolha Conversas do Telegram.
2. Escolha **Escanear um código QR com o Telegram em outro dispositivo**.
3. No celular, abra Configurações no Telegram, toque em Dispositivos, **Vincular dispositivo desktop** e escaneie o código.
4. Se sua conta tiver uma senha na nuvem, digite-a quando solicitado. Ela é enviada ao Telegram e nunca é armazenada.

No celular, o formulário começa com **Receber um código para seu número de telefone**, já que não é possível escanear um código QR na mesma tela. Ele informa para onde o Telegram enviou o código: seu app do Telegram em outro dispositivo, um SMS ou seu e-mail de login. Não recebeu o código? Toque em **Enviar o código de novo**.

No seu próprio computador, você também precisa ter seu próprio ID de app do Telegram. Crie um em [my.telegram.org](https://my.telegram.org), na seção API development tools, e preencha o App ID (api_id) e o App hash (api_hash) no formulário.

Ou execute `assistant connect telegram` em um terminal e escaneie o código exibido.

## Quando a conexão cai

- **Desconectada do Telegram**: o Telegram encerrou a sessão deste dispositivo ou você encerrou a sessão pelo celular. Toque em **Reconectar** em **Conexões**.
- **O Telegram parou de aceitar o ID do app**: o Telegram não aceita mais o ID do app usado por esta Machine. Nada é lido nem enviado até você tocar em **Reconectar** e adicionar seu próprio ID do app.

O Telegram pode limitar ou encerrar sessões iniciadas por apps como a The Machine.

## Fotos

A The Machine pede ao Telegram as fotos de perfil das pessoas no seu Graph que ainda não têm uma, no máximo 50 por dia, usando o mesmo login que lê suas conversas e apenas para pessoas em conversas que ela lê. Nada é enviado a essas pessoas. Quem oculta a foto para você continua sem foto.

## Remover

Abra **Conexões**, selecione Conversas do Telegram e toque em **Detalhes** e depois em **Desconectar**. Sua Machine encerra a própria sessão no Telegram e apaga o que armazenou do Telegram.

Ou encerre a sessão pelo celular: no Telegram, abra Configurações, toque em Dispositivos, selecione The Machine e encerre a sessão.
