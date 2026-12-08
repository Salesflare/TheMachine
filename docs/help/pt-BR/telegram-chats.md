---
title: Chats do Telegram
area: connections
summary: Seus chats e grupos pequenos do Telegram, lidos como um dispositivo conectado à sua própria conta. As respostas só são enviadas depois da sua aprovação.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, telegram_store.py, next_actions.py
translated: 2ef46f47031fad61
---
## O que ela lê

Seus chats privados e grupos de até 50 pessoas, como um dispositivo conectado à sua própria conta do Telegram, assim como o Telegram Desktop. Ao conectar, ela lê as mensagens dos últimos 7 dias e, depois, as novas mensagens que chegarem. Uma mensagem nova chega à sua Machine em cerca de 15 segundos.

Ela nunca lê canais, bots, Mensagens Salvas ou mensagens de serviço do próprio Telegram. Chats silenciados e arquivados também são ignorados.

Ela não altera seus status de leitura nem online: nada é marcado como lido, e seu celular continua mostrando as mensagens novas como novas.

Isso é separado do [Telegram](telegram.md), em que seu próprio bot envia suas tarefas.

## O que ela pode enviar

Uma mensagem de texto em um chat que já existe, somente depois da sua aprovação na tarefa. As mensagens são enviadas uma de cada vez, com uma pausa entre elas.

Se uma tarefa chegou por e-mail, mas você conversa com a pessoa pelo Telegram, diga isso no chat da tarefa. A Machine encontra seu chat existente com essa pessoa e troca o rascunho para Telegram, para você revisar e enviar. Ela nunca inicia um chat novo.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e escolha Chats do Telegram.
2. Escolha **Escanear um código QR com o Telegram em outro dispositivo**.
3. No celular, abra Configurações e Dispositivos no Telegram, toque em **Conectar dispositivo desktop** e escaneie o código.
4. Se sua conta tiver uma senha na nuvem, digite-a quando solicitado. Ela é enviada ao Telegram e nunca é armazenada.

No celular, o formulário começa com **Receber um código para seu número de telefone**, já que não é possível escanear um código QR na mesma tela. Ele informa para onde o Telegram enviou o código: seu app do Telegram em outro dispositivo, um SMS ou seu e-mail de login. Não recebeu o código? Toque em **Enviar o código de novo**.

No seu próprio computador, você também precisa ter seu próprio ID de app do Telegram. Crie um em [my.telegram.org](https://my.telegram.org), na seção de ferramentas de desenvolvimento da API, e preencha api_id e api_hash no formulário.

Ou execute `assistant connect telegram` no terminal e escaneie o código exibido.

## Quando a conexão é interrompida

- **Desconectada do Telegram**: o Telegram encerrou o login deste dispositivo, ou você encerrou a sessão pelo celular. Toque em **Reconectar** em **Conexões**.
- **O Telegram parou de aceitar o ID do app**: o Telegram não aceita mais o ID do app usado pela sua Machine. Nada é lido ou enviado até você tocar em **Reconectar** e adicionar seu próprio ID de app.

O Telegram pode limitar ou encerrar logins de apps como The Machine.

## Fotos

A The Machine solicita ao Telegram as fotos de perfil das pessoas do seu Graph que não têm uma, no máximo 50 por dia, pela mesma sessão que lê seus chats e somente para pessoas em chats que ela lê. Nada é enviado a essas pessoas. Quem ocultar a foto de perfil para você continua sem uma.

## Remover

Abra **Conexões**, os chats do Telegram, **Detalhes** e toque em **Desconectar**. Sua Machine encerra a sessão no Telegram e apaga o que armazenou do Telegram.

Ou encerre a sessão pelo celular: no Telegram, abra Configurações, Dispositivos, toque em The Machine e encerre a sessão.
