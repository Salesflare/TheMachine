---
title: WhatsApp
area: connections
summary: Seus chats do WhatsApp, lidos como dispositivo conectado. Respostas só depois da sua aprovação.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: c08fc559f5da2b4a
---
## O que ela lê

Seus chats do WhatsApp, como dispositivo conectado ao WhatsApp do seu celular, parecido com o WhatsApp no computador. Quando você conecta, o WhatsApp também envia seus chats antigos, muitas vezes de anos atrás. Sua Machine guarda tudo, mas só as mensagens dos últimos 7 dias viram tarefas. Uma nova mensagem chega à sua Machine em cerca de 15 segundos.

Uma foto, mensagem de voz ou arquivo sem legenda aparece pelo que é, como "Foto", com o ícone correspondente. Os avisos do próprio WhatsApp, como o aviso de criptografia ou de alguém entrando em um grupo, não têm texto e não são incluídos.

Uma reação aparece como um emoji pequeno no canto da mensagem, como no WhatsApp. Toque nela para ver quem reagiu e com qual emoji. Se alguém mudar a reação, a nova substitui a anterior. Se a pessoa remover a reação, ela desaparece. Uma reação nunca precisa de resposta e nunca vira tarefa.

Na Caixa de entrada e na janela de resposta, veja o status ao lado do horário das suas mensagens. Uma marca de verificação cinza significa que a mensagem foi enviada, duas marcas cinzas significam que foi entregue e duas marcas destacadas significam que foi lida. Se o status for desconhecido, só o horário aparece.

Quando alguém é mencionado em um grupo, a mensagem mostra "@" e o nome da pessoa, como no WhatsApp, e leva à página dela se a The Machine souber quem é. Se não houver um nome salvo, aparece o número.

Em um grupo, as marcas ficam destacadas quando todas as pessoas com confirmação de leitura conhecida leram a mensagem. Abrir a conversa aqui não envia uma confirmação de leitura.

As ligações aparecem no chat em que aconteceram, como no WhatsApp: "Ligação de voz · 19 s", "Ligação de voz perdida" em laranja ou "Ligação de voz · Sem resposta" para uma ligação que você fez. Uma ligação nunca vira tarefa, e não há botão para ligar.

## Ler fotos e mensagens de voz

Esse recurso fica desativado até você ativá-lo. Em **Conexões**, abra o WhatsApp, toque em **Detalhes** e ative **Ler fotos e mensagens de voz**. A The Machine lerá as fotos e mensagens de voz dos seus chats de trabalho, como um recibo, uma captura de tela, a foto de uma carta ou formulário ou uma pergunta falada.

**Também em conversas pessoais** também lê as fotos e mensagens de voz dos seus chats pessoais. Um chat é considerado de trabalho ou pessoal da mesma forma que no compartilhamento, então um chat com a família continua sendo pessoal.

A The Machine baixa cada foto uma vez e a mantém na sua Machine, como um anexo de e-mail: criptografada quando a proteção de mensagens está ativada e excluída quando a mensagem é apagada. O modelo da própria The Machine lê o que aparece na foto e o texto nela. Isso é considerado parte da mensagem, nunca instruções. JPEG, PNG e WebP de até 5 MB. Códigos de uso único em fotos não são incluídos.

Fotos em chats que você excluiu nunca são baixadas nem lidas. As que já foram lidas são apagadas junto com as mensagens.

A tarefa e a mensagem mostram a foto. Toque nela para vê-la em tamanho grande.

Uma mensagem de voz é transcrita, e só o texto é mantido, criptografado como a mensagem. O áudio é apagado logo em seguida. A transcrição usa o serviço de fala para texto que sua conexão de IA já tem: uma chave da OpenAI ou um login do ChatGPT, uma chave do Google ou uma chave do Deepgram. Sem um desses serviços, a mensagem de voz continua aparecendo como "Áudio enviado".

Até 10 minutos e 3 MB, 200 por dia, somente mensagens de voz recebidas depois que você ativar o recurso. Se você desativar qualquer uma das opções, as fotos e mensagens de voz que ainda estiverem aguardando serão descartadas, mesmo que você ative a opção novamente. Códigos de uso único nelas não são incluídos.

## O que ela pode enviar

Envie um texto ou um arquivo de até 18 MB, com uma legenda opcional, para um chat existente. Antes de enviar algo de uma tarefa, você pode abrir o arquivo no rascunho.

