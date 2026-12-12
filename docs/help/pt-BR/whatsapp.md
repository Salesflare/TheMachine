---
title: WhatsApp
area: connections
summary: Suas conversas do WhatsApp, lidas como dispositivo conectado. As respostas só são enviadas depois da sua aprovação.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 2884836e7a6b62c0
---
## O que ela lê

Suas conversas do WhatsApp, como dispositivo conectado ao WhatsApp do seu celular, assim como no WhatsApp para computador. Quando você conecta, o WhatsApp também envia suas conversas antigas, muitas vezes de vários anos. Sua Machine guarda tudo, mas só as mensagens dos últimos 7 dias viram tarefas. Uma nova mensagem chega à sua Machine em cerca de 15 segundos.

Uma foto, mensagem de voz ou arquivo sem legenda aparece identificado, como "Foto", com o ícone correspondente. Avisos do próprio WhatsApp, como o aviso de criptografia ou a entrada de alguém em um grupo, não têm texto e são ignorados.

Uma reação aparece como um emoji pequeno no canto da mensagem, como no WhatsApp. Toque nela para ver quem reagiu e com qual emoji. Se alguém alterar uma reação, ela substitui a anterior. Se alguém remover uma reação, ela desaparece. Uma reação nunca precisa de resposta e nunca vira uma tarefa.

Na Caixa de entrada e na janela de resposta, veja o status ao lado do horário das suas mensagens. Um tique cinza significa que a mensagem foi enviada, dois tiques cinza significam que foi entregue e dois tiques destacados significam que foi lida. Se o status for desconhecido, só o horário aparece.

Em um grupo, os tiques ficam destacados quando todas as pessoas com confirmação de leitura conhecida leram a mensagem. Abrir a conversa aqui não envia uma confirmação de leitura.

As chamadas aparecem no chat em que aconteceram, como no WhatsApp: "Chamada de voz · 19 s", "Chamada de voz perdida" em laranja ou "Chamada de voz · Sem resposta" para uma chamada que você fez. Uma chamada nunca vira uma tarefa e não há botão para ligar.

## Ler fotos e mensagens de voz

Essa opção fica desativada até você ativá-la. Em **Conexões**, abra o WhatsApp, toque em **Detalhes** e ative **Ler fotos e mensagens de voz**. Assim, The Machine lê as fotos e mensagens de voz das suas conversas de trabalho: um recibo, uma captura de tela, a foto de uma carta ou formulário, uma pergunta falada.

**Também em conversas pessoais** também lê fotos e mensagens de voz nas suas conversas pessoais. Uma conversa é considerada de trabalho ou pessoal conforme o compartilhamento a classifica. Assim, uma conversa com a família continua sendo pessoal.

The Machine baixa cada foto uma vez e a mantém na sua Machine como um anexo de e-mail: criptografada quando a proteção de mensagens está ativada e excluída quando a mensagem é removida. O próprio modelo dela lê o que aparece na foto e o texto nela. Isso é considerado parte da mensagem, nunca uma instrução. JPEG, PNG e WebP de até 5 MB. Códigos de uso único em fotos são ignorados.

Fotos de conversas que você exclui nunca são baixadas nem lidas. As fotos que já foram lidas são removidas junto com as mensagens.

A tarefa e a mensagem mostram a foto. Toque nela para vê-la em tamanho grande.

Uma mensagem de voz é transcrita, e só o texto é mantido, criptografado como a mensagem. O áudio é excluído logo em seguida. A transcrição usa o serviço de fala para texto que sua conexão de IA já tem: uma chave da OpenAI ou um login do ChatGPT, uma chave do Google ou uma chave do Deepgram. Sem um deles, a mensagem de voz continua aparecendo como "Áudio enviado".

Mensagens de voz de até 10 minutos e 3 MB, com limite de 200 por dia, que chegarem depois que você ativar a opção. Se você desativar qualquer uma das opções, as fotos e mensagens de voz que ainda estiverem aguardando serão descartadas, mesmo que você ative a opção novamente. Códigos de uso único nelas são ignorados.

## O que ela pode enviar

Envie um texto ou um arquivo de até 18 MB, com legenda opcional, para uma conversa existente. Antes de enviar uma tarefa, você pode abrir o arquivo do rascunho.

