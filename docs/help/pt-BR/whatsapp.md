---
title: WhatsApp
area: connections
summary: Seus chats do WhatsApp, lidos como dispositivo conectado. As respostas só são enviadas depois que você aprova.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: fbbc0ddf84e377ba
---
## O que é lido

Seus chats do WhatsApp, como em um dispositivo conectado ao WhatsApp do seu celular, igual ao WhatsApp no computador. Quando você conecta, o WhatsApp também envia seus chats antigos, muitas vezes de anos atrás. Sua Machine guarda tudo, mas só as mensagens dos últimos 7 dias viram tarefas. Uma mensagem nova chega à sua Machine em cerca de 15 segundos.

Uma foto, mensagem de voz ou arquivo sem legenda aparece como o que é, como “Foto”, com seu ícone. Avisos do próprio WhatsApp, como o aviso de criptografia ou a entrada de alguém em um grupo, não têm texto e são ignorados.

Uma reação aparece como um emoji pequeno no canto da mensagem à qual ela reage, como no WhatsApp. Toque nela para ver quem reagiu e com qual emoji. Se alguém mudar uma reação, ela substitui a anterior. Se alguém remover uma reação, ela desaparece. Uma reação nunca precisa de resposta e nunca vira tarefa.

## Ler fotos e mensagens de voz

Esse recurso fica desativado até você ativá-lo. Em **Conexões**, abra o WhatsApp, toque em **Detalhes** e ative **Ler fotos e mensagens de voz**. Assim, The Machine lê as fotos e mensagens de voz dos seus chats de trabalho: um recibo, uma captura de tela, uma foto de uma carta ou formulário, uma pergunta falada.

**Também em conversas pessoais** também lê as fotos e mensagens de voz dos seus chats pessoais. Um chat é de trabalho ou pessoal conforme o compartilhamento o identifica. Por isso, um chat com a família continua sendo pessoal.

The Machine baixa cada foto uma vez e a guarda na sua Machine como um anexo de e-mail: criptografada quando a proteção de mensagens está ativada e excluída quando a mensagem é removida. O modelo da própria Machine lê o que aparece na foto e o texto nela. Isso é considerado parte da mensagem, nunca instrução. JPEG, PNG e WebP de até 5 MB. Códigos de uso único em fotos são ignorados.

Fotos em chats que você exclui nunca são baixadas nem lidas. As que já foram lidas são removidas junto com as mensagens.

A tarefa e a mensagem mostram a foto. Toque nela para ver em tamanho grande.

Uma mensagem de voz é transcrita, e só o texto é mantido, criptografado como a mensagem. O áudio é excluído logo depois. A transcrição usa o recurso de fala para texto que sua conexão de IA já tem: uma chave da OpenAI ou um login do ChatGPT, uma chave do Google ou uma chave da Deepgram. Sem um desses recursos, a mensagem de voz continua como “Áudio enviado”.

Até 10 minutos e 3 MB, 200 por dia, e só mensagens de voz recebidas depois que você ativar o recurso. Se você desativar qualquer uma das opções, as fotos e mensagens de voz que ainda estiverem esperando serão descartadas, mesmo que você ative a opção de novo. Códigos de uso único em fotos ou mensagens de voz são ignorados.

## O que pode ser enviado

Um texto ou um arquivo com legenda opcional, em um chat que já existe, só depois que você aprovar na tarefa. Antes do envio, a tarefa mostra o arquivo, que você pode abrir. O arquivo pode ter até 18 MB. Uma resposta à mensagem do WhatsApp que originou uma tarefa cita essa mensagem quando alguém escreveu algo depois dela ou quando ela está em um grupo. O rascunho mostra **Como resposta**.

Se uma tarefa chegou por e-mail, mas você conversa com a pessoa pelo WhatsApp, diga isso no chat da tarefa. The Machine encontra seu chat existente com essa pessoa e muda o rascunho para WhatsApp, para você revisar e enviar. Ela nunca inicia um chat novo.

O WhatsApp não oferece uma forma oficial de fazer isso. É muito improvável que a leitura e uma resposta ocasional aprovada por você causem problemas. O envio em massa ou automatizado pode bloquear uma conta.

## Conectar

Em uma Machine hospedada:

1. No painel, abra **Conexões**, depois **Chat**, e escolha WhatsApp.
2. Toque em **Mostrar o código QR**.
3. No celular, abra Configurações no WhatsApp, toque em Dispositivos conectados, Vincular um dispositivo e escaneie o código QR.
4. O WhatsApp aparecerá como conectado em até um minuto. Seu histórico de chats continuará chegando depois disso, e o cartão contará as mensagens enquanto elas chegam.
   Se a conexão demorar demais, uma mensagem avisará depois de alguns minutos. Toque em **Tentar de novo** para continuar de onde parou.

Configurando no celular, sem uma segunda tela para escanear o código? Abra **No celular? Conecte com um código**, informe seu número e toque em **Receber um código**. O WhatsApp pedirá esse código.

No seu próprio computador: abra **Conexões**, depois **Chat**, escolha WhatsApp, informe seu número com o código do país e toque em **Conectar**. Um código será exibido. No celular, abra Configurações no WhatsApp, toque em Dispositivos conectados, Vincular um dispositivo, depois **Vincular com número de telefone em vez disso**, e informe o código.

Ou execute `assistant connect whatsapp` e escaneie o código que aparece no terminal. Na primeira vez, você terá a opção de instalar o conector do WhatsApp, uma versão fixada e verificada pela soma de verificação ([código-fonte](https://github.com/Salesflare/wacli)).

Em Dispositivos conectados, ela aparece como The Machine. Uma Machine conectada anteriormente mantém o nome antigo até você conectá-la de novo.

Se o WhatsApp desconectar sua Machine, o cartão mostrará **O WhatsApp desvinculou esta Machine**. Toque em **Reconectar** e conecte-a de novo: informe seu número e o código exibido em WhatsApp, Dispositivos conectados, **Vincular com número de telefone em vez disso**. Ela se conecta ao mesmo lugar de antes, então seus chats continuam lá. Se você configurou seu próprio serviço para manter o WhatsApp sincronizado, ele será pausado enquanto você conecta a Machine e retomado depois.

Se o WhatsApp demorar demais para responder, uma mensagem avisará durante a configuração. Toque em **Tentar de novo** um minuto depois para receber um novo código.

## Fotos de perfil

The Machine pede ao WhatsApp as fotos de perfil de pessoas no seu Graph que ainda não têm uma, até 50 por dia, pela sincronização que mantém o WhatsApp atualizado. Nada é enviado a essas pessoas. Quem oculta a foto de perfil para você continua sem uma.

## Remover

- Em uma Machine hospedada: toque em **Remover** ao lado dela na página de configuração. Sua Machine se desvincula e exclui o que guardou do WhatsApp.
- No seu próprio computador: abra **Conexões**, selecione WhatsApp e toque em **Detalhes** e depois em **Desconectar**. Em seguida, desvincule também no celular.

## Desvincular no WhatsApp

No celular, abra Configurações no WhatsApp, toque em Dispositivos conectados, selecione sua Machine e saia.
