---
title: WhatsApp
area: connections
summary: Suas conversas do WhatsApp, lidas como dispositivo vinculado. As respostas só são enviadas depois da sua aprovação.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, machine/sources/whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: c764b00eed020d94
---
## O que ela lê

Suas conversas do WhatsApp, como dispositivo vinculado ao WhatsApp do seu celular, como o WhatsApp no computador. Quando você conecta, o WhatsApp também envia suas conversas antigas, muitas vezes de anos atrás. Sua Machine guarda tudo, mas só as mensagens dos últimos 7 dias viram tarefas. Uma mensagem nova chega à sua Machine em cerca de 15 segundos.

Uma foto, mensagem de voz ou arquivo sem legenda aparece como o que é, por exemplo, "Foto", com o ícone correspondente. Os avisos do próprio WhatsApp, como o aviso de criptografia ou de alguém entrando em um grupo, não têm texto e são ignorados.

Uma reação aparece como um emoji pequeno no canto da mensagem a que ela responde, como no WhatsApp. Toque nela para ver quem reagiu e com qual emoji. Se alguém mudar a reação, ela substitui a anterior. Se alguém retirar a reação, ela desaparece. Uma reação nunca precisa de resposta e nunca vira tarefa.

Na Caixa de entrada e na janela de resposta, confira o status ao lado do horário das suas mensagens. Um tique cinza significa que foi enviada, dois tiques cinza significam que foi entregue e dois tiques destacados significam que foi lida. Se o status for desconhecido, só o horário aparece.

Quando alguém é mencionado em um grupo, a mensagem mostra "@" e o nome da pessoa, como no WhatsApp, e inclui um link para a página dela se The Machine souber quem é. Se não houver um nome salvo, aparece o número.

Em um grupo, os tiques ficam destacados quando todas as pessoas com confirmação de leitura conhecida tiverem lido a mensagem. Abrir a conversa aqui não envia uma confirmação de leitura.

As chamadas aparecem no chat em que aconteceram, como no WhatsApp: "Chamada de voz · 19 s", "Chamada de voz perdida" em laranja ou "Chamada de voz · Sem resposta" para uma chamada que você fez. Uma chamada nunca vira tarefa e não há botão para ligar.

## Ler fotos e mensagens de voz

Esse recurso fica desativado até você ativá-lo. Em **Conexões**, abra o WhatsApp, toque em **Detalhes** e ative **Ler fotos e mensagens de voz**. Assim, The Machine lê fotos e mensagens de voz dos seus chats de trabalho: um recibo, uma captura de tela, a foto de uma carta ou formulário, uma pergunta falada.

**Também em conversas pessoais** faz com que ela também leia as fotos e mensagens de voz dos seus chats pessoais. Um chat é de trabalho ou pessoal conforme aparece no compartilhamento, então um chat com a família continua sendo pessoal.

The Machine baixa cada foto uma vez e a guarda na sua Machine, como um anexo de e-mail: criptografada quando a proteção de mensagens está ativada e apagada quando a mensagem é apagada. O modelo próprio dela lê o que aparece na foto e o texto nela. Isso conta como parte da mensagem, nunca como instrução. JPEG, PNG e WebP de até 5 MB. Códigos de uso único em fotos são ignorados.

Fotos em chats que você exclui nunca são baixadas nem lidas. As que já foram lidas são apagadas junto com as mensagens.

A tarefa e a mensagem mostram a foto. Toque nela para ver em tamanho grande.

Uma mensagem de voz é transcrita: a mensagem mostra a duração, **Transcrição** e o que foi dito. Só o texto é guardado, criptografado como a mensagem. O áudio é apagado logo depois. A transcrição usa o recurso de fala para texto que sua conexão de IA já tem: uma chave da OpenAI ou um login do ChatGPT, uma chave do Google ou uma chave do Deepgram. Sem nenhum deles, a mensagem de voz continua aparecendo como "Áudio enviado".

Se The Machine não usar mais o OpenClaw, a transcrição é feita por um modelo de fala para texto que você configurou. Se não houver um, sua Machine transcreve o áudio sozinha, sem que a gravação saia dela.

No Included AI, suas mensagens de voz são enviadas ao Microsoft Azure OpenAI para serem transcritas, como o texto das suas mensagens. Elas contam para o uso do mês, até um quarto do total. As solicitações também podem ser processadas fora da UE.

O limite é de 10 minutos e 3 MB por mensagem, com até 200 por dia. Só são transcritas as mensagens de voz que chegam depois que você ativa o recurso. Se você desativar qualquer uma das opções, as fotos e mensagens de voz que ainda estiverem aguardando serão descartadas, mesmo que você ative a opção de novo. Códigos de uso único nelas são ignorados.

## O que ela pode enviar

Envie um texto ou um arquivo de até 18 MB, com legenda opcional, para um chat existente. Antes de enviar um arquivo de uma tarefa, você pode abri-lo no rascunho.

Quando você digita na conversa, sua mensagem é enviada sem citação. Um rascunho de tarefa cita a mensagem original somente se outra pessoa tiver escrito no mesmo chat depois dela. Nesse caso, o rascunho mostra **Como resposta**.

