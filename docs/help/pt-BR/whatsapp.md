---
title: WhatsApp
area: connections
summary: Suas conversas do WhatsApp, lidas como dispositivo conectado. As respostas só são enviadas depois da sua aprovação.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 91091da39132d38c
---
## O que é lido

Suas conversas do WhatsApp, como dispositivo conectado ao WhatsApp do seu celular, assim como o WhatsApp no computador. Quando você conecta, o WhatsApp também envia suas conversas antigas, muitas vezes de anos atrás. Sua Machine guarda tudo, mas só as mensagens dos últimos 7 dias viram tarefas. Uma nova mensagem chega à sua Machine em cerca de 15 segundos.

Uma foto, mensagem de voz ou arquivo sem legenda aparece como o que é, por exemplo, "Foto", com o respectivo ícone. Avisos do próprio WhatsApp, como o aviso sobre criptografia ou a entrada de alguém em um grupo, não têm texto e são ignorados.

Uma reação aparece como um emoji pequeno no canto da mensagem, como no WhatsApp. Toque nela para ver quem reagiu e com qual emoji. Se uma reação mudar, ela substitui a anterior. Se for removida, desaparece. Uma reação nunca precisa de resposta e nunca vira uma tarefa.

Na Caixa de entrada e na janela de resposta, confira o status ao lado do horário das suas mensagens. Um tique cinza significa que foi enviada, dois tiques cinza significam que foi entregue e dois tiques azuis significam que foi lida.

Em um grupo, os tiques ficam azuis quando todas as pessoas com confirmação de leitura conhecida leram a mensagem. Sem confirmação de leitura, os tiques continuam cinza. Abrir a conversa aqui não envia uma confirmação de leitura.

As chamadas aparecem na conversa em que aconteceram, como no WhatsApp: "Chamada de voz · 19 s", "Chamada de voz perdida" em laranja ou "Chamada de voz · Sem resposta" para uma chamada que você fez. Uma chamada nunca vira uma tarefa, e não há botão para ligar.

## Ler fotos e mensagens de voz

Esse recurso fica desativado até você ativá-lo. Em **Conexões**, abra o WhatsApp, toque em **Detalhes** e ative **Ler fotos e mensagens de voz**. Assim, a The Machine lê as fotos e mensagens de voz das suas conversas de trabalho: um recibo, uma captura de tela, a foto de uma carta ou formulário, uma pergunta falada.

**Também em conversas pessoais** também lê as fotos e mensagens de voz das suas conversas pessoais. Uma conversa é considerada de trabalho ou pessoal conforme as configurações de compartilhamento. Por isso, uma conversa com a família continua sendo pessoal.

A The Machine baixa cada foto uma vez e a mantém na sua Machine, como um anexo de e-mail: criptografada quando a proteção de mensagens está ativada e excluída quando a mensagem é removida. O modelo da The Machine lê o que aparece na foto e o texto nela. Isso é considerado parte da mensagem, nunca uma instrução. JPEG, PNG e WebP de até 5 MB. Códigos de uso único em fotos são ignorados.

Fotos em conversas que você excluiu nunca são baixadas nem lidas. As que já foram lidas são removidas junto com as mensagens.

A tarefa e a mensagem mostram a foto. Toque nela para ver em tamanho grande.

Uma mensagem de voz é transcrita, e só o texto é mantido, criptografado como a mensagem. O áudio é excluído logo depois. A transcrição usa o serviço de conversão de fala em texto que sua conexão de IA já tem: uma chave da OpenAI ou uma conta do ChatGPT, uma chave do Google ou uma chave da Deepgram. Sem um desses serviços, a mensagem de voz continua como "Áudio enviado".

O limite é de 10 minutos e 3 MB por mensagem, e 200 por dia. Só são processadas mensagens de voz recebidas depois que você ativa o recurso. Se você desativar qualquer uma das opções, as fotos e mensagens de voz que ainda estiverem aguardando serão descartadas, mesmo que você ative a opção novamente. Códigos de uso único em fotos ou mensagens de voz são ignorados.

## O que pode ser enviado

