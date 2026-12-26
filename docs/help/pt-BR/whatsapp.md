---
title: WhatsApp
area: connections
summary: Seus chats do WhatsApp, lidos como dispositivo conectado. As respostas só são enviadas depois que você aprova.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, machine/sources/whatsapp_images.py, machine/sources/whatsapp_hd.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 8549be5d91b5a0dc
---
## O que é lido

Seus chats do WhatsApp, como em um dispositivo conectado ao WhatsApp do seu celular, igual ao WhatsApp no computador. Quando você conecta, o WhatsApp também envia seus chats antigos, muitas vezes de vários anos. Sua Machine guarda tudo, mas só as mensagens dos últimos 7 dias viram tarefas. Uma nova mensagem chega à sua Machine em cerca de 15 segundos.

Uma foto, mensagem de voz ou arquivo sem legenda aparece identificado pelo que é, como "Foto", com o ícone correspondente. Avisos do próprio WhatsApp, como o aviso de criptografia ou a entrada de alguém em um grupo, não têm texto e são ignorados.

Uma foto ou um vídeo enviado em HD é uma mensagem só, como no WhatsApp, e a foto aparece na versão em alta resolução. Uma foto antiga em HD ainda pode aparecer duas vezes. Depois que as duas versões aparecerem na tela, elas viram uma só na próxima vez que você abrir o chat.

Uma reação aparece como um emoji pequeno no canto da mensagem, como no WhatsApp. Toque nela para ver quem reagiu e com qual emoji. Se alguém mudar a reação, ela substitui a anterior. Se alguém desfizer a reação, ela desaparece. Uma reação nunca precisa de resposta e nunca vira uma tarefa.

Na Caixa de entrada e na janela de resposta, veja o status ao lado do horário das suas mensagens. Um tique cinza significa que a mensagem foi enviada, dois tiques cinza significam que foi entregue e dois tiques destacados significam que foi lida. Se o status for desconhecido, só o horário aparece.

Quando alguém é mencionado em um grupo, a mensagem mostra "@" e o nome da pessoa, como no WhatsApp, e leva à página dela se a The Machine souber quem é. Se o nome não estiver salvo, aparece o número.

Em um grupo, os tiques ficam destacados quando todas as pessoas com confirmação de leitura conhecida tiverem lido a mensagem. Abrir a conversa aqui não envia uma confirmação de leitura.

As chamadas aparecem no chat em que aconteceram, como no WhatsApp: "Chamada de voz · 19 s", "Chamada de voz perdida" em laranja ou "Chamada de voz · Sem resposta" para uma chamada que você fez. Uma chamada nunca vira uma tarefa, e não há botão para ligar.

## Ler fotos e mensagens de voz

Esse recurso fica desativado até você ativá-lo. Em **Conexões**, abra o WhatsApp, toque em **Detalhes** e ative **Ler fotos e mensagens de voz**. A The Machine passa a ler as fotos e mensagens de voz dos seus chats de trabalho: um comprovante, uma captura de tela, uma foto de uma carta ou formulário ou uma pergunta falada.

**Também em conversas pessoais** permite ler também as mensagens dos seus chats pessoais. Um chat é considerado de trabalho ou pessoal da mesma forma que no compartilhamento, então um chat com a família continua sendo pessoal.

A The Machine baixa cada foto uma vez e a mantém na sua Machine como um anexo de e-mail: criptografada quando a proteção de mensagens está ativada e excluída quando a mensagem é apagada. O modelo da própria The Machine lê o que aparece na foto e o texto nela. Isso é considerado parte da mensagem, nunca uma instrução. JPEG, PNG e WebP de até 5 MB. Um código de uso único em uma foto é ignorado.

Fotos em chats que você excluiu da leitura nunca são baixadas nem lidas. As que já foram lidas são excluídas junto com as mensagens.

A tarefa e a mensagem mostram a foto. Toque nela para vê-la em tamanho grande.

Uma mensagem de voz é transcrita: a mensagem mostra a duração, **Transcrição** e o que foi dito. Só o texto é mantido, criptografado como a mensagem. O áudio é excluído logo depois. A transcrição usa o serviço de fala para texto que sua conexão de IA já tem: uma chave da OpenAI ou um login do ChatGPT, uma chave do Google ou uma chave do Deepgram. Sem nenhum deles, a mensagem de voz continua como "Áudio enviado".

Se a The Machine não usar mais o OpenClaw, a transcrição será feita por um modelo de fala para texto que você configurar. Se não houver um, sua Machine faz a transcrição e a gravação nunca sai dela.

Com a IA incluída, suas mensagens de voz são enviadas ao Microsoft Azure OpenAI para serem transcritas, assim como o texto das suas mensagens. Elas contam para o uso do mês, até um quarto do total. As solicitações também podem ser processadas fora da UE.

O limite é de 10 minutos e 3 MB, com até 200 por dia. Só são incluídas as mensagens de voz recebidas depois que você ativa o recurso. Se você desativar qualquer uma das opções, as fotos e mensagens de voz que ainda estiverem aguardando serão descartadas, mesmo que você ative a opção novamente. Um código de uso único em uma delas é ignorado.

## O que ela pode enviar

Envie um texto ou um arquivo de até 18 MB, com legenda opcional, para um chat existente. Antes de enviar um arquivo a partir de uma tarefa, você pode abri-lo no rascunho.