Quando você digita na conversa, sua mensagem é enviada sem citação. Um rascunho de tarefa cita a mensagem original somente se outra pessoa tiver escrito no mesmo chat desde então. Nesse caso, o rascunho mostra **Como resposta**.

Na Caixa de entrada, toque em **Enviar** para iniciar a resposta. O WhatsApp pode enviar enquanto sua Machine lê novas mensagens, e a resposta mostra o horário assim que o WhatsApp confirma o envio.

Se uma tarefa chegou por e-mail, mas você conversa com essa pessoa pelo WhatsApp, diga isso no chat da tarefa. A The Machine encontra o chat existente com essa pessoa e muda o rascunho para WhatsApp, para você revisar e enviar. Ela nunca inicia um chat novo.

O WhatsApp não oferece uma forma oficial de fazer isso. Ler mensagens e enviar uma resposta ocasional que você aprovou dificilmente causará problemas. O envio em massa ou automatizado pode levar ao bloqueio da conta.

Passe o cursor sobre uma mensagem ou toque nela e segure para reagir usando seu WhatsApp conectado. Escolha o mesmo emoji para removê-lo ou outro emoji para substituí-lo.

## Conectar

Em uma Machine hospedada:

1. No painel, abra **Conexões**, depois **Chat**, e selecione WhatsApp.
2. Toque em **Mostrar o código QR**.
3. No celular, abra o WhatsApp, vá para **Configurações**, **Dispositivos conectados**, **Conectar dispositivo** e escaneie o código QR.
4. O WhatsApp aparecerá como conectado em até um minuto. O histórico do chat continuará sendo carregado depois disso, e o cartão mostrará a contagem de mensagens enquanto isso acontece.
   Se a conexão demorar demais, uma mensagem será exibida após alguns minutos. Toque em **Tentar de novo** para continuar de onde parou.

Está configurando pelo celular e não tem uma segunda tela para escanear o código? Abra **No celular? Conecte com um código**, digite seu número e toque em **Receber um código**. O WhatsApp pedirá esse código.

No seu próprio computador: abra **Conexões**, depois **Chat**, selecione WhatsApp, digite seu número de celular com o código do país e toque em **Conectar**. Um código será exibido. No celular, abra o WhatsApp, vá para **Configurações**, **Dispositivos conectados**, **Conectar dispositivo**, depois **Conectar com número de telefone** e digite o código.

Ou execute `assistant connect whatsapp` e escaneie o código exibido no terminal. Na primeira vez, a The Machine oferece instalar o conector do WhatsApp, uma versão fixada e verificada por checksum ([código-fonte](https://github.com/Salesflare/wacli)).

Em Dispositivos conectados, ele aparece como The Machine. Uma Machine conectada antes continua aparecendo com o nome antigo até você conectá-la novamente.

Se o WhatsApp desconectar sua Machine, o cartão mostrará **O WhatsApp desvinculou esta Machine**. Toque em **Reconectar** e vincule-a novamente: digite seu número de celular e o código exibido no WhatsApp, em Dispositivos conectados, **Conectar com número de telefone**. Ela será conectada no mesmo lugar de antes, então seus chats continuarão lá. Se você configurou seu próprio serviço para manter o WhatsApp sincronizado, ele será pausado durante a conexão e retomará depois.

Se o WhatsApp demorar para responder, a configuração avisará. Toque em **Tentar de novo** um minuto depois para receber um novo código.

## Fotos

A sincronização do WhatsApp busca fotos de pessoas no seu Graph e de grupos ativos, até 50 por dia no total. As fotos ficam na sua Machine. A Caixa de entrada, o cabeçalho da conversa e as informações da conversa mostram a foto do grupo se o WhatsApp disponibilizar uma para você. Caso contrário, mostram as iniciais do grupo. Nada é enviado para a pessoa ou o grupo.

Se alguém ocultar a foto de pessoas que não estão salvas nos contatos, as iniciais aparecerão até essa pessoa salvar seu número. Enquanto vocês continuarem conversando, a foto será buscada novamente a cada poucos dias.

## Remover

- Em uma Machine hospedada: toque em **Remover** ao lado do WhatsApp na página de configuração. Sua Machine se desvincula e apaga o que guardou do WhatsApp.
- No seu próprio computador: abra **Conexões**, selecione WhatsApp, toque em **Detalhes** e depois em **Desconectar**. Em seguida, desvincule-o também no celular.

## Desvincular no WhatsApp

No celular, abra o WhatsApp, vá para **Configurações**, **Dispositivos conectados**, toque na sua Machine e saia.
