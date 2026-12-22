---
title: Conversas do Telegram
area: connections
summary: Suas conversas do Telegram e pequenos grupos, acessados como um dispositivo da sua própria conta. As respostas só são enviadas depois que você aprova.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, telegram_store.py, next_actions.py
translated: f7bce3034a1358aa
---
## O que ela lê

Suas conversas privadas e grupos de até 50 pessoas, como um dispositivo conectado à sua própria conta do Telegram, como o Telegram Desktop. Quando você conecta, a Machine lê as mensagens dos últimos 7 dias e, depois, as que chegarem. Uma nova mensagem chega à sua Machine em cerca de 15 segundos.

Na [Caixa de entrada](inbox.md), uma marca de confirmação significa que o Telegram recebeu a mensagem. Duas significam que alguém leu. Em um grupo, pode ter sido qualquer outra pessoa. O Telegram não mostra uma confirmação separada de entrega.

Ela nunca lê canais, bots, Mensagens Salvas nem as mensagens de serviço do próprio Telegram. Conversas silenciadas e arquivadas também são ignoradas.

Ela não altera seu status de leitura nem seu status online: nada é marcado como lido, e seu celular continua mostrando as mensagens novas como novas.

Isso é diferente do [Telegram](telegram.md), em que seu próprio bot envia suas tarefas.

## O que ela pode enviar

Uma mensagem de texto para uma conversa que já existe, somente depois que você aprovar a tarefa. As mensagens são enviadas uma de cada vez, com uma pausa entre elas.

Se uma tarefa chegou por e-mail, mas você conversa com a pessoa pelo Telegram, diga isso no chat da tarefa. A Machine encontra a conversa que você já tem com essa pessoa e muda o rascunho para o Telegram, para você revisar e enviar. Ela nunca inicia uma conversa nova.

Passe o cursor sobre uma mensagem ou mantenha o dedo sobre ela para reagir pela sua conta conectada do Telegram. Escolha o mesmo emoji novamente para removê-lo ou escolha outro para substituí-lo. O chat pode limitar quais emojis aceita.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e escolha Conversas do Telegram.
2. Escolha **Ler um código QR com o Telegram em outro dispositivo**.
3. No celular, abra **Configurações**, **Dispositivos** e **Vincular dispositivo desktop** no Telegram e leia o código.
4. Se sua conta tiver uma senha na nuvem, digite-a quando solicitado. Ela é enviada ao Telegram e nunca fica armazenada.

No celular, o formulário destaca **Receber um código no seu número de telefone**, porque não dá para ler um código QR na mesma tela em que ele aparece. Ele informa para onde o Telegram enviou o código: seu app do Telegram em outro dispositivo, um SMS ou seu e-mail de login. Não recebeu o código? Pressione **Enviar o código de novo**.

No seu próprio computador, você também precisa ter um ID de app do Telegram. Crie um em [my.telegram.org](https://my.telegram.org), na seção API development tools, e preencha o App ID (api_id) e o App hash (api_hash) no formulário.

Ou execute `assistant connect telegram` em um terminal e leia o código que aparecer.

## Quando a conexão é interrompida

- **Desconectada do Telegram**: o Telegram encerrou a sessão deste dispositivo ou você encerrou a sessão pelo celular. Pressione **Reconectar** em **Conexões**.
- **O Telegram parou de aceitar o ID do app**: o Telegram não aceita mais o ID do app usado por esta Machine. Nada será lido nem enviado até você pressionar **Reconectar** e adicionar um ID de app seu.

O Telegram pode limitar ou encerrar sessões de apps como a The Machine.

## Fotos

A Machine pede ao Telegram as fotos de perfil das pessoas no seu Graph que não têm uma, até 50 por dia, usando o mesmo login que lê suas conversas e somente para pessoas nas conversas que ela lê. Nada é enviado a elas. Quem oculta a foto de você continua sem foto.

## Remover a conexão

Abra **Conexões**, selecione Conversas do Telegram, toque em **Detalhes** e depois em **Desconectar**. Sua Machine encerra a sessão no Telegram e apaga os dados do Telegram que armazenou.

Ou encerre a sessão pelo celular: no Telegram, abra **Configurações**, **Dispositivos**, toque em The Machine e encerre a sessão.
