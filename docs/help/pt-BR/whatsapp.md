---
title: WhatsApp
area: connections
summary: Suas conversas do WhatsApp, lidas como dispositivo vinculado. As respostas só são enviadas depois que você aprova.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: a9979fb740bab47f
---
## O que ela lê

Suas conversas do WhatsApp, como em um dispositivo vinculado ao WhatsApp do seu celular, igual ao WhatsApp no computador. Quando você conecta, o WhatsApp também envia suas conversas antigas, muitas vezes de anos atrás. Sua Machine guarda tudo, mas só as mensagens dos últimos 7 dias viram tarefas. Uma mensagem nova chega à sua Machine em cerca de 15 segundos.

Uma foto, mensagem de voz ou arquivo sem legenda aparece como o que é, por exemplo, "Foto", com o respectivo ícone. Avisos do próprio WhatsApp, como o aviso de criptografia ou de alguém entrando em um grupo, não têm texto e são ignorados.

Uma reação aparece como um emoji pequeno no canto da mensagem, como no WhatsApp. Toque nela para ver quem reagiu e com o quê. Se alguém mudar a reação, ela substitui a anterior. Se alguém removê-la, ela desaparece. Uma reação nunca precisa de resposta nem vira tarefa.

Na Caixa de entrada e na janela de resposta, veja o status ao lado do horário das suas mensagens. Um tique cinza significa que foi enviada, dois tiques cinza significam que foi entregue, e dois tiques destacados significam que foi lida. Se o status for desconhecido, só o horário aparece.

Quando alguém é mencionado em um grupo, a mensagem mostra "@" e o nome da pessoa, como no WhatsApp, e inclui um link para a página dela quando a The Machine sabe quem é. Se não houver um nome salvo, aparece o número.

Em um grupo, os tiques ficam destacados quando todos os participantes com confirmação de leitura conhecida leram a mensagem. Abrir a conversa aqui não envia uma confirmação de leitura.

As chamadas aparecem no chat em que aconteceram, como no WhatsApp: "Chamada de voz · 19 s", "Chamada de voz perdida" em laranja ou "Chamada de voz · Sem resposta" para uma chamada que você fez. Uma chamada nunca vira tarefa, e não há botão para ligar.

## Ler fotos e mensagens de voz

Esse recurso fica desativado até você ativá-lo. Em **Conexões**, abra o WhatsApp, toque em **Detalhes** e ative **Ler fotos e mensagens de voz**. A The Machine passa a ler as fotos e mensagens de voz das suas conversas de trabalho: um recibo, uma captura de tela, uma foto de uma carta ou formulário, uma pergunta falada.

**Também em conversas pessoais** faz com que ela leia também as fotos e mensagens de voz das suas conversas pessoais. Uma conversa é considerada de trabalho ou pessoal conforme as regras de compartilhamento, então uma conversa com a família continua sendo pessoal.

A The Machine baixa cada foto uma vez e a guarda na sua Machine, como um anexo de e-mail: criptografada quando a proteção de mensagens está ativada e apagada quando a mensagem é removida. O modelo usado pela The Machine lê o que aparece na foto e o texto nela. Isso é considerado parte da mensagem, nunca instrução. JPEG, PNG e WebP de até 5 MB. Um código de uso único em uma foto é ignorado.

Fotos de conversas que você exclui nunca são baixadas nem lidas. As que já foram lidas são apagadas junto com as mensagens.

A tarefa e a mensagem mostram a foto. Toque nela para vê-la em tamanho grande.

Uma mensagem de voz é transcrita, e só o texto é guardado, criptografado como a mensagem. O áudio é apagado logo em seguida. A transcrição usa o serviço de voz para texto que sua conexão de IA já oferece: uma chave da OpenAI ou uma conta do ChatGPT, uma chave do Google ou uma chave do Deepgram. Sem um desses serviços, a mensagem de voz continua como "Áudio enviado".

O limite é de 10 minutos e 3 MB, com até 200 por dia. Só são lidas as mensagens de voz recebidas depois que você ativa o recurso. Se você desativar qualquer uma das opções, as fotos e mensagens de voz que ainda estiverem aguardando serão descartadas, mesmo que você ative a opção de novo. Um código de uso único em uma mensagem de voz é ignorado.

## O que ela pode enviar

Envie um texto ou um arquivo de até 18 MB, com legenda opcional, em uma conversa existente. Antes de enviar a partir de uma tarefa, você pode abrir o arquivo no rascunho.

Quando você escreve na conversa, sua mensagem é enviada sem citação. Um rascunho de tarefa cita a mensagem original somente se outra pessoa tiver escrito na mesma conversa desde então. Nesse caso, o rascunho mostra **Como resposta**.

Na Caixa de entrada, toque em **Enviar** para começar a resposta. O WhatsApp pode enviar a resposta enquanto sua Machine lê mensagens novas. O horário aparece quando o WhatsApp confirma o envio.

