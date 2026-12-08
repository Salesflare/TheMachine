---
title: Chats do Signal
area: connections
summary: Seus chats e grupos do Signal, lidos como em um dispositivo vinculado ao seu celular. As respostas só são enviadas depois da sua aprovação.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 394f040be6187ec4
---
## O que ela lê

Seus chats e grupos, como em um dispositivo vinculado ao seu celular, como no Signal Desktop. O Signal não envia mensagens antigas para um novo dispositivo vinculado, então ela começa a ler a partir do momento em que você faz a vinculação. Uma nova mensagem chega à sua Machine em cerca de 15 segundos.

Fotos, mensagens de voz e arquivos aparecem identificados pelo tipo ("Enviou uma foto"), sem mostrar o conteúdo. A mídia de visualização única não mantém nenhum conteúdo. Edições e exclusões acompanham o que aconteceu no seu celular, e as mensagens temporárias somem da sua Machine quando o prazo acaba.

Stories, reações, chamadas e Nota para mim são ignorados. Nada é marcado como lido.

## O que ela pode enviar

Uma mensagem de texto em um chat existente, somente depois que você aprovar a tarefa. Quando é útil, a resposta cita a mensagem à qual responde. As mensagens são enviadas uma por vez, com uma pausa entre elas.

Se uma tarefa chegou por e-mail, mas você conversa com essa pessoa pelo Signal, diga isso no chat da tarefa. A The Machine encontra o chat que você já tem com essa pessoa e muda o rascunho para o Signal, para você revisar e enviar. Ela nunca inicia um novo chat.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e escolha Chats do Signal.
2. No celular, abra o Signal, vá para Configurações, **Dispositivos vinculados**, **Vincular novo dispositivo** e leia o código.

Para ler o código, você precisa de uma segunda tela: o Signal só permite vincular um dispositivo por QR code. Outra opção é executar `assistant connect signal` em um terminal e ler o código exibido.

Sua Machine mantém as chaves do dispositivo vinculado nela mesma. Elas nunca saem dela.

## Quando a conexão é interrompida

A conexão usa o signal-cli, um cliente não oficial do Signal. Sua Machine baixa uma versão específica e verifica a soma de verificação antes de executá-la. O Signal pode deixar de aceitá-la a qualquer momento.

- **O Signal desvinculou esta Machine**: você removeu a conexão pelo celular ou o Signal encerrou a vinculação. Pressione **Reconectar** em **Conexões** e leia um novo código.
- **Atualize The Machine para o Signal**: o Signal não aceita mais o cliente do Signal usado pela sua Machine. Atualize a The Machine.

## Remover

Abra **Conexões**, escolha Chats do Signal, toque em **Detalhes** e depois em **Desconectar**. Sua Machine apaga as chaves e tudo o que guardou para o Signal. Remova também a conexão pelo celular: abra o Signal, vá para Configurações, toque em **Dispositivos vinculados**, toque em The Machine e desvincule-a.