Quando você digita na conversa, sua mensagem é enviada sem citação. O rascunho de uma tarefa cita a mensagem original somente se outra pessoa tiver escrito no mesmo chat desde então. Nesse caso, o rascunho mostra **Como resposta**.

Na Caixa de entrada, toque em **Enviar** para iniciar a resposta. O WhatsApp pode enviar enquanto sua Machine lê novas mensagens. A resposta mostra o horário assim que o WhatsApp confirma o envio.

Para mencionar alguém em um grupo, digite **@** e escolha a pessoa na lista de membros do grupo, ou continue digitando para filtrar a lista. Use as teclas de seta e Enter ou Tab, ou toque em um nome. O nome fica destacado na mensagem, e a tecla Backspace remove o nome inteiro. Quando você envia a mensagem, a pessoa recebe uma menção de verdade, como se você tivesse feito isso pelo celular. Quando a The Machine escreve um rascunho, ela menciona os membros da mesma forma.

A lista mostra os membros do grupo que o WhatsApp exibe na sua Machine. Se dois membros tiverem o mesmo nome, nenhum deles aparece. Uma menção na legenda de um arquivo é enviada como texto simples.

Se uma tarefa chegou por e-mail, mas você conversa com a pessoa pelo WhatsApp, diga isso no chat da tarefa. A The Machine encontra o chat existente com essa pessoa e muda o rascunho para WhatsApp, para você revisar e enviar. Ela nunca inicia um chat novo.

O WhatsApp não oferece uma forma oficial de fazer isso. É muito improvável que ler mensagens e enviar respostas ocasionais aprovadas por você cause problemas. Envios em massa ou automatizados podem fazer com que a conta seja bloqueada.

Passe o cursor sobre uma mensagem ou mantenha o dedo pressionado para reagir pelo seu WhatsApp conectado. Escolha o mesmo emoji de novo para removê-lo ou escolha outro para substituí-lo.

## Conectar

Em uma Machine hospedada:

1. No painel, abra **Conexões**, depois **Chat** e escolha WhatsApp.
2. Toque em **Mostrar o código QR**.
3. No celular, abra o WhatsApp, acesse Configurações, Dispositivos conectados, Conectar um dispositivo e escaneie o código QR.
4. Em até um minuto, o WhatsApp aparece como conectado. O histórico de chats continua sendo carregado depois disso, e o cartão mostra a quantidade de mensagens enquanto isso acontece.
   Se a conexão demorar, uma mensagem será exibida depois de alguns minutos. Toque em **Tentar de novo** para continuar de onde parou.

Está configurando no celular e não tem uma segunda tela para escanear o código? Abra **No celular? Conecte com um código**, digite seu número e toque em **Receber um código**. O WhatsApp vai pedir esse código.

No seu próprio computador: abra **Conexões**, depois **Chat**, escolha WhatsApp, digite seu número de telefone com o código do país e toque em **Conectar**. Um código será exibido. No celular, abra o WhatsApp, acesse Configurações, Dispositivos conectados, Conectar um dispositivo, toque em **Conectar com número de telefone** e digite o código.

Ou execute `assistant connect whatsapp` e escaneie o código exibido no terminal. Na primeira vez, será oferecida a instalação do conector do WhatsApp, uma versão fixada e verificada com a soma de verificação ([código-fonte](https://github.com/Salesflare/wacli)).

Em Dispositivos conectados, ela aparece como The Machine. Uma Machine conectada anteriormente mantém o nome antigo nessa lista até você conectá-la de novo.

Se o WhatsApp desconectar sua Machine, o cartão mostrará **O WhatsApp desvinculou esta Machine**. Toque em **Reconectar** e conecte de novo: digite seu número de telefone e depois o código exibido no WhatsApp, em Dispositivos conectados, **Conectar com número de telefone**. A conexão será feita no mesmo lugar de antes, então seus chats serão mantidos. Se você configurou seu próprio serviço para manter o WhatsApp sincronizado, ele será pausado enquanto você conecta e retomado depois.

Se o WhatsApp demorar demais para responder, uma mensagem será exibida durante a configuração. Toque em **Tentar de novo** um minuto depois para receber um novo código.

## Fotos de perfil

A sincronização do WhatsApp procura fotos de perfil das pessoas no seu Graph e dos grupos ativos, até o limite total de 50 por dia. As fotos ficam na sua Machine. A Caixa de entrada, o cabeçalho da conversa e as informações da conversa mostram a foto de um grupo se o WhatsApp disponibilizar uma. Caso contrário, mostram as iniciais do grupo. Nada é enviado à pessoa nem ao grupo.

Se alguém ocultar a foto de perfil para pessoas que não estão nos contatos, as iniciais serão exibidas até que essa pessoa salve seu número. Enquanto vocês continuarem conversando, a foto será procurada de novo a cada poucos dias.

## Remover

- Em uma Machine hospedada: toque em **Remover** ao lado do WhatsApp na página de configuração. Sua Machine se desconecta e exclui o que guardou do WhatsApp.
- No seu próprio computador: abra **Conexões**, escolha WhatsApp, toque em **Detalhes** e depois em **Desconectar**. Em seguida, desconecte também pelo celular.

## Desconectar pelo WhatsApp

No celular, abra o WhatsApp, acesse Configurações, Dispositivos conectados, toque na sua Machine e saia da conta.
