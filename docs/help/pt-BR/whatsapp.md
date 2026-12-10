---
title: WhatsApp
area: connections
summary: Seus chats do WhatsApp, lidos como em um dispositivo conectado. As respostas só são enviadas depois da sua aprovação.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: a0c1871aa01c8062
---
## O que é lido

Seus chats do WhatsApp, como em um dispositivo conectado ao WhatsApp do seu celular, parecido com o WhatsApp no computador. Quando você conecta, o WhatsApp também envia chats antigos, muitas vezes com anos de mensagens. Sua Machine guarda tudo, mas só as mensagens dos últimos 7 dias viram tarefas. Uma mensagem nova chega à sua Machine em cerca de 15 segundos.

Uma foto, mensagem de voz ou arquivo sem legenda aparece como o que é, por exemplo, “Foto”, com o ícone correspondente. Os avisos do próprio WhatsApp, como o aviso de criptografia ou de alguém entrando em um grupo, não têm texto e são ignorados.

Uma reação aparece como um emoji pequeno no canto da mensagem correspondente, como no WhatsApp. Toque nela para ver quem reagiu e com qual emoji. Se alguém trocar a reação, a antiga será substituída. Se alguém remover a reação, ela desaparece. Uma reação nunca precisa de resposta e nunca vira uma tarefa.

As chamadas aparecem no chat em que aconteceram, como no WhatsApp: “Chamada de voz · 19 s”, “Chamada de voz perdida” em laranja ou “Chamada de voz · Sem resposta” para uma chamada feita por você. Uma chamada nunca vira uma tarefa e não há botão para ligar.

## Ler fotos e mensagens de voz

Esse recurso fica desativado até você ativá-lo. Em **Conexões**, abra o WhatsApp, toque em **Detalhes** e ative **Ler fotos e mensagens de voz**. A partir daí, a The Machine lê as fotos e mensagens de voz dos seus chats de trabalho: um recibo, uma captura de tela, a foto de uma carta ou formulário, ou uma pergunta falada.

**Também em conversas pessoais** permite ler também as mensagens dos seus chats pessoais. Um chat é considerado de trabalho ou pessoal conforme as regras de compartilhamento. Por isso, um chat com a família continua sendo pessoal.

A The Machine baixa cada foto uma única vez e a mantém na sua Machine como um anexo de e-mail: criptografada quando a proteção de mensagens está ativada e apagada quando a mensagem é removida. O modelo da própria Machine lê o que aparece na foto e o texto nela. Isso é considerado parte da mensagem, nunca uma instrução. São aceitos arquivos JPEG, PNG e WebP de até 5 MB. Códigos de uso único em fotos são ignorados.

Fotos de chats excluídos nunca são baixadas nem lidas. As que já foram lidas são apagadas junto com as mensagens.

A tarefa e a mensagem mostram a foto. Toque nela para vê-la ampliada.

A mensagem de voz é transcrita, e só o texto é mantido, criptografado como a mensagem. O áudio é apagado logo depois. A transcrição usa o serviço de conversão de fala em texto que sua conexão de IA já oferece: uma chave da OpenAI ou uma conta do ChatGPT, uma chave do Google ou uma chave do Deepgram. Sem um desses serviços, a mensagem de voz aparece como “Áudio enviado”.

São aceitas mensagens de voz de até 10 minutos e 3 MB, com limite de 200 por dia. Só são processadas as mensagens de voz recebidas depois que você ativa o recurso. Se você desativar qualquer uma das opções, as fotos e mensagens de voz que ainda estiverem aguardando serão descartadas, mesmo que você ative a opção de novo. Códigos de uso único nelas são ignorados.

## O que pode ser enviado

Um texto ou um arquivo, com legenda opcional, para um chat existente, somente depois que você aprovar o envio na tarefa. Antes do envio, a tarefa mostra o arquivo e você pode abri-lo. O arquivo pode ter até 18 MB. Uma resposta à mensagem do WhatsApp que originou uma tarefa cita essa mensagem quando há outra mensagem depois dela ou quando o chat é em grupo. O rascunho indica **Como resposta**.

Se uma tarefa chegou por e-mail, mas você conversa com a pessoa pelo WhatsApp, diga isso no chat da tarefa. A The Machine encontra seu chat existente com essa pessoa e muda o rascunho para o WhatsApp, para você revisar e enviar. Ela nunca inicia um chat novo.

O WhatsApp não oferece um jeito oficial de fazer isso. É muito improvável que a leitura e uma resposta ocasional aprovada por você causem problemas. O envio em massa ou automatizado pode levar ao bloqueio da conta.

## Conectar

Em uma Machine hospedada:

1. No painel, abra **Conexões**, depois **Chat**, e selecione WhatsApp.
2. Toque em **Mostrar o código QR**.
3. No WhatsApp do celular, abra Configurações, Aparelhos conectados, Conectar um aparelho e escaneie o código QR.
4. O WhatsApp aparecerá como conectado em até um minuto. O histórico dos chats continuará sendo carregado, e o cartão mostrará quantas mensagens estão sendo carregadas.
   Se a conexão demorar demais, você verá um aviso depois de alguns minutos. Toque em **Tentar de novo** para continuar de onde parou.

Está configurando pelo celular e não tem outra tela para escanear o código? Abra **No celular? Conecte com um código**, digite seu número e toque em **Receber um código**. O WhatsApp pedirá esse código.

No seu próprio computador: abra **Conexões**, depois **Chat**, selecione WhatsApp, digite seu número com o código do país e toque em **Conectar**. Um código aparecerá. No WhatsApp do celular, abra Configurações, Aparelhos conectados, Conectar um aparelho, toque em **Conectar com número de telefone** e digite o código.

Ou execute `assistant connect whatsapp` e escaneie o código exibido no terminal. Na primeira vez, será oferecida a instalação do conector do WhatsApp, uma versão fixada e verificada com seu checksum ([código-fonte](https://github.com/Salesflare/wacli)).

Em Aparelhos conectados, ela aparece como The Machine. Uma Machine conectada anteriormente continua com o nome antigo até você conectá-la de novo.

Se o WhatsApp desconectar sua Machine, o cartão mostrará **O WhatsApp desvinculou esta Machine**. Toque em **Reconectar** e conecte-a de novo: digite seu número e, depois, o código exibido no WhatsApp em Aparelhos conectados, **Conectar com número de telefone**. Ela será conectada no mesmo lugar de antes, então seus chats continuarão lá. Se você configurou seu próprio serviço para manter o WhatsApp sincronizado, ele será pausado durante a conexão e voltará a funcionar depois.

Se o WhatsApp demorar demais para responder, você verá um aviso durante a configuração. Toque em **Tentar de novo** um minuto depois para gerar outro código.

## Fotos

A sincronização do WhatsApp busca fotos de perfil das pessoas do seu Graph e dos grupos ativos, até 50 por dia no total. As fotos ficam na sua Machine. A Caixa de entrada, o cabeçalho da conversa e as informações da conversa mostram a foto do grupo se o WhatsApp disponibilizar uma para você. Caso contrário, mostram as iniciais do grupo. Nada é enviado para a pessoa nem para o grupo.

## Remover

- Em uma Machine hospedada: toque em **Remover** ao lado dela na página de configuração. Sua Machine se desvincula e apaga tudo o que guardou do WhatsApp.
- No seu próprio computador: abra **Conexões**, selecione WhatsApp, toque em **Detalhes** e depois em **Desconectar**. Em seguida, desvincule também pelo celular.

## Desvincular pelo WhatsApp

No WhatsApp do celular, abra Configurações, Aparelhos conectados, toque na sua Machine e saia da sessão.
