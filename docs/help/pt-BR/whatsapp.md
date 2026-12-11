---
title: WhatsApp
area: connections
summary: Suas conversas do WhatsApp, lidas como dispositivo conectado. As respostas só são enviadas depois da sua aprovação.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: f578507aefb6efc7
---
## O que ela lê

Suas conversas do WhatsApp, como um dispositivo conectado ao WhatsApp do seu celular, igual ao WhatsApp no computador. Quando você conecta, o WhatsApp também envia suas conversas antigas, muitas vezes de vários anos. Sua Machine mantém tudo, mas só as mensagens dos últimos 7 dias viram tarefas. Uma mensagem nova chega à sua Machine em cerca de 15 segundos.

Uma foto, mensagem de voz ou arquivo sem legenda aparece como o que é, por exemplo, "Foto", com o ícone correspondente. Avisos do próprio WhatsApp, como o aviso de criptografia ou de alguém que entrou em um grupo, não têm texto e são ignorados.

Uma reação aparece como um emoji pequeno no canto da mensagem, como no WhatsApp. Toque nela para ver quem reagiu e com qual emoji. Se alguém mudar a reação, ela substitui a anterior. Se alguém remover a reação, ela desaparece. Uma reação nunca precisa de resposta e nunca vira uma tarefa.

Na Caixa de entrada e na janela de resposta, veja o status ao lado do horário das suas mensagens. Um tique cinza significa que foi enviada, dois tiques cinza significam que foi entregue, e dois tiques destacados significam que foi lida. Se o status for desconhecido, só o horário aparece.

Em um grupo, os tiques ficam destacados quando todas as pessoas com confirmação de leitura conhecida tiverem lido a mensagem. Abrir a conversa aqui não envia uma confirmação de leitura.

As chamadas aparecem na conversa em que aconteceram, como no WhatsApp: "Chamada de voz · 19 s", "Chamada de voz perdida" em laranja ou "Chamada de voz · Sem resposta" para uma chamada que você fez. Uma chamada nunca vira uma tarefa, e não há botão para ligar.

## Ler fotos e mensagens de voz

Esse recurso fica desativado até você ativá-lo. Em **Conexões**, abra o WhatsApp, toque em **Detalhes** e ative **Ler fotos e mensagens de voz**. A The Machine passa a ler as fotos e mensagens de voz das suas conversas de trabalho: um recibo, uma captura de tela, a foto de uma carta ou formulário, uma pergunta falada.

**Também em conversas pessoais** também lê as fotos e mensagens de voz das suas conversas pessoais. Uma conversa é classificada como de trabalho ou pessoal de acordo com as configurações de compartilhamento. Por isso, uma conversa com a família continua sendo pessoal.

A The Machine baixa cada foto uma vez e mantém o arquivo na sua Machine, como um anexo de e-mail: criptografado quando a proteção de mensagens está ativada e apagado quando a mensagem é removida. O modelo da The Machine lê o que aparece na foto e o texto nela. Isso é considerado parte da mensagem, nunca uma instrução. JPEG, PNG e WebP de até 5 MB. Códigos de uso único em fotos são ignorados.

Fotos de conversas que você exclui nunca são baixadas nem lidas. As que já foram lidas são removidas junto com as mensagens.

A tarefa e a mensagem mostram a foto. Toque nela para ampliar.

Uma mensagem de voz é transcrita, e só o texto é mantido, criptografado como a mensagem. O áudio é apagado logo depois. A transcrição usa o serviço de conversão de voz em texto que sua conexão de IA já tem: uma chave da OpenAI ou um login do ChatGPT, uma chave do Google ou uma chave da Deepgram. Sem um desses serviços, a mensagem de voz aparece como "Áudio enviado".

São aceitas mensagens de voz de até 10 minutos e 3 MB, até 200 por dia. Só são processadas as que chegam depois que você ativa o recurso. Se você desativar qualquer uma das opções, as fotos e mensagens de voz que ainda estiverem aguardando serão descartadas, mesmo que você ative a opção de novo. Códigos de uso único também são ignorados.

## O que ela pode enviar