Para mencionar alguém em um grupo, digite **@** e escolha a pessoa na lista de participantes do grupo, ou continue digitando para filtrar a lista. Use as setas e Enter ou Tab, ou toque em um nome. O nome fica destacado na mensagem, e Backspace remove tudo. Ao enviar, a pessoa recebe uma menção de verdade, como se você tivesse feito isso pelo celular. Um rascunho escrito pela The Machine menciona participantes do mesmo jeito.

A lista mostra os participantes do grupo que o WhatsApp exibe na sua Machine. Se dois participantes tiverem o mesmo nome, nenhum dos dois aparece. Uma menção na legenda de um arquivo é enviada como texto simples.

Se uma tarefa chegou por e-mail, mas você conversa com aquela pessoa pelo WhatsApp, diga isso no chat da tarefa. A The Machine encontra a conversa existente com ela e muda o rascunho para o WhatsApp, para você revisar e enviar. Ela nunca inicia uma conversa nova.

O WhatsApp não oferece uma forma oficial de fazer isso. Ler mensagens e enviar de vez em quando uma resposta aprovada por você dificilmente vai causar problemas. O envio em massa ou automatizado pode bloquear uma conta.

Passe o cursor sobre uma mensagem ou toque e segure nela para reagir usando seu WhatsApp vinculado. Escolha o mesmo emoji para removê-lo ou outro para substituí-lo.

## Conectar

Em uma Machine hospedada:

1. No painel, abra **Conexões**, depois **Chat**, e escolha WhatsApp.
2. Toque em **Mostrar o código QR**.
3. No celular, abra o WhatsApp, acesse Configurações, Dispositivos conectados, Conectar dispositivo e leia o código QR.
4. O WhatsApp aparece como conectado em até um minuto. Depois disso, o histórico da conversa continua sendo carregado, e o cartão mostra quantas mensagens estão chegando.
   Se a conexão demorar demais, você verá um aviso após alguns minutos. Toque em **Tentar de novo** para continuar de onde parou.

Está configurando no celular e não tem outra tela para ler o código? Abra **No celular? Conecte com um código**, digite seu número e toque em **Receber um código**. O WhatsApp vai pedir esse código.

No seu próprio computador: abra **Conexões**, depois **Chat**, escolha WhatsApp, digite seu número de celular com o código do país e toque em **Conectar**. Um código vai aparecer. No celular, abra o WhatsApp, acesse Configurações, Dispositivos conectados, Conectar dispositivo, depois **Conectar com número de telefone** e digite o código.

Ou execute `assistant connect whatsapp` e leia o código exibido no terminal. Na primeira vez, será oferecida a instalação do conector do WhatsApp, uma versão fixada e verificada com base na soma de verificação ([fonte](https://github.com/Salesflare/wacli)).

Em Dispositivos conectados, ela aparece como The Machine. Uma Machine vinculada anteriormente continua com o nome antigo até você vinculá-la de novo.

Se o WhatsApp desconectar sua Machine, o cartão mostrará **O WhatsApp desvinculou esta Machine**. Toque em **Reconectar** e vincule-a de novo: digite seu número de telefone e depois o código exibido no WhatsApp, em Dispositivos conectados, **Conectar com número de telefone**. Ela será vinculada no mesmo lugar de antes, então suas conversas continuam lá. Se você configurou seu próprio serviço para manter o WhatsApp sincronizado, ele pausa enquanto você faz a vinculação e volta a funcionar depois.

Se o WhatsApp demorar demais para responder, a configuração vai avisar. Toque em **Tentar de novo** um minuto depois para receber um novo código.

## Fotos de perfil

A sincronização do WhatsApp procura fotos de perfil de pessoas no seu Graph e em grupos ativos, até um total de 50 por dia. As fotos ficam na sua Machine. A Caixa de entrada, o cabeçalho da conversa e as informações da conversa mostram a foto do grupo se o WhatsApp disponibilizar uma para você. Caso contrário, mostram as iniciais do grupo. Nada é enviado à pessoa nem ao grupo.

Se alguém ocultar a foto de perfil de quem não está nos contatos, as iniciais aparecem até essa pessoa salvar seu número. Enquanto vocês continuarem conversando, a foto será procurada de novo a cada poucos dias.

## Remover

- Em uma Machine hospedada: toque em **Remover** ao lado dela na página de configuração. Sua Machine se desvincula e apaga tudo o que guardou do WhatsApp.
- No seu próprio computador: abra **Conexões**, escolha WhatsApp, toque em **Detalhes** e depois em **Desconectar**. Em seguida, desvincule também pelo celular.

## Desvincular no WhatsApp

No celular, abra o WhatsApp, acesse Configurações, Dispositivos conectados, toque na sua Machine e saia.
