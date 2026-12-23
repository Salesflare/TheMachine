---
title: WhatsApp
area: connections
summary: Suas conversas do WhatsApp, lidas como dispositivo conectado. As respostas só são enviadas depois que você aprova.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: f2f0ede5e9f022d6
---
## O que ele lê

Suas conversas do WhatsApp, como dispositivo conectado ao WhatsApp do seu celular, igual ao WhatsApp no computador. Quando você conecta, o WhatsApp também envia suas conversas antigas, muitas vezes de vários anos. Sua Machine guarda tudo, mas só as mensagens dos últimos 7 dias viram tarefas. Uma nova mensagem chega à sua Machine em cerca de 15 segundos.

Uma foto, mensagem de voz ou arquivo sem legenda aparece identificado como tal, por exemplo, "Foto", com o ícone correspondente. Avisos do próprio WhatsApp, como o aviso de criptografia ou a entrada de alguém em um grupo, não têm texto e são ignorados.

Uma reação aparece como um emoji pequeno no canto da mensagem à qual ela reage, como no WhatsApp. Toque nele para ver quem reagiu e com qual emoji. Se alguém mudar a reação, ela substitui a anterior. Se alguém remover uma reação, ela desaparece. Uma reação nunca precisa de resposta e nunca vira uma tarefa.

Na Caixa de entrada e na janela de resposta, veja o status ao lado do horário das suas mensagens. Um tique cinza significa que a mensagem foi enviada, dois tiques cinza significam que foi entregue, e dois tiques destacados significam que foi lida. Se o status for desconhecido, só o horário aparece.

Quando alguém é marcado em um grupo, a mensagem mostra "@" e o nome da pessoa, como no WhatsApp, e leva à página dela se a The Machine souber quem ela é. Se não houver um nome salvo, aparece o número.

Em um grupo, os tiques ficam destacados quando todas as pessoas com confirmação de leitura conhecida tiverem lido a mensagem. Abrir a conversa aqui não envia uma confirmação de leitura.

As ligações aparecem no chat em que aconteceram, como no WhatsApp: "Ligação de voz · 19 s", "Ligação de voz perdida" em laranja ou "Ligação de voz · Sem resposta" para uma ligação que você fez. Uma ligação nunca vira tarefa e não há botão para ligar.

## Ler fotos e mensagens de voz

Esse recurso fica desativado até você ativá-lo. Em **Conexões**, abra o WhatsApp, toque em **Detalhes** e ative **Ler fotos e mensagens de voz**. Assim, a The Machine lê as fotos e mensagens de voz nas suas conversas de trabalho: um recibo, uma captura de tela, a foto de uma carta ou formulário, uma pergunta falada.

**Também em conversas pessoais** também lê as fotos e mensagens de voz das suas conversas pessoais. Uma conversa é considerada de trabalho ou pessoal com base no compartilhamento. Por isso, uma conversa com a família continua sendo pessoal.

A The Machine baixa cada foto uma vez e a mantém na sua Machine, como um anexo de e-mail: criptografada quando a proteção de mensagens está ativada e excluída quando a mensagem é removida. O modelo próprio da The Machine lê o que aparece na foto e o texto nela. Isso é considerado parte da mensagem, nunca instruções. São aceitos arquivos JPEG, PNG e WebP de até 5 MB. Um código de uso único em uma foto é ignorado.

Fotos de conversas que você exclui nunca são baixadas nem lidas. As que já foram lidas são removidas junto com as mensagens.

A tarefa e a mensagem mostram a foto. Toque nela para vê-la ampliada.

Uma mensagem de voz é transcrita: a mensagem mostra a duração, **Transcrição** e o que foi dito. Só o texto é mantido, criptografado como a mensagem. O áudio é excluído logo depois. A transcrição usa o recurso de fala para texto que sua conexão de IA já oferece: uma chave da OpenAI ou uma conta do ChatGPT, uma chave do Google ou uma chave do Deepgram. Sem uma dessas opções, a mensagem de voz aparece como "Áudio enviado".

No plano com IA incluída, suas mensagens de voz são enviadas ao Microsoft Azure OpenAI para serem transcritas, assim como o texto das suas mensagens. Elas contam para o uso mensal, até um quarto do limite. As solicitações também podem ser processadas fora da UE.

O limite é de 10 minutos e 3 MB por mensagem, e 200 por dia. Só são processadas mensagens de voz recebidas depois que você ativa o recurso. Se você desativar qualquer uma das opções, as fotos e mensagens de voz que ainda estiverem aguardando são descartadas, mesmo que você ative a opção de novo. Um código de uso único em uma mensagem de voz é ignorado.

## O que pode enviar

Envie um texto ou um arquivo de até 18 MB, com legenda opcional, para uma conversa existente. Antes de enviar um arquivo de uma tarefa, você pode abri-lo pelo rascunho.

Quando você digita na conversa, sua mensagem é enviada sem citação. O rascunho de uma tarefa só cita a mensagem original se outra pessoa tiver escrito na mesma conversa desde então. Nesse caso, o rascunho mostra **Como resposta**.

