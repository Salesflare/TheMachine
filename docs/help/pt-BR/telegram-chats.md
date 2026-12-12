---
title: Chats do Telegram
area: connections
summary: Seus chats do Telegram e grupos pequenos, lidos como um dispositivo conectado à sua própria conta. As respostas só são enviadas depois da sua aprovação.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, telegram_store.py, next_actions.py
translated: 08acb70bc3207c6a
---
## O que é lido

Seus chats privados e grupos de até 50 pessoas, como um dispositivo conectado à sua própria conta do Telegram, como o Telegram Desktop. Ao conectar, a The Machine lê as mensagens dos últimos 7 dias e, depois, as novas mensagens que chegam. Uma nova mensagem chega à sua Machine em cerca de 15 segundos.

Na [Caixa de entrada](inbox.md), um tique significa que o Telegram recebeu a mensagem. Dois tiques significam que alguém leu. Em um grupo, pode ser qualquer outra pessoa. O Telegram não mostra uma confirmação de entrega separada.

Ela nunca lê canais, bots, Mensagens salvas nem mensagens de serviço do próprio Telegram. Chats silenciados e arquivados também são ignorados.

Ela não altera seu status de leitura nem seu status online: nada é marcado como lido, e seu celular continua mostrando novas mensagens como novas.

Isso é separado do [Telegram](telegram.md), onde seu próprio bot envia suas tarefas.

## O que pode enviar

Uma mensagem de texto para um chat existente, somente depois que você aprovar a tarefa. As mensagens são enviadas uma por vez, com uma pausa entre elas.

Se uma tarefa chegou por e-mail, mas você conversa com a pessoa pelo Telegram, diga isso no chat da tarefa. A The Machine encontra o chat existente com essa pessoa e muda o rascunho para o Telegram, para você revisar e enviar. Ela nunca inicia um chat novo.

Passe o cursor sobre uma mensagem ou toque e segure para reagir pela sua conta do Telegram vinculada. Escolha o mesmo emoji de novo para removê-lo ou outro emoji para substituí-lo. O chat pode limitar os emojis aceitos.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e escolha os chats do Telegram.
2. Escolha **Escanear um QR code com o Telegram em outro dispositivo**.
3. No celular, abra Configurações e Dispositivos no Telegram, toque em **Conectar ao computador** e escaneie o código.
4. Se sua conta tiver uma senha na nuvem, digite-a quando solicitado. Ela será enviada ao Telegram e nunca será armazenada.

No celular, o formulário começa com **Receber um código no seu número de telefone**, já que não dá para escanear um QR code na mesma tela. Ele informa para onde o Telegram enviou o código: para o app do Telegram em outro dispositivo, por SMS ou para seu e-mail de login. Não recebeu o código? Toque em **Enviar o código de novo**.

No seu próprio computador, você também precisa de um ID de app do Telegram. Crie um em [my.telegram.org](https://my.telegram.org), na seção API development tools, e preencha os campos api_id e api_hash no formulário.

Ou execute `assistant connect telegram` em um terminal e escaneie o código exibido.

## Quando a conexão cai

- **Desconectada do Telegram**: o Telegram encerrou a sessão deste dispositivo ou você encerrou a sessão pelo celular. Toque em **Reconectar** em **Conexões**.
- **O Telegram parou de aceitar o ID do app**: o Telegram não aceita mais o ID de app usado por esta Machine. Nada é lido nem enviado até você tocar em **Reconectar** e adicionar seu próprio ID de app.

O Telegram pode limitar ou encerrar sessões de apps como a The Machine.

## Fotos

A The Machine pede ao Telegram as fotos de perfil das pessoas no seu Graph que ainda não têm uma, no máximo 50 por dia, usando o mesmo login que lê seus chats e somente para pessoas em chats que ela lê. Nada é enviado para essas pessoas. Quem oculta a foto de você continua sem foto.

## Remover

Abra **Conexões**, depois os chats do Telegram, toque em **Detalhes** e em **Desconectar**. Sua Machine encerra a sessão no Telegram e apaga o que armazenou do Telegram.

Ou encerre a sessão pelo celular: abra Configurações e Dispositivos no Telegram, toque em The Machine e encerre a sessão.