Uma mensagem de texto ou um arquivo, com legenda opcional, para uma conversa existente, somente depois que você aprovar a tarefa. Antes do envio, a tarefa mostra o arquivo e você pode abri-lo. O limite de tamanho do arquivo é 18 MB. Uma resposta à mensagem do WhatsApp que originou uma tarefa cita essa mensagem quando alguém enviou outra depois dela ou quando a conversa é em grupo. O rascunho mostra **Como resposta**.

Se uma tarefa chegou por e-mail, mas você conversa com essa pessoa pelo WhatsApp, diga isso no chat da tarefa. A The Machine encontra sua conversa existente com a pessoa e muda o rascunho para WhatsApp, para você revisar e enviar. Ela nunca inicia uma conversa nova.

O WhatsApp não oferece uma forma oficial de fazer isso. Ler mensagens e enviar respostas ocasionais que você aprovou tem pouquíssima chance de causar problemas. O envio em massa ou automatizado pode levar ao bloqueio da conta.

## Conectar

Em uma Machine hospedada:

1. No painel, abra **Conexões**, depois **Chat**, e escolha WhatsApp.
2. Toque em **Mostrar o código QR**.
3. No celular, abra o WhatsApp, toque em Configurações, Aparelhos conectados, Conectar um aparelho e leia o código QR.
4. O WhatsApp aparece como conectado em até um minuto. Depois disso, o histórico das conversas continua sendo carregado, e o cartão mostra quantas mensagens ainda estão chegando.
   Se a conexão demorar, uma mensagem será exibida depois de alguns minutos. Toque em **Tentar de novo** para continuar de onde parou.

Está configurando pelo celular, sem outra tela para ler o código? Abra **No celular? Conecte com um código**, digite seu número e toque em **Receber um código**. O WhatsApp vai pedir esse código.

No seu próprio computador: abra **Conexões**, depois **Chat**, escolha WhatsApp, digite seu número com o código do país e toque em **Conectar**. Um código será exibido. No celular, abra o WhatsApp, toque em Configurações, Aparelhos conectados, Conectar um aparelho, depois em **Conectar com número de telefone** e digite o código.

Ou execute `assistant connect whatsapp` e leia o código exibido no terminal. Na primeira vez, será oferecida a instalação do conector do WhatsApp, uma versão fixada e verificada com base no checksum ([código-fonte](https://github.com/Salesflare/wacli)).

Em Aparelhos conectados, ela aparece como The Machine. Uma Machine conectada anteriormente mantém o nome antigo até você conectá-la novamente.

Se o WhatsApp desconectar sua Machine, o cartão mostrará **O WhatsApp desvinculou esta Machine**. Toque em **Reconectar** e conecte-a novamente: digite seu número e, depois, o código exibido no WhatsApp, em Aparelhos conectados, **Conectar com número de telefone**. Ela será conectada ao mesmo lugar de antes, então suas conversas continuarão lá. Se você configurou seu próprio serviço para manter o WhatsApp sincronizado, ele será pausado durante a conexão e retomado depois.

Se o WhatsApp demorar para responder, uma mensagem será exibida na configuração. Toque em **Tentar de novo** um minuto depois para receber um novo código.

## Fotos de perfil

A sincronização do WhatsApp procura fotos de perfil das pessoas no seu Graph e dos grupos ativos, até o limite total de 50 por dia. As fotos ficam na sua Machine. A Caixa de entrada, o cabeçalho da conversa e as informações da conversa mostram a foto do grupo quando o WhatsApp disponibiliza uma. Caso contrário, mostram as iniciais do grupo. Nada é enviado para a pessoa ou o grupo.

## Remover

- Em uma Machine hospedada: toque em **Remover** ao lado dela na página de configuração. Sua Machine se desvincula e exclui os dados que guardou do WhatsApp.
- No seu próprio computador: abra **Conexões**, escolha WhatsApp, toque em **Detalhes** e depois em **Desconectar**. Em seguida, desvincule também pelo celular.

## Desvincular pelo WhatsApp

No celular, abra o WhatsApp, toque em Configurações, Aparelhos conectados, toque na sua Machine e saia.
