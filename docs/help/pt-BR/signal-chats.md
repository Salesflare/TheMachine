---
title: Conversas do Signal
area: connections
summary: Suas conversas e grupos do Signal, lidos como um dispositivo vinculado ao seu telefone. As respostas só são enviadas depois da sua aprovação.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: eaba119bc76f2a75
---
## O que ela lê

Suas conversas e grupos, como um dispositivo vinculado ao seu telefone, assim como no Signal Desktop. O Signal não envia mensagens antigas para um novo dispositivo vinculado, então ela começa a ler a partir do momento em que você faz a vinculação. Uma nova mensagem chega à sua Machine em cerca de 15 segundos.

Na [Caixa de entrada](inbox.md), marcas de verificação circuladas aparecem ao lado do horário das mensagens que você envia. Uma significa que foi enviada, duas significam que foi entregue e duas marcas preenchidas significam que foi lida. Em um grupo, essas confirmações podem vir de apenas uma pessoa. O Signal só compartilha confirmações de leitura quando as duas pessoas ativam esse recurso.

Fotos, mensagens de voz e arquivos aparecem identificados como são ("Enviou uma foto"), sem mostrar o conteúdo. A mídia de visualização única não mantém nenhum conteúdo. As edições e exclusões refletem o que aconteceu no seu telefone, e as mensagens temporárias desaparecem da sua Machine quando o tempo definido acaba.

Uma pessoa marcada em um grupo aparece como "@" e o nome dela, ou o número, quando o chat não tem um nome para ela.

Stories, chamadas e Note to Self são ignorados. Nada é marcado como lido.

## O que ela pode enviar

Envie um texto para um chat existente. Quando você digita na conversa, sua mensagem é enviada sem citação. Um rascunho de tarefa inclui uma citação da mensagem original apenas se outra pessoa tiver escrito no mesmo chat desde então. As mensagens são enviadas uma de cada vez, com uma pausa entre elas.

Se uma tarefa chegou por e-mail, mas você conversa com a pessoa pelo Signal, avise no chat da tarefa. The Machine encontra o chat existente com essa pessoa e muda o rascunho para o Signal, para você revisar e enviar. Ela nunca inicia um chat novo.

As reações aparecem na mensagem. Passe o cursor sobre ela ou toque e segure para reagir pela sua conta vinculada do Signal. Escolha o mesmo emoji novamente para removê-lo ou escolha outro para substituí-lo.

## Conecte o Signal

1. No painel, abra **Conexões**, depois **Chat**, e escolha as conversas do Signal.
2. No seu telefone, abra o Signal, Configurações, **Dispositivos vinculados**, **Vincular novo dispositivo** e escaneie o código.

Para escanear, você precisa de uma segunda tela: o Signal só vincula um dispositivo por código QR. Outra opção é executar `assistant connect signal` em um terminal e escanear o código exibido.

Sua Machine mantém as chaves do dispositivo vinculado nela mesma. Elas nunca saem dela.

## Quando a conexão é interrompida

Ela usa o signal-cli, um cliente não oficial do Signal. Sua Machine baixa uma versão fixada e verifica a soma de verificação antes de executá-la. O Signal pode parar de aceitá-lo a qualquer momento.

- **O Signal desvinculou esta Machine**: você removeu a conexão no seu telefone ou o Signal encerrou a vinculação. Pressione **Reconectar** em **Conexões** e escaneie um novo código.
- **Atualize The Machine para o Signal**: o Signal não aceita mais o cliente do Signal desta Machine. Atualize The Machine.

## Remova o Signal

Em **Conexões**, abra as conversas do Signal, toque em **Detalhes** e depois em **Desconectar**. Sua Machine apaga as chaves e os dados que manteve para o Signal. Depois, remova a conexão também no seu telefone: abra o Signal, Configurações, **Dispositivos vinculados**, toque em The Machine e desvincule-a.