Quando você digita na conversa, sua mensagem é enviada sem citação. O rascunho de uma tarefa cita a mensagem original somente se outra pessoa tiver escrito no mesmo chat desde então. Nesse caso, o rascunho mostra **Como resposta**.

Na Caixa de entrada, pressione **Enviar** para começar a responder. O WhatsApp pode enviar mensagens enquanto sua Machine lê mensagens novas. A resposta mostra o horário depois que o WhatsApp confirma o envio.

Se uma tarefa chegou por e-mail, mas você conversa com essa pessoa pelo WhatsApp, avise no chat da tarefa. The Machine encontra a conversa existente com essa pessoa e muda o rascunho para WhatsApp, para você revisar e enviar. Ela nunca inicia uma conversa nova.

O WhatsApp não oferece uma forma oficial de fazer isso. Ler mensagens e enviar uma resposta ocasional que você aprovou dificilmente causará problemas. Envios em massa ou automatizados podem bloquear uma conta.

Passe o cursor sobre uma mensagem ou mantenha o dedo pressionado para reagir pelo WhatsApp conectado. Escolha o mesmo emoji para removê-lo ou outro emoji para substituí-lo.

## Conectar

Em uma Machine hospedada:

1. No painel, abra **Conexões**, depois **Chat**, e selecione WhatsApp.
2. Pressione **Mostrar o código QR**.
3. No celular, abra o WhatsApp, acesse Configurações, Dispositivos conectados, Conectar um dispositivo e leia o código QR.
4. O WhatsApp aparece como conectado em até um minuto. Seu histórico de conversas continua sendo carregado depois disso, e o cartão mostra a contagem de mensagens durante o processo.
   Se a conexão demorar demais, uma mensagem será exibida depois de alguns minutos. Pressione **Tentar de novo** para continuar de onde parou.

Está configurando pelo celular, sem uma segunda tela para ler o código? Abra **No celular? Conecte com um código**, digite seu número e pressione **Receber um código**. O WhatsApp pedirá esse código.

No seu próprio computador: abra **Conexões**, depois **Chat**, selecione WhatsApp, digite seu número de telefone com o código do país e pressione **Conectar**. Um código será exibido. No celular, abra o WhatsApp, acesse Configurações, Dispositivos conectados, Conectar um dispositivo e toque em **Conectar com número de telefone**. Depois, digite o código.

Ou execute `assistant connect whatsapp` e leia o código que aparece no terminal. Na primeira vez, será oferecida a instalação do conector do WhatsApp, uma versão fixada e verificada com sua soma de verificação ([código-fonte](https://github.com/Salesflare/wacli)).

Em Dispositivos conectados, ela aparece como The Machine. Uma Machine conectada anteriormente mantém o nome antigo até você conectá-la de novo.

Se o WhatsApp desconectar sua Machine, o cartão mostrará **O WhatsApp desvinculou esta Machine**. Pressione **Reconectar** e conecte-a novamente: digite seu número de telefone e o código exibido no WhatsApp, em Dispositivos conectados, **Conectar com número de telefone**. Ela será conectada no mesmo lugar de antes, então suas conversas serão mantidas. Se você configurou seu próprio serviço para manter o WhatsApp sincronizado, ele será pausado durante a conexão e retomado depois.

Se o WhatsApp demorar para responder, a configuração avisará. Pressione **Tentar de novo** um minuto depois para receber um novo código.

## Fotos

A sincronização do WhatsApp procura fotos de pessoas no seu Graph e de grupos ativos, até um total de 50 por dia. As fotos ficam na sua Machine. A Caixa de entrada, o cabeçalho da conversa e as informações da conversa mostram a foto de um grupo se o WhatsApp disponibilizar essa foto para você. Caso contrário, mostram as iniciais do grupo. Nada é enviado para a pessoa ou o grupo.

## Remover

- Em uma Machine hospedada: pressione **Remover** ao lado dela na página de configuração. Sua Machine se desvincula e exclui os dados que guardou do WhatsApp.
- No seu próprio computador: abra **Conexões**, selecione WhatsApp, toque em **Detalhes** e depois em **Desconectar**. Depois, desvincule também pelo celular.

## Desvincular no WhatsApp

No celular, abra o WhatsApp, acesse Configurações, Dispositivos conectados, toque na sua Machine e encerre a sessão.
