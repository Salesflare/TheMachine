---
title: WhatsApp
area: connections
summary: Suas conversas do WhatsApp, lidas como dispositivo conectado. As respostas só são enviadas depois da sua aprovação.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: bf29edf282ea292c
---
## O que é lido

Suas conversas do WhatsApp, como em um dispositivo conectado ao WhatsApp do seu celular, igual ao WhatsApp no computador. Quando você conecta, o WhatsApp também envia suas conversas antigas, muitas vezes de vários anos. Sua Machine guarda tudo, mas só as mensagens dos últimos 7 dias viram tarefas. Uma nova mensagem chega à sua Machine em cerca de 15 segundos.

Uma foto, mensagem de voz ou arquivo sem legenda aparece identificado, por exemplo como "Foto", com o ícone correspondente. Avisos do próprio WhatsApp, como o aviso de criptografia ou a entrada de alguém em um grupo, não têm texto e são ignorados.

## Ler fotos e mensagens de voz

Esse recurso fica desativado até você ativá-lo. Em **Conexões**, abra o WhatsApp, toque em **Detalhes** e ative **Ler fotos e mensagens de voz**. A Machine passa a ler fotos e mensagens de voz nas conversas de trabalho: um recibo, uma captura de tela, a foto de uma carta ou formulário, uma pergunta falada.

**Também em conversas pessoais** também permite ler as mensagens das suas conversas pessoais. Uma conversa é considerada de trabalho ou pessoal conforme as configurações de compartilhamento. Assim, uma conversa com a família continua sendo pessoal.

A Machine baixa cada foto uma única vez e a mantém na sua Machine como um anexo de e-mail: criptografada quando a proteção de mensagens está ativada e excluída quando a mensagem é removida. O modelo da Machine lê o que aparece na foto e o texto nela. Isso conta como parte da mensagem, nunca como instrução. JPEG, PNG e WebP de até 5 MB. Códigos de uso único em fotos são ignorados.

Fotos de conversas que você exclui nunca são baixadas nem lidas. As que já foram lidas são removidas junto com as mensagens.

A tarefa e a mensagem mostram a foto. Toque nela para ver em tamanho grande.

Uma mensagem de voz é transcrita, e só o texto é mantido, criptografado como a mensagem. O áudio é excluído logo em seguida. A transcrição usa o serviço de fala para texto que sua conexão de IA já tem: uma chave da OpenAI ou uma conta do ChatGPT, uma chave do Google ou uma chave do Deepgram. Sem um desses serviços, a mensagem de voz continua aparecendo como "Áudio enviado".

O limite é de 10 minutos e 3 MB, com até 200 por dia. Só são processadas mensagens de voz recebidas depois que você ativa o recurso. Se você desativar qualquer uma das opções, as fotos e mensagens de voz que ainda estiverem aguardando serão descartadas, mesmo que você ative a opção novamente. Códigos de uso único em mensagens de voz são ignorados.

## O que pode ser enviado

Uma mensagem de texto ou um arquivo com legenda opcional, em uma conversa existente, somente depois que você aprovar na tarefa. Antes do envio, a tarefa mostra o arquivo e você pode abri-lo. O limite de tamanho do arquivo é 18 MB. Uma resposta à mensagem do WhatsApp que originou uma tarefa cita essa mensagem quando há uma resposta posterior ou quando a conversa é em grupo. O rascunho indica **Como resposta**.

Se uma tarefa chegou por e-mail, mas você conversa com a pessoa pelo WhatsApp, diga isso no chat da tarefa. A Machine encontra a conversa existente com a pessoa e muda o rascunho para WhatsApp, para você revisar e enviar. Ela nunca inicia uma conversa nova.

O WhatsApp não oferece uma forma oficial de fazer isso. É muito improvável que a leitura e o envio ocasional de uma resposta aprovada por você causem problemas. O envio em massa ou automatizado pode bloquear uma conta.

## Conectar

Em uma Machine hospedada:

1. No painel, abra **Conexões**, depois **Chat**, e escolha WhatsApp.
2. Clique em **Mostrar o código QR**.
3. No celular, abra Configurações, Dispositivos conectados e Conectar um dispositivo no WhatsApp. Depois, escaneie o código QR.
4. O WhatsApp aparecerá como conectado em até um minuto. Depois disso, o histórico das conversas continuará chegando, e o cartão mostrará a contagem de mensagens recebidas.
   Se a conexão demorar demais, uma mensagem avisará depois de alguns minutos. Clique em **Tentar de novo** para continuar de onde parou.

Está configurando pelo celular e não tem uma segunda tela para escanear o código? Abra **No celular? Conecte com um código**, informe seu número e toque em **Receber um código**. O WhatsApp pedirá esse código.

No seu próprio computador: abra **Conexões**, depois **Chat**, escolha WhatsApp, informe seu número de celular com o código do país e clique em **Conectar**. Um código será exibido. No celular, abra Configurações, Dispositivos conectados e Conectar um dispositivo no WhatsApp. Depois, toque em **Conectar com número de telefone** e informe o código.

Ou execute `assistant connect whatsapp` e escaneie o código exibido no terminal. Na primeira vez, será oferecida a instalação do conector do WhatsApp, uma versão fixada cuja soma de verificação foi conferida ([código-fonte](https://github.com/Salesflare/wacli)).

Em Dispositivos conectados, ela aparece como The Machine. Uma Machine conectada anteriormente mantém o nome antigo até você conectá-la de novo.

Se o WhatsApp desconectar sua Machine, o cartão mostrará **O WhatsApp desvinculou esta Machine**. Clique em **Reconectar** e vincule-a novamente: informe seu número de telefone e, em seguida, o código exibido em Dispositivos conectados no WhatsApp, em **Conectar com número de telefone**. Ela será conectada ao mesmo lugar de antes, então suas conversas continuarão lá. Se você configurou seu próprio serviço para manter o WhatsApp sincronizado, ele será pausado durante a conexão e retomado depois.

Se o WhatsApp demorar demais para responder, uma mensagem será exibida durante a configuração. Clique em **Tentar de novo** um minuto depois para receber um novo código.

## Fotos de perfil

A Machine solicita ao WhatsApp as fotos de perfil das pessoas no seu Graph que ainda não têm uma, no máximo 50 por dia, por meio da sincronização que mantém o WhatsApp atualizado. Nada é enviado a essas pessoas. Quem oculta a foto de perfil de você continua sem uma foto.

## Remover

- Em uma Machine hospedada: clique em **Remover** ao lado dela na página de configuração. Sua Machine se desvincula e exclui tudo o que guardou do WhatsApp.
- No seu próprio computador: abra **Conexões**, escolha WhatsApp, toque em **Detalhes** e depois em **Desconectar**. Depois, desvincule-a também no celular.

## Desvincular no WhatsApp

No celular, abra Configurações e Dispositivos conectados no WhatsApp, toque na sua Machine e saia.
