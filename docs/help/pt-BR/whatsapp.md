---
title: WhatsApp
area: connections
summary: Suas conversas do WhatsApp, lidas como em um dispositivo conectado. As respostas só são enviadas depois da sua aprovação.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: ea1b918ba5a97a62
---
## O que ela lê

Suas conversas do WhatsApp, como em um dispositivo conectado ao WhatsApp do seu celular, igual ao WhatsApp no computador. Quando você conecta, o WhatsApp também envia suas conversas antigas, muitas vezes de vários anos. Sua Machine guarda tudo, mas só as mensagens dos últimos 7 dias viram tarefas.

Uma foto, mensagem de voz ou arquivo sem legenda aparece identificado, como “Foto”, com o respectivo ícone. Avisos do próprio WhatsApp, como o aviso de criptografia ou a entrada de alguém em um grupo, não têm texto e são ignorados.

## Ler fotos e mensagens de voz

Esse recurso fica desativado até você ativá-lo. Em **Conexões**, abra o WhatsApp, toque em **Detalhes** e ative **Ler fotos e mensagens de voz**. A The Machine vai ler as fotos e mensagens de voz das suas conversas de trabalho: um recibo, uma captura de tela, a foto de uma carta ou formulário, uma pergunta falada.

**Também em conversas pessoais** também lê as fotos e mensagens de voz das suas conversas pessoais. Uma conversa é de trabalho ou pessoal conforme aparece no compartilhamento. Por isso, uma conversa com a família continua sendo pessoal.

A The Machine baixa cada foto uma vez e a guarda na sua Machine como um anexo de e-mail: criptografada quando a proteção de mensagens está ativada e excluída quando a mensagem é removida. O modelo da própria Machine lê o conteúdo da foto e o texto nela. Isso é considerado parte da mensagem, nunca uma instrução. São aceitos arquivos JPEG, PNG e WebP de até 5 MB. Códigos de uso único em fotos são ignorados.

Fotos em conversas que você excluir nunca são baixadas nem lidas. As que já foram lidas são removidas junto com as mensagens.

A tarefa e a mensagem mostram a foto. Toque nela para vê-la ampliada.

Uma mensagem de voz é transcrita, e só o texto é guardado, criptografado como a mensagem. O áudio é excluído logo depois. A transcrição usa o serviço de fala para texto que sua conexão de IA já oferece: uma chave da OpenAI ou uma conta do ChatGPT, uma chave do Google ou uma chave do Deepgram. Sem um desses serviços, a mensagem de voz continua aparecendo como “Áudio enviado”.

O limite é de 10 minutos e 3 MB, com até 200 por dia. Só são processadas mensagens de voz que chegam depois que você ativa o recurso. Se você desativar qualquer uma das opções, as fotos e mensagens de voz que ainda estiverem aguardando são descartadas, mesmo que você ative a opção de novo. Códigos de uso único nelas são ignorados.

## O que ela pode enviar

Uma mensagem de texto ou um arquivo com legenda opcional, em uma conversa existente, só depois que você aprovar na tarefa. Antes do envio, a tarefa mostra o arquivo, que você pode abrir. O arquivo pode ter até 18 MB. Uma resposta à mensagem do WhatsApp que originou uma tarefa cita essa mensagem se alguém falou mais depois dela ou se ela está em um grupo. O rascunho indica **Como resposta**.

Se uma tarefa chegou por e-mail, mas você conversa com a pessoa pelo WhatsApp, avise no chat da tarefa. A The Machine encontra a conversa existente e muda o rascunho para WhatsApp, para você revisar e enviar. Ela nunca inicia uma conversa nova.

O WhatsApp não oferece uma forma oficial de fazer isso. É muito improvável que a leitura e uma resposta ocasional aprovada por você causem problemas. O envio em massa ou automatizado pode levar ao bloqueio da conta.

## Conectar

Em uma Machine hospedada:

1. No painel, abra **Conexões**, depois **Chat**, e escolha WhatsApp.
2. Toque em **Mostrar o código QR**.
3. No celular, abra o WhatsApp, vá até Configurações, Dispositivos conectados, Conectar aparelho e escaneie o código QR.
4. O WhatsApp aparecerá como conectado em até um minuto. Depois disso, o histórico das conversas continuará sendo carregado, e o cartão mostrará quantas mensagens ainda estão chegando.
   Se a conexão demorar demais, uma mensagem avisará depois de alguns minutos. Toque em **Tentar de novo** para continuar de onde parou.

Está configurando pelo celular, sem uma segunda tela para escanear o código? Abra **No celular? Conecte com um código**, digite seu número e toque em **Receber um código**. O WhatsApp vai pedir esse código.

No seu próprio computador: abra **Conexões**, depois **Chat**, escolha WhatsApp, digite seu número de celular com o código do país e toque em **Conectar**. Um código será exibido. No celular, abra o WhatsApp, vá até Configurações, Dispositivos conectados, Conectar aparelho, toque em **Conectar com número de telefone** e digite o código.

Ou execute `assistant connect whatsapp` e escaneie o código que aparece no terminal. Na primeira vez, será oferecida a instalação do conector do WhatsApp, uma versão fixada e verificada pelo checksum ([código-fonte](https://github.com/Salesflare/wacli)).

Em Dispositivos conectados, ela aparece como The Machine. Uma Machine conectada anteriormente continua com o nome antigo até você conectá-la de novo.

Se o WhatsApp desconectar sua Machine, o cartão mostrará **O WhatsApp desvinculou esta Machine**. Toque em **Reconectar** e conecte-a de novo: digite seu número de celular e depois o código exibido no WhatsApp, em Dispositivos conectados, **Conectar com número de telefone**. Ela será conectada no mesmo lugar de antes, então suas conversas serão mantidas. Se você configurou seu próprio serviço para manter o WhatsApp sincronizado, ele será pausado durante a conexão e voltará a funcionar depois.

Se o WhatsApp demorar demais para responder, uma mensagem avisará durante a configuração. Toque em **Tentar de novo** um minuto depois para receber um novo código.

## Fotos de perfil

A The Machine solicita ao WhatsApp as fotos de perfil das pessoas no seu Graph que ainda não têm uma, até 50 por dia, pela sincronização que mantém o WhatsApp atualizado. Nada é enviado a essas pessoas. Quem oculta a foto de perfil de você continua sem uma.

## Remover

- Em uma Machine hospedada: toque em **Remover** ao lado dela na página de configuração. Sua Machine se desvincula e exclui o que guardou do WhatsApp.
- No seu próprio computador: abra **Conexões**, depois WhatsApp e **Detalhes**, e toque em **Desconectar**. Depois, desvincule-a também no celular.

## Desvincular no WhatsApp

No celular, abra o WhatsApp, vá até Configurações, Dispositivos conectados, toque na sua Machine e saia.
