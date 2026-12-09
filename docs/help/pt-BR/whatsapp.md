---
title: WhatsApp
area: connections
summary: Suas conversas do WhatsApp, lidas como dispositivo conectado. Respostas só depois da sua aprovação.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 246ba1dfd860d644
---
## O que ela lê

Suas conversas do WhatsApp, como dispositivo conectado ao WhatsApp do seu celular, igual ao WhatsApp no computador. Quando você conecta, o WhatsApp também envia suas conversas antigas, muitas vezes de vários anos. Sua Machine guarda tudo isso, mas só as mensagens dos últimos 7 dias viram tarefas. Uma nova mensagem chega à sua Machine em cerca de 15 segundos.

Uma foto, mensagem de voz ou arquivo sem legenda aparece como o que é, por exemplo, "Foto", com o respectivo ícone. Os avisos do próprio WhatsApp, como o aviso sobre criptografia ou sobre alguém entrando em um grupo, não têm texto e ficam de fora.

Uma reação aparece como um emoji pequeno no canto da mensagem à qual ela reage, igual no WhatsApp. Toque nela para ver quem reagiu e com qual emoji. Se alguém mudar a reação, ela substitui a anterior. Se alguém remover a reação, ela desaparece. Uma reação nunca precisa de resposta nem vira tarefa.

As chamadas aparecem na conversa em que aconteceram, igual no WhatsApp: "Chamada de voz · 19 s", "Chamada de voz perdida" em laranja ou "Chamada de voz · Sem resposta" para uma chamada que você fez. Uma chamada nunca vira tarefa, e não há botão para ligar.

## Ler fotos e mensagens de voz

Desativado até você ativar. Em **Conexões**, abra o WhatsApp, toque em **Detalhes** e ative **Ler fotos e mensagens de voz**. Então, The Machine lê as fotos e mensagens de voz nas suas conversas de trabalho: um recibo, uma captura de tela, a foto de uma carta ou formulário, uma pergunta falada.

**Também em conversas pessoais** também lê as fotos e mensagens de voz das suas conversas pessoais. Uma conversa é considerada de trabalho ou pessoal conforme as configurações de compartilhamento, então uma conversa com a família continua sendo pessoal.

The Machine baixa cada foto uma vez e a guarda na sua Machine, como um anexo de e-mail: criptografada quando a proteção de mensagens está ativada e excluída quando a mensagem é apagada. O modelo da sua Machine lê o que aparece na foto e o texto nela. Isso é considerado parte da mensagem, nunca uma instrução. JPEG, PNG e WebP de até 5 MB. Códigos de uso único em fotos ficam de fora.

Fotos em conversas que você excluiu nunca são baixadas nem lidas. As que já foram lidas são excluídas junto com as mensagens.

A tarefa e a mensagem mostram a foto. Toque nela para vê-la ampliada.

Uma mensagem de voz é transcrita, e só o texto é guardado, criptografado como a mensagem. O áudio é excluído logo depois. A transcrição usa o serviço de fala para texto que sua conexão de IA já tem: uma chave da OpenAI ou uma conta do ChatGPT, uma chave do Google ou uma chave do Deepgram. Sem um deles, a mensagem de voz continua aparecendo como "Áudio enviado".

Até 10 minutos e 3 MB, 200 por dia, e só mensagens de voz recebidas depois que você ativar o recurso. Se você desativar qualquer uma das opções, as fotos e mensagens de voz que ainda estiverem aguardando serão descartadas, mesmo que você ative a opção de novo. Códigos de uso único nelas ficam de fora.

## O que ela pode enviar

Um texto ou um arquivo com uma legenda opcional, para uma conversa que já existe, somente depois que você aprovar na tarefa. Antes do envio, a tarefa mostra o arquivo, que você pode abrir. O arquivo pode ter até 18 MB. Uma resposta à mensagem do WhatsApp que originou uma tarefa cita essa mensagem se alguém tiver falado algo depois dela ou se a conversa for em grupo. O rascunho mostra **Como resposta**.

Se uma tarefa chegou por e-mail, mas você conversa com essa pessoa pelo WhatsApp, diga isso no chat da tarefa. The Machine encontra a conversa existente com essa pessoa e muda o rascunho para WhatsApp, para você revisar e enviar. Ela nunca inicia uma nova conversa.

O WhatsApp não oferece uma forma oficial de fazer isso. Ler mensagens e enviar uma resposta ocasional que você aprovou dificilmente causará problemas. O envio em massa ou automatizado pode fazer com que uma conta seja bloqueada.

## Conectar

Em uma Machine hospedada:

1. No painel, abra **Conexões**, depois **Chat**, e escolha WhatsApp.
2. Toque em **Mostrar o código QR**.
3. No celular, abra o WhatsApp, acesse Configurações, Dispositivos conectados, Conectar um dispositivo e leia o código QR.
4. O WhatsApp aparece como conectado em até um minuto. O histórico das conversas continua sendo carregado depois disso, e o cartão mostra a contagem de mensagens durante o processo.
   Se a conexão demorar demais, uma mensagem avisará depois de alguns minutos. Toque em **Tentar de novo** para continuar de onde parou.

Configurando pelo celular, sem uma segunda tela para ler o código? Abra **No celular? Conecte com um código**, digite seu número e toque em **Receber um código**. O WhatsApp pedirá esse código.

No seu próprio computador: abra **Conexões**, depois **Chat**, escolha WhatsApp, digite seu número de telefone com o código do país e toque em **Conectar**. Um código será exibido. No celular, abra o WhatsApp, acesse Configurações, Dispositivos conectados, Conectar um dispositivo, depois **Conectar com número de telefone** e digite o código.

Ou execute `assistant connect whatsapp` e leia o código exibido no terminal. Na primeira vez, será oferecida a instalação do conector do WhatsApp, uma versão fixada e verificada pelo checksum ([código-fonte](https://github.com/Salesflare/wacli)).

Em Dispositivos conectados, ela aparece como The Machine. Uma Machine conectada antes continua com o nome antigo ali até você conectá-la de novo.

Se o WhatsApp desconectar sua Machine, o cartão mostrará **O WhatsApp desvinculou esta Machine**. Toque em **Reconectar** e conecte-a de novo: digite seu número de telefone e o código exibido no WhatsApp, em Dispositivos conectados, **Conectar com número de telefone**. Ela será conectada no mesmo lugar de antes, então suas conversas continuam lá. Se você configurou seu próprio serviço para manter o WhatsApp sincronizado, ele pausa enquanto você conecta e volta a funcionar depois.

Se o WhatsApp demorar demais para responder, a tela de configuração avisará. Toque em **Tentar de novo** um minuto depois para receber um novo código.

## Fotos de perfil

The Machine solicita ao WhatsApp as fotos de perfil das pessoas do seu Graph que não têm uma, no máximo 50 por dia, por meio da sincronização que mantém o WhatsApp atualizado. Nada é enviado a elas. Quem ocultar a foto de perfil para você continuará sem uma.

## Remover

- Em uma Machine hospedada: toque em **Remover** ao lado dela na página de configuração. Sua Machine se desvincula e exclui o que guardou do WhatsApp.
- No seu próprio computador: abra **Conexões**, selecione WhatsApp, toque em **Detalhes** e depois em **Desconectar**. Em seguida, desvincule-a também pelo celular.

## Desvincular pelo WhatsApp

No celular, abra o WhatsApp, acesse Configurações, Dispositivos conectados, toque na sua Machine e saia.