Na Caixa de entrada, pressione **Enviar** para começar a responder. O WhatsApp pode enviar a resposta enquanto sua Machine lê mensagens novas. O horário aparece quando o WhatsApp confirma o envio.

Para mencionar alguém em um grupo, digite **@** e escolha a pessoa na lista de participantes do grupo, ou continue digitando para filtrar a lista. Use as teclas de seta e Enter ou Tab, ou toque em um nome. O nome fica destacado na mensagem. Pressione Backspace para removê-lo por completo. Quando você envia a mensagem, a pessoa recebe uma menção de verdade, como se você tivesse feito isso pelo celular. Os rascunhos que The Machine escreve também mencionam participantes da mesma forma.

A lista mostra os participantes do grupo que o WhatsApp exibe na sua Machine. Se dois participantes tiverem o mesmo nome, nenhum dos dois aparece. Uma menção na legenda de um arquivo é enviada como texto simples.

Se uma tarefa chegou por e-mail, mas você conversa com essa pessoa pelo WhatsApp, diga isso no chat da tarefa. The Machine encontra seu chat existente com ela e muda o rascunho para WhatsApp, para você revisar e enviar. Ela nunca inicia um chat novo.

O WhatsApp não oferece uma forma oficial de fazer isso. Ler mensagens e enviar de vez em quando uma resposta que você aprovou dificilmente causa problemas. Envios em massa ou automatizados podem levar ao bloqueio da conta.

Passe o cursor sobre uma mensagem ou mantenha o dedo pressionado para reagir usando seu WhatsApp vinculado. Escolha o mesmo emoji para removê-lo ou outro para substituí-lo.

## Conectar

Em uma Machine hospedada:

1. No painel, abra **Conexões**, depois **Chat**, e escolha WhatsApp.
2. Pressione **Mostrar o código QR**.
3. No celular, abra o WhatsApp, vá até Configurações, Dispositivos conectados, Conectar dispositivo e escaneie o código QR.
4. Em até um minuto, o WhatsApp aparece como conectado. O histórico das conversas continua chegando depois disso, e o cartão mostra quantas mensagens já chegaram.
   Se a conexão demorar muito, uma mensagem avisa depois de alguns minutos. Pressione **Tentar de novo** para continuar de onde parou.

Está configurando no celular, sem uma segunda tela para escanear o código? Abra **No celular? Conecte com um código**, digite seu número e pressione **Receber um código**. O WhatsApp vai pedir esse código.

No seu próprio computador: abra **Conexões**, depois **Chat**, escolha WhatsApp, digite seu número de telefone com o código do país e pressione **Conectar**. Um código vai aparecer. No celular, abra o WhatsApp, vá até Configurações, Dispositivos conectados, Conectar dispositivo, depois **Conectar usando número de telefone**, e digite o código.

Ou execute `assistant connect whatsapp` e escaneie o código que aparece no terminal. Na primeira vez, a instalação do conector do WhatsApp é oferecida. É uma versão fixada e verificada com base no checksum ([código-fonte](https://github.com/Salesflare/wacli)).

Em Dispositivos conectados, ela aparece como The Machine. Uma Machine conectada anteriormente mantém o nome antigo até você conectá-la de novo.

Se o WhatsApp desconectar sua Machine, o cartão mostra **O WhatsApp desvinculou esta Machine**. Pressione **Reconectar** e conecte-a de novo: digite seu número de telefone e o código que aparece no WhatsApp, em Dispositivos conectados, **Conectar usando número de telefone**. Ela se conecta ao mesmo lugar de antes, então suas conversas continuam lá. Se você configurou seu próprio serviço para manter o WhatsApp sincronizado, ele é pausado enquanto você conecta e volta a funcionar depois.

Se o WhatsApp demorar muito para responder, uma mensagem avisa durante a configuração. Espere um minuto e pressione **Tentar de novo** para receber um código novo.

## Fotos de perfil

A sincronização do WhatsApp busca fotos de perfil de pessoas no seu Graph e de grupos ativos, até 50 por dia no total. As fotos ficam na sua Machine. A Caixa de entrada, o cabeçalho da conversa e as informações da conversa mostram a foto do grupo se o WhatsApp disponibilizar uma. Caso contrário, mostram as iniciais do grupo. Nada é enviado para a pessoa ou para o grupo.

Se alguém ocultar a foto de perfil de quem não está salvo nos contatos, as iniciais aparecem até essa pessoa salvar seu número. Enquanto vocês continuarem conversando, a foto será buscada de novo a cada poucos dias.

## Remover

- Em uma Machine hospedada: pressione **Remover** ao lado dela na página de configuração. Sua Machine se desvincula e apaga tudo o que guardou do WhatsApp.
- No seu próprio computador: abra **Conexões**, escolha WhatsApp, toque em **Detalhes** e depois em **Desconectar**. Em seguida, desvincule a Machine também no celular.

## Desvincular no WhatsApp

No celular, abra o WhatsApp, vá até Configurações, Dispositivos conectados, toque na sua Machine e saia da conta.
