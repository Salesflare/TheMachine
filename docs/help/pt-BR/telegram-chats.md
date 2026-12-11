---
title: Conversas do Telegram
area: connections
summary: Suas conversas e grupos pequenos do Telegram, lidos como um dispositivo da sua própria conta. As respostas só são enviadas depois que você aprova.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, telegram_store.py, next_actions.py
translated: 474076162fdfb5b2
---
## O que ela lê

Suas conversas privadas e grupos de até 50 pessoas, como um dispositivo conectado à sua própria conta do Telegram, assim como o Telegram Desktop. Quando você conecta, ela lê as mensagens dos últimos 7 dias e, depois, as que chegam. Uma mensagem nova chega à sua Machine em cerca de 15 segundos.

Na [Caixa de entrada](inbox.md), um tique significa que o Telegram recebeu a mensagem. Dois significam que alguém leu. Em um grupo, essa pessoa pode ser qualquer outro membro. O Telegram não mostra um tique separado de entrega.

Ela nunca lê canais, bots, Mensagens salvas nem mensagens de serviço do próprio Telegram. Conversas silenciadas e arquivadas também são ignoradas.

Ela não altera seu status de leitura nem seu status online: nada é marcado como lido, e seu celular continua mostrando as mensagens novas como novas.

Isso é separado do [Telegram](telegram.md), em que seu próprio bot envia suas tarefas.

## O que ela pode enviar

Uma mensagem de texto em uma conversa que já existe, somente depois que você aprovar a tarefa. As mensagens são enviadas uma de cada vez, com uma pausa entre elas.

Se uma tarefa chegou por e-mail, mas você conversa com essa pessoa pelo Telegram, diga isso no chat da tarefa. A Machine encontra a conversa que você já tem com essa pessoa e muda o rascunho para o Telegram, para você revisar e enviar. Ela nunca inicia uma conversa nova.

## Conectar

1. No painel, abra **Conexões**, depois **Chat** e escolha as conversas do Telegram.
2. Escolha **Ler um código QR com o Telegram em outro dispositivo**.
3. No celular, abra Configurações e Dispositivos no Telegram, toque em **Vincular dispositivo desktop** e leia o código.
4. Se sua conta tiver uma senha na nuvem, digite-a quando solicitado. Ela é enviada ao Telegram e nunca fica armazenada.

No celular, o formulário destaca primeiro **Receber um código no seu número de telefone**, já que não é possível ler um código QR na mesma tela. Ele informa para onde o Telegram enviou o código: para o app do Telegram em outro dispositivo, por SMS ou para seu e-mail de login. Não recebeu o código? Toque em **Enviar o código de novo**.

No seu próprio computador, você também precisa de um ID de app do Telegram seu. Crie um em [my.telegram.org](https://my.telegram.org), na seção de ferramentas de desenvolvimento de API, e preencha api_id e api_hash no formulário.

Ou execute `assistant connect telegram` em um terminal e leia o código que aparecer.

## Quando a conexão é interrompida

- **Desconectada do Telegram**: o Telegram encerrou o login deste dispositivo ou você saiu da conta pelo celular. Toque em **Reconectar** em **Conexões**.
- **O Telegram parou de aceitar o ID do app**: o Telegram não aceita mais o ID de app usado por esta Machine. Nada será lido ou enviado até você tocar em **Reconectar** e adicionar um ID de app seu.

O Telegram pode limitar ou encerrar logins de apps como The Machine.

## Fotos

A The Machine pede ao Telegram as fotos de perfil de pessoas do seu Graph que não têm uma, no máximo 50 por dia, usando o mesmo login que lê suas conversas e somente para pessoas em conversas que ela lê. Nada é enviado a essas pessoas. Quem oculta a foto de você continua sem uma.

## Remover

Abra **Conexões**, selecione as conversas do Telegram e toque em **Detalhes** e depois em **Desconectar**. Sua Machine encerra a sessão no Telegram e apaga o que guardou do Telegram.

Ou encerre a sessão pelo celular: no Telegram, abra Configurações, Dispositivos, toque em The Machine e encerre a sessão.
