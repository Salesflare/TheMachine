---
title: WhatsApp
area: connections
summary: Seus chats do WhatsApp, lidos como dispositivo conectado. Respostas só depois da sua aprovação.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 879c96712559122b
---
## O que ela lê

Seus chats do WhatsApp, como dispositivo conectado ao WhatsApp do seu celular, como o WhatsApp no computador. Quando você conecta, o WhatsApp também envia seus chats antigos, muitas vezes de vários anos. Sua Machine guarda tudo, mas só as mensagens dos últimos 7 dias viram tarefas. Uma nova mensagem chega à sua Machine em cerca de 15 segundos.

Uma foto, mensagem de voz ou arquivo sem legenda aparece como o que é, por exemplo, "Foto", com o ícone correspondente. Os avisos do próprio WhatsApp, como o aviso de criptografia ou a entrada de alguém em um grupo, não têm texto e ficam de fora.

Uma reação aparece como um emoji pequeno no canto da mensagem a que ela reage, como no WhatsApp. Toque nela para ver quem reagiu e com qual emoji. Se a reação mudar, ela substitui a anterior. Se alguém desfizer uma reação, ela desaparece. Uma reação nunca precisa de resposta e nunca vira uma tarefa.

Na Caixa de entrada e na janela de resposta, veja o que aparece ao lado do horário das suas mensagens. Uma marca de seleção cinza significa que a mensagem foi enviada, duas marcas de seleção cinzas significam que foi entregue, e duas marcas de seleção destacadas significam que foi lida. Se o status for desconhecido, só o horário aparece.

Em um grupo, as marcas ficam destacadas quando todas as pessoas com confirmação de leitura conhecida tiverem lido a mensagem. Abrir a conversa aqui não envia uma confirmação de leitura.

As chamadas aparecem no chat em que aconteceram, como no WhatsApp: "Chamada de voz · 19 s", "Chamada de voz perdida" em laranja ou "Chamada de voz · Sem resposta" para uma chamada feita por você. Uma chamada nunca vira uma tarefa, e não há botão para ligar.

## Ler fotos e mensagens de voz

Esse recurso fica desativado até você ativá-lo. Em **Conexões**, abra o WhatsApp, toque em **Detalhes** e ative **Ler fotos e mensagens de voz**. A The Machine lê as fotos e mensagens de voz dos seus chats de trabalho: um recibo, uma captura de tela, a foto de uma carta ou formulário, uma pergunta falada.

**Também em conversas pessoais** também lê as mensagens dos seus chats pessoais. Um chat é considerado de trabalho ou pessoal conforme as configurações de compartilhamento, então um chat com a família continua sendo pessoal.

A The Machine baixa cada foto uma vez e a mantém na sua Machine, como um anexo de e-mail: criptografada quando a proteção de mensagens está ativada e excluída quando a mensagem é removida. O modelo da própria The Machine lê o que aparece na foto e o texto nela. Isso é considerado parte da mensagem, nunca instrução. São aceitos arquivos JPEG, PNG e WebP de até 5 MB. Um código de uso único em uma foto fica de fora.

Fotos de chats que você excluiu nunca são baixadas nem lidas. As que já foram lidas são removidas junto com as mensagens.

A tarefa e a mensagem mostram a foto. Toque nela para vê-la ampliada.

Uma mensagem de voz é transcrita, e somente o texto é mantido, criptografado como a mensagem. O áudio é excluído logo depois. A transcrição usa o recurso de fala para texto que sua conexão de IA já oferece: uma chave da OpenAI ou um login do ChatGPT, uma chave do Google ou uma chave do Deepgram. Sem uma dessas opções, a mensagem de voz continua aparecendo como "Áudio enviado".

O limite é de 10 minutos e 3 MB, com até 200 por dia. Só são processadas mensagens de voz que chegarem depois que você ativar o recurso. Se você desativar qualquer uma das opções, as fotos e mensagens de voz que ainda estiverem aguardando serão descartadas, mesmo que você ative o recurso novamente. Um código de uso único em uma delas fica de fora.

## O que ela pode enviar

Envie um texto ou um arquivo de até 18 MB, com uma legenda opcional, para um chat existente. Antes de enviar uma mensagem a partir de uma tarefa, você pode abrir o arquivo do rascunho.

Quando você escreve na conversa, sua mensagem é enviada sem citação. O rascunho de uma tarefa cita a mensagem original somente se outra pessoa tiver escrito no mesmo chat depois dela. Nesse caso, o rascunho mostra **Como resposta**.