Na Caixa de entrada, toque em **Enviar** para começar a responder. O WhatsApp pode enviar a mensagem enquanto sua Machine lê novas mensagens. A resposta mostra o horário assim que o WhatsApp confirma o envio.

Para marcar alguém em um grupo, digite **@** e escolha a pessoa na lista de membros do grupo, ou continue digitando para filtrar a lista. Use as setas e Enter ou Tab, ou toque em um nome. O nome fica destacado na mensagem. Pressione Backspace para removê-lo por completo. Quando você envia a mensagem, a pessoa recebe uma marcação de verdade, como se tivesse sido feita pelo celular. Um rascunho escrito pela The Machine marca os membros da mesma forma.

A lista mostra os membros do grupo que o WhatsApp exibe na sua Machine. Se dois membros tiverem o mesmo nome, nenhum deles aparece. Uma marcação na legenda de um arquivo é enviada como texto simples.

Se uma tarefa chegou por e-mail, mas você conversa com a pessoa pelo WhatsApp, avise no chat da tarefa. A The Machine encontra sua conversa existente com a pessoa e muda o rascunho para o WhatsApp, para você revisar e enviar. Ela nunca começa uma conversa nova.

O WhatsApp não oferece uma forma oficial de fazer isso. Ler mensagens e enviar uma resposta ocasional que você aprovou dificilmente vai causar problemas. O envio em massa ou automatizado pode fazer com que uma conta seja bloqueada.

Passe o cursor sobre uma mensagem ou mantenha-a pressionada para reagir usando seu WhatsApp conectado. Escolha o mesmo emoji de novo para removê-lo ou escolha outro para substituí-lo.

## Conectar

Em uma Machine hospedada:

1. No painel, abra **Conexões**, depois **Chat**, e escolha WhatsApp.
2. Toque em **Mostrar o código QR**.
3. No celular, abra o WhatsApp, vá para Configurações, Dispositivos conectados, Conectar um dispositivo e escaneie o código QR.
4. O WhatsApp aparecerá como conectado em até um minuto. O histórico das conversas continuará sendo carregado depois disso, e o cartão mostrará a contagem de mensagens enquanto isso acontece.
   Se a conexão demorar demais, uma mensagem avisará depois de alguns minutos. Toque em **Tentar de novo** para continuar de onde parou.

Está configurando pelo celular, sem uma segunda tela para escanear? Abra **No celular? Conecte com um código**, digite seu número e toque em **Receber um código**. O WhatsApp vai pedir esse código.

No seu próprio computador: abra **Conexões**, depois **Chat**, escolha WhatsApp, digite seu número de telefone com o código do país e toque em **Conectar**. Um código vai aparecer. No celular, abra o WhatsApp, vá para Configurações, Dispositivos conectados, Conectar um dispositivo e toque em **Conectar com número de telefone**. Depois, digite o código.

Ou execute `assistant connect whatsapp` e escaneie o código exibido no terminal. Na primeira vez, será oferecida a instalação do conector do WhatsApp, uma versão fixada e verificada pelo checksum ([código-fonte](https://github.com/Salesflare/wacli)).

Em Dispositivos conectados, ela aparece como The Machine. Uma Machine conectada anteriormente mantém o nome antigo até você conectá-la de novo.

Se o WhatsApp desconectar sua Machine, o cartão mostrará **O WhatsApp desvinculou esta Machine**. Toque em **Reconectar** e conecte-a novamente: digite seu número de telefone e, depois, o código exibido no WhatsApp em Dispositivos conectados, **Conectar com número de telefone**. A conexão será feita no mesmo lugar de antes, então suas conversas continuarão lá. Se você configurou seu próprio serviço para manter o WhatsApp sincronizado, ele será pausado durante a conexão e retomado depois.

Se o WhatsApp demorar demais para responder, a configuração vai avisar. Toque em **Tentar de novo** um minuto depois para gerar um novo código.

## Fotos de perfil

A sincronização do WhatsApp procura fotos de perfil de pessoas no seu Graph e em grupos ativos, até um total de 50 por dia. As fotos ficam na sua Machine. A Caixa de entrada, o cabeçalho da conversa e as informações da conversa mostram a foto de um grupo se o WhatsApp disponibilizar uma para você. Caso contrário, mostram as iniciais do grupo. Nada é enviado para a pessoa ou o grupo.

Se alguém ocultar a foto de perfil para quem não está nos contatos, as iniciais vão aparecer até a pessoa salvar seu número. Enquanto vocês continuarem conversando, a foto será procurada novamente a cada poucos dias.

## Remover

- Em uma Machine hospedada: toque em **Remover** ao lado do WhatsApp na página de configuração. Sua Machine se desconecta e exclui tudo o que guardou do WhatsApp.
- No seu próprio computador: abra **Conexões**, escolha WhatsApp, toque em **Detalhes** e depois em **Desconectar**. Depois, desconecte também pelo celular.

## Desconectar pelo WhatsApp

No celular, abra o WhatsApp, vá para Configurações e Dispositivos conectados, toque na sua Machine e desconecte-a.
