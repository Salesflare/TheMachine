---
title: WhatsApp
area: connections
summary: Suas conversas do WhatsApp, lidas como em um aparelho conectado. As respostas só são enviadas depois da sua aprovação.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: fe885fc79f89424e
---
## O que a Machine lê

Suas conversas do WhatsApp, como em um aparelho conectado ao WhatsApp do seu celular, igual ao WhatsApp no computador. Quando você conecta, o WhatsApp também envia suas conversas antigas, muitas vezes de anos atrás. Sua Machine guarda tudo, mas só as mensagens dos últimos 7 dias viram tarefas.

Uma foto, mensagem de voz ou arquivo sem legenda aparece pelo que é, como "Foto", com o ícone correspondente. Avisos do próprio WhatsApp, como o aviso de criptografia ou a entrada de alguém em um grupo, não têm texto e são ignorados.

## Ler fotos e mensagens de voz

Esse recurso fica desativado até você ativá-lo. Em **Conexões**, abra o WhatsApp, toque em **Detalhes** e ative **Ler fotos e mensagens de voz**. A Machine vai ler as fotos e mensagens de voz das suas conversas de trabalho: um recibo, uma captura de tela, uma foto de uma carta ou formulário, uma pergunta falada.

**Também em conversas pessoais** também lê as fotos e mensagens de voz das suas conversas pessoais. Uma conversa é considerada de trabalho ou pessoal da mesma forma que no compartilhamento. Por isso, uma conversa com a família continua sendo pessoal.

A Machine baixa cada foto uma vez e a guarda na sua Machine como um anexo de e-mail: criptografada quando a proteção de mensagens está ativada e excluída quando a mensagem é removida. O modelo da própria Machine lê o que aparece na foto e o texto nela. Isso é considerado parte da mensagem, nunca uma instrução. JPEG, PNG e WebP de até 5 MB. Códigos de uso único em fotos são ignorados.

A tarefa e a mensagem mostram a foto. Toque nela para vê-la ampliada.

Uma mensagem de voz é transcrita, e só o texto é guardado, criptografado como a mensagem. O áudio é excluído logo em seguida. A transcrição usa o serviço de fala para texto que sua conexão de IA já tem: uma chave da OpenAI ou um login do ChatGPT, uma chave do Google ou uma chave da Deepgram. Sem um deles, a mensagem de voz continua aparecendo como "Áudio enviado".

O limite é de 10 minutos e 3 MB, até 200 por dia, e apenas para mensagens de voz recebidas depois que você ativar o recurso. Se você desativar qualquer uma das opções, as fotos e mensagens de voz que ainda estiverem aguardando serão descartadas, mesmo que você ative a opção de novo. Códigos de uso único em mensagens de voz são ignorados.

## O que a Machine pode enviar

Uma mensagem de texto ou um arquivo com legenda opcional para uma conversa existente, somente depois que você aprovar a tarefa. Antes do envio, a tarefa mostra o arquivo e você pode abri-lo. O limite de tamanho do arquivo é 18 MB. Uma resposta à mensagem do WhatsApp que gerou a tarefa cita essa mensagem quando houve outras mensagens depois dela ou quando ela foi enviada em um grupo. O rascunho mostra **Como resposta**.

Se uma tarefa chegou por e-mail, mas você conversa com a pessoa pelo WhatsApp, avise no chat da tarefa. A Machine encontra sua conversa existente com essa pessoa e muda o rascunho para WhatsApp, para você revisar e enviar. Ela nunca inicia uma conversa nova.

O WhatsApp não oferece uma forma oficial de fazer isso. É muito improvável que a leitura e respostas ocasionais aprovadas por você causem problemas. O envio em massa ou automatizado pode bloquear uma conta.

## Conectar

Em uma Machine hospedada:

1. No painel, abra **Conexões**, depois **Chat**, e escolha WhatsApp.
2. Toque em **Mostrar o código QR**.
3. No celular, abra o WhatsApp, vá para Configurações, Aparelhos conectados, Conectar um aparelho e escaneie o código QR.
4. O WhatsApp aparecerá como conectado em até um minuto. Depois disso, o histórico das conversas continuará sendo carregado, e o cartão mostrará o número de mensagens enquanto isso acontece.
   Se a conexão demorar demais, uma mensagem será exibida depois de alguns minutos. Toque em **Tentar de novo** para continuar de onde parou.

Está configurando pelo celular, sem uma segunda tela para escanear o código? Abra **No celular? Conecte com um código**, digite seu número e toque em **Receber um código**. O WhatsApp pedirá esse código.

No seu próprio computador: abra **Conexões**, depois **Chat**, escolha WhatsApp, digite seu número de telefone com o código do país e toque em **Conectar**. Um código será exibido. No celular, abra o WhatsApp, vá para Configurações, Aparelhos conectados, Conectar um aparelho, depois **Conectar com número de telefone**, e digite o código.

Ou execute `assistant connect whatsapp` e escaneie o código exibido no terminal. Na primeira vez, a Machine oferece instalar o conector do WhatsApp, uma versão fixada e verificada com base no checksum ([código-fonte](https://github.com/Salesflare/wacli)).

Em Aparelhos conectados, ela aparece como The Machine. Uma Machine conectada anteriormente mantém o nome antigo até você conectá-la de novo.

Se o WhatsApp desconectar sua Machine, o cartão mostrará **O WhatsApp desvinculou esta Machine**. Toque em **Reconectar** e conecte-a de novo: digite seu número de telefone e o código que aparece no WhatsApp, em Aparelhos conectados, **Conectar com número de telefone**. Ela será conectada no mesmo lugar de antes, e suas conversas serão mantidas. Se você configurou seu próprio serviço para manter o WhatsApp sincronizado, ele será pausado enquanto você conecta e reiniciado depois.

Se o WhatsApp demorar para responder, uma mensagem será exibida durante a configuração. Toque em **Tentar de novo** um minuto depois para receber um novo código.

## Fotos de perfil

A Machine pede ao WhatsApp as fotos de perfil das pessoas no seu Graph que ainda não têm uma, até 50 por dia, por meio da sincronização que mantém o WhatsApp atualizado. Nada é enviado a essas pessoas. Quem oculta a foto de perfil de você continua sem uma.

## Remover

- Em uma Machine hospedada: toque em **Remover** ao lado dela na página de configuração. Sua Machine se desvincula e exclui o que guardou do WhatsApp.
- No seu próprio computador: abra **Conexões**, escolha WhatsApp, toque em **Detalhes** e depois em **Desconectar**. Em seguida, desvincule a Machine também no celular.

## Desvincular no WhatsApp

No celular, abra o WhatsApp, vá para Configurações, Aparelhos conectados, toque na sua Machine e saia.