Um texto ou um arquivo com legenda opcional, para uma conversa existente, e só depois que você aprovar na tarefa. Antes do envio, a tarefa mostra o arquivo e você pode abri-lo. O arquivo pode ter até 18 MB. Uma resposta à mensagem do WhatsApp que originou a tarefa cita essa mensagem quando alguém respondeu a ela ou quando a conversa é em grupo. O rascunho mostra **Como resposta**.

Na Caixa de entrada, toque em **Enviar** para começar a resposta. O WhatsApp pode enviar a mensagem enquanto sua Machine lê mensagens novas. A resposta mostra o horário assim que o WhatsApp confirma o envio.

Se uma tarefa chegou por e-mail, mas você conversa com essa pessoa pelo WhatsApp, diga isso no chat da tarefa. A The Machine encontra sua conversa existente com essa pessoa e muda o rascunho para WhatsApp, para você revisar e enviar. Ela nunca inicia uma conversa nova.

O WhatsApp não oferece uma forma oficial de fazer isso. Ler mensagens e enviar respostas ocasionais que você aprovou dificilmente vai causar problemas. O envio em massa ou automatizado pode bloquear uma conta.

## Conectar

Em uma Machine hospedada:

1. No painel, abra **Conexões**, depois **Chat**, e escolha WhatsApp.
2. Toque em **Mostrar o código QR**.
3. No celular, abra o WhatsApp, toque em Configurações, Dispositivos conectados, Conectar dispositivo e escaneie o código QR.
4. O WhatsApp aparece como conectado em até um minuto. O histórico das conversas continua chegando depois disso, e o cartão mostra a contagem de mensagens enquanto isso acontece.
   Se a conexão demorar, você verá um aviso depois de alguns minutos. Toque em **Tentar de novo** para continuar de onde parou.

Está configurando pelo celular, sem outra tela para escanear o código? Abra **No celular? Conecte com um código**, digite seu número e toque em **Receber um código**. O WhatsApp vai pedir esse código.

No seu próprio computador: abra **Conexões**, depois **Chat**, escolha WhatsApp, digite seu número de telefone com o código do país e toque em **Conectar**. Um código vai aparecer. No celular, abra o WhatsApp, toque em Configurações, Dispositivos conectados, Conectar dispositivo, depois em **Conectar com número de telefone** e digite o código.

Ou execute `assistant connect whatsapp` e escaneie o código exibido no terminal. Na primeira vez, você terá a opção de instalar o conector do WhatsApp, uma versão fixada e verificada com a soma de verificação ([código-fonte](https://github.com/Salesflare/wacli)).

Em Dispositivos conectados, ela aparece como The Machine. Uma Machine conectada anteriormente mantém o nome antigo até você conectá-la de novo.

Se o WhatsApp desconectar sua Machine, o cartão mostrará **O WhatsApp desvinculou esta Machine**. Toque em **Reconectar** e conecte-a de novo: digite seu número de telefone e o código que aparece no WhatsApp, em Dispositivos conectados, **Conectar com número de telefone**. A conexão será feita no mesmo lugar de antes, então suas conversas serão mantidas. Se você configurou seu próprio serviço para manter o WhatsApp sincronizado, ele será pausado durante a conexão e retomado depois.

Se o WhatsApp demorar muito para responder, você verá um aviso durante a configuração. Toque em **Tentar de novo** um minuto depois para receber um novo código.

## Fotos

A sincronização do WhatsApp procura fotos de pessoas no seu Graph e de grupos ativos, até um total de 50 por dia. As fotos ficam na sua Machine. A Caixa de entrada, o cabeçalho da conversa e as Informações da conversa mostram a foto do grupo se o WhatsApp disponibilizar essa foto para você. Caso contrário, mostram as iniciais do grupo. Nada é enviado para a pessoa ou o grupo.

## Remover

- Em uma Machine hospedada: toque em **Remover** ao lado dela na página de configuração. Sua Machine se desvincula e apaga o que manteve do WhatsApp.
- No seu próprio computador: abra **Conexões**, WhatsApp, **Detalhes** e toque em **Desconectar**. Depois, desvincule também pelo celular.

## Desvincular pelo WhatsApp

No celular, abra o WhatsApp, toque em Configurações, Dispositivos conectados, selecione sua Machine e saia da conta.
