---
title: Chats do Signal
area: connections
summary: Seus chats e grupos do Signal, lidos como um dispositivo vinculado ao seu celular. As respostas só são enviadas depois da sua aprovação.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 6906f86b0c6fbbfd
---
## O que ela lê

Seus chats e grupos, como um dispositivo vinculado ao seu celular, assim como no Signal Desktop. O Signal não envia mensagens antigas para um novo dispositivo vinculado, então ela começa a ler a partir do momento em que você faz a conexão. Uma nova mensagem chega à sua Machine em cerca de 15 segundos.

Na [Caixa de entrada](inbox.md), marcas de verificação circuladas aparecem ao lado do horário das mensagens que você envia. Uma significa que foi enviada, duas significam que foi entregue e duas marcas preenchidas significam que foi lida. Em um grupo, essas confirmações podem vir de apenas um membro. O Signal só compartilha confirmações de leitura quando as duas pessoas ativaram esse recurso.

Fotos, mensagens de voz e arquivos aparecem identificados pelo tipo ("Enviou uma foto"), sem mostrar o conteúdo. Mídias de visualização única não deixam nenhum conteúdo. Edições e exclusões refletem o que aconteceu no seu celular, e mensagens temporárias desaparecem da sua Machine quando o prazo termina.

Stories, reações, chamadas e Note to Self são ignorados. Nada é marcado como lido.

## O que ela pode enviar

Envie uma mensagem de texto em um chat existente. Quando você digita na conversa, a mensagem é enviada sem citação. Um rascunho de tarefa cita a mensagem original somente se outra pessoa tiver escrito no mesmo chat desde então. As mensagens são enviadas uma de cada vez, com uma pausa entre elas.

Se uma tarefa chegou por e-mail, mas você conversa com essa pessoa pelo Signal, diga isso no chat da tarefa. A The Machine encontra o chat existente com essa pessoa e muda o rascunho para o Signal, para você revisar e enviar. Ela nunca inicia um chat novo.

## Conectar

1. No painel, abra **Conexões**, depois **Chat**, e escolha Chats do Signal.
2. No celular, abra o Signal, acesse Configurações, **Dispositivos vinculados**, **Vincular novo dispositivo** e leia o código.

Para ler o código, você precisa de uma segunda tela: o Signal só permite vincular um dispositivo por QR code. Outra opção é executar `assistant connect signal` em um terminal e ler o código exibido.

Sua Machine mantém as chaves do dispositivo vinculado nela mesma. Elas nunca saem dela.

## Quando a conexão é interrompida

Esse recurso usa o signal-cli, um cliente não oficial do Signal. Sua Machine baixa uma versão específica e verifica o checksum antes de executá-la. O Signal pode deixar de aceitá-la a qualquer momento.

- **O Signal desvinculou esta Machine**: você removeu o dispositivo pelo celular ou o Signal encerrou a conexão. Pressione **Reconectar** em **Conexões** e leia um novo código.
- **Atualize The Machine para o Signal**: o Signal não aceita mais o cliente do Signal desta Machine. Atualize The Machine.

## Remover

Em **Conexões**, abra Chats do Signal, depois **Detalhes** e **Desconectar**. Sua Machine apaga as chaves e tudo que armazenou do Signal. Remova também o dispositivo pelo celular: Signal, Configurações, **Dispositivos vinculados**, toque em The Machine e desvincule-a.
