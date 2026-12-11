---
title: Conversas do Signal
area: connections
summary: Suas conversas e grupos do Signal, lidos como um dispositivo vinculado ao seu celular. As respostas só são enviadas depois da sua aprovação.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 608a541188a59407
---
## O que ela lê

Suas conversas e grupos, como um dispositivo vinculado ao seu celular, assim como no Signal Desktop. O Signal não envia mensagens antigas para um novo dispositivo vinculado, então sua Machine começa a ler a partir do momento em que você a vincula. Uma nova mensagem chega à sua Machine em cerca de 15 segundos.

Na [Caixa de entrada](inbox.md), um tique circulado significa que a mensagem foi enviada, dois significam que foi entregue e dois tiques preenchidos significam que foi lida. Em um grupo, esses avisos podem vir de apenas uma pessoa. O Signal só compartilha confirmações de leitura quando as duas pessoas ativaram esse recurso.

Fotos, mensagens de voz e arquivos aparecem como são ("Enviou uma foto"), sem mostrar o conteúdo. Mídias de visualização única não têm conteúdo algum. Edições e exclusões refletem o que aconteceu no seu celular, e as mensagens temporárias desaparecem da sua Machine quando o prazo termina.

Stories, reações, chamadas e Note to Self são ignorados. Nada é marcado como lido.

## O que ela pode enviar

Uma mensagem de texto em uma conversa existente, somente depois que você aprovar a tarefa. Quando ajuda, a resposta cita a mensagem à qual responde. As mensagens são enviadas uma de cada vez, com uma pausa entre elas.

Se uma tarefa chegou por e-mail, mas você conversa com essa pessoa pelo Signal, diga isso no chat da tarefa. A Machine encontra a conversa existente com essa pessoa e muda o rascunho para Signal, para você revisar e enviar. Ela nunca inicia uma conversa nova.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e escolha Conversas do Signal.
2. No celular, abra Configurações no Signal, toque em **Dispositivos vinculados**, depois em **Vincular novo dispositivo** e leia o código.

Para ler o código, você precisa de uma segunda tela: o Signal só vincula um dispositivo por QR code. Outra opção é executar `assistant connect signal` em um terminal e ler o código exibido.

Sua Machine mantém as chaves do dispositivo vinculado nela mesma. Elas nunca saem da sua Machine.

## Quando a conexão é interrompida

A integração usa o signal-cli, um cliente não oficial do Signal. Sua Machine baixa uma versão específica e confere a soma de verificação antes de executá-la. O Signal pode deixar de aceitá-la a qualquer momento.

- **O Signal desvinculou esta Machine**: você a removeu no celular ou o Signal encerrou o vínculo. Toque em **Reconectar** em **Conexões** e leia um novo código.
- **Atualize The Machine para o Signal**: o Signal não aceita mais o cliente do Signal usado por esta Machine. Atualize The Machine.

## Remover

Em **Conexões**, abra Conversas do Signal, toque em **Detalhes** e depois em **Desconectar**. Sua Machine apaga as chaves e tudo o que guardou para o Signal. Remova também o dispositivo no celular: abra Signal, Configurações, **Dispositivos vinculados**, toque em The Machine e desvincule-a.