Na Caixa de entrada, toque em **Enviar** para iniciar a resposta. O WhatsApp pode enviar mensagens enquanto sua Machine lê novas mensagens. A resposta mostra o horário assim que o WhatsApp confirma o envio.

Se uma tarefa chegar por e-mail, mas você conversar com essa pessoa pelo WhatsApp, diga isso no chat da tarefa. A The Machine encontra o chat existente com essa pessoa e muda o rascunho para WhatsApp, para você revisar e enviar. Ela nunca inicia um chat novo.

O WhatsApp não oferece uma forma oficial de fazer isso. É muito improvável que a leitura e o envio ocasional de uma resposta aprovada por você causem problemas. O envio em massa ou automatizado pode levar ao bloqueio da conta.

Passe o cursor sobre uma mensagem ou mantenha o dedo pressionado para reagir usando seu WhatsApp conectado. Escolha o mesmo emoji de novo para removê-lo ou escolha outro para substituí-lo.

## Conectar

Em uma Machine hospedada:

1. No painel, abra **Conexões**, toque em **Chat** e escolha WhatsApp.
2. Toque em **Mostrar o código QR**.
3. No celular, abra o WhatsApp, vá até Configurações, Dispositivos conectados, Conectar um dispositivo e escaneie o código QR.
4. O WhatsApp aparece como conectado em até um minuto. O histórico de conversas continua chegando depois disso, e o cartão mostra a quantidade de mensagens enquanto elas são recebidas.
   Se a conexão demorar demais, uma mensagem será exibida depois de alguns minutos. Toque em **Tentar de novo** para continuar de onde parou.

Está configurando pelo celular, sem uma segunda tela para escanear o código? Abra **No celular? Conecte com um código**, digite seu número e toque em **Receber um código**. O WhatsApp solicitará esse código.

No seu próprio computador: abra **Conexões**, toque em **Chat**, escolha WhatsApp, digite seu número de celular com o código do país e toque em **Conectar**. Um código será exibido. No celular, abra o WhatsApp, vá até Configurações, Dispositivos conectados, Conectar um dispositivo, toque em **Conectar com número de telefone** e digite o código.

Ou execute `assistant connect whatsapp` e escaneie o código exibido no terminal. Na primeira vez, a opção para instalar o conector do WhatsApp será exibida. Ele é uma versão fixada e verificada com base na soma de verificação ([código-fonte](https://github.com/Salesflare/wacli)).

Em Dispositivos conectados, ela aparece como The Machine. Uma Machine conectada anteriormente mantém o nome antigo até você conectá-la novamente.

Se o WhatsApp desconectar sua Machine, o cartão mostrará **O WhatsApp desvinculou esta Machine**. Toque em **Reconectar** e conecte-a novamente: digite seu número de celular e o código exibido no WhatsApp, em Dispositivos conectados, **Conectar com número de telefone**. Ela será conectada no mesmo lugar de antes, então seus chats serão mantidos. Se você configurou seu próprio serviço para manter o WhatsApp sincronizado, ele será pausado durante a conexão e retomado depois.

Se o WhatsApp demorar demais para responder, uma mensagem será exibida. Toque em **Tentar de novo** um minuto depois para receber um novo código.

## Fotos de perfil

A sincronização do WhatsApp procura fotos de perfil para as pessoas no seu Graph e para os grupos ativos, até 50 por dia no total. As fotos ficam na sua Machine. A Caixa de entrada, o cabeçalho da conversa e as informações da conversa mostram a foto de um grupo se o WhatsApp disponibilizar uma para você. Caso contrário, mostram as iniciais do grupo. Nada é enviado à pessoa ou ao grupo.

Se alguém ocultar a foto de perfil de quem não está nos contatos, as iniciais serão mostradas até essa pessoa salvar seu número. Enquanto vocês continuarem conversando, a foto será procurada novamente a cada poucos dias.

## Remover

- Em uma Machine hospedada: toque em **Remover** ao lado dela na página de configuração. Sua Machine se desvincula e exclui o que guardou do WhatsApp.
- No seu próprio computador: abra **Conexões**, selecione WhatsApp, toque em **Detalhes** e depois em **Desconectar**. Em seguida, desvincule-a também no celular.

## Desvincular no WhatsApp

No celular, abra o WhatsApp, vá até Configurações, Dispositivos conectados, toque na sua Machine e saia.
