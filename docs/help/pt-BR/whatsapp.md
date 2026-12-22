---
title: WhatsApp
area: connections
summary: Suas conversas do WhatsApp, lidas por um dispositivo vinculado. Respostas só depois da sua aprovação.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 0bc7c678d1cfc802
---
## O que é lido

Suas conversas do WhatsApp, como em um dispositivo vinculado ao WhatsApp do seu celular, como o WhatsApp no computador. Quando você conecta, o WhatsApp também envia suas conversas antigas, muitas vezes de vários anos. Sua Machine guarda tudo, mas só as mensagens dos últimos 7 dias viram tarefas. Uma nova mensagem chega à sua Machine em cerca de 15 segundos.

Uma foto, mensagem de voz ou arquivo sem legenda aparece como o que é, por exemplo, "Foto", com o ícone correspondente. Os avisos do próprio WhatsApp, como o aviso de criptografia ou de alguém entrando em um grupo, não têm texto e são ignorados.

Uma reação aparece como um emoji pequeno no canto da mensagem a que ela reage, como no WhatsApp. Toque nela para ver quem reagiu e com o quê. Se alguém mudar a reação, ela substitui a anterior. Se alguém desfizer a reação, ela desaparece. Uma reação nunca precisa de resposta e nunca vira uma tarefa.

Na Caixa de entrada e na janela de resposta, veja o indicador ao lado do horário das suas mensagens. Um tique cinza significa que a mensagem foi enviada. Dois tiques cinza significam que ela foi entregue. Dois tiques destacados significam que ela foi lida. Se não der para saber o status, só o horário aparece.

Quando alguém é mencionado em um grupo, a mensagem mostra "@" e o nome da pessoa, como no WhatsApp, e inclui um link para a página dela quando a The Machine sabe quem é. Se não houver um nome salvo, aparece o número da pessoa.

Em um grupo, os tiques ficam destacados quando todas as pessoas com confirmação de leitura conhecida leram a mensagem. Abrir a conversa aqui não envia uma confirmação de leitura.

As chamadas aparecem no chat em que aconteceram, como no WhatsApp: "Chamada de voz · 19 s", "Chamada de voz perdida" em laranja ou "Chamada de voz · Sem resposta" para uma chamada que você fez. Uma chamada nunca vira uma tarefa e não há botão para ligar.

## Ler fotos e mensagens de voz

Esse recurso fica desativado até você ativá-lo. Em **Conexões**, abra o WhatsApp, toque em **Detalhes** e ative **Ler fotos e mensagens de voz**. A The Machine vai ler as fotos e mensagens de voz nas suas conversas de trabalho, como um recibo, uma captura de tela, a foto de uma carta ou formulário ou uma pergunta falada.

**Também em conversas pessoais** também lê as fotos e mensagens de voz das suas conversas pessoais. Uma conversa é considerada de trabalho ou pessoal de acordo com o modo como o compartilhamento a reconhece. Por isso, uma conversa com a família continua sendo pessoal.

A The Machine baixa cada foto uma vez e a guarda na sua Machine, como um anexo de e-mail: criptografada quando a proteção de mensagens está ativada e apagada quando a mensagem é removida. O modelo da própria The Machine lê o que aparece na foto e o texto nela. Isso é considerado parte da mensagem, nunca instrução. JPEG, PNG e WebP de até 5 MB. Um código de uso único em uma foto é ignorado.

Fotos em conversas que você exclui nunca são baixadas nem lidas. As fotos que já foram lidas são removidas junto com as mensagens.

A tarefa e a mensagem mostram a foto. Toque nela para vê-la ampliada.

Uma mensagem de voz é transcrita, e só o texto é mantido, criptografado como a mensagem. O áudio é apagado logo depois. A transcrição usa o recurso de voz para texto que sua conexão de IA já oferece: uma chave da OpenAI ou um login do ChatGPT, uma chave do Google ou uma chave do Deepgram. Sem um deles, a mensagem de voz continua aparecendo como "Áudio enviado".

Até 10 minutos e 3 MB, no máximo 200 por dia, apenas mensagens de voz recebidas depois que você ativar o recurso. Se você desativar qualquer uma das opções, as fotos e mensagens de voz que ainda estiverem aguardando serão descartadas, mesmo que você ative a opção novamente. Um código de uso único em uma delas é ignorado.

## O que pode ser enviado

Envie um texto ou um arquivo de até 18 MB, com uma legenda opcional, para uma conversa existente. Antes de enviar um arquivo de uma tarefa, você pode abrir o arquivo no rascunho.

Ao digitar na conversa, sua mensagem é enviada sem citação. O rascunho de uma tarefa cita a mensagem original somente se outra pessoa tiver escrito na mesma conversa desde então. Nesse caso, o rascunho mostra **Como resposta**.

Na Caixa de entrada, toque em **Enviar** para começar a responder. O WhatsApp pode enviar a resposta enquanto sua Machine lê novas mensagens, e ela mostra o horário assim que o WhatsApp confirma o envio.

Para mencionar alguém em um grupo, digite **@** e escolha a pessoa na lista de membros do grupo, ou continue digitando para filtrar a lista. Use as teclas de seta e Enter ou Tab, ou toque em um nome. O nome fica destacado na sua mensagem. Backspace remove o nome inteiro. Quando você envia a mensagem, a pessoa recebe uma menção de verdade, como se fosse enviada pelo seu celular. Os rascunhos que a The Machine escreve mencionam os membros do mesmo jeito.

A lista mostra os membros do grupo que o WhatsApp exibe na sua Machine. Se dois membros tiverem o mesmo nome, nenhum deles aparece. Uma menção na legenda de um arquivo é enviada como texto simples.

Se uma tarefa chegou por e-mail, mas você conversa com a pessoa pelo WhatsApp, diga isso no chat da tarefa. A The Machine encontra a conversa existente com essa pessoa e muda o rascunho para WhatsApp, para você revisar e enviar. Ela nunca inicia uma conversa nova.

O WhatsApp não oferece uma forma oficial de fazer isso. É muito improvável que ler mensagens e enviar uma resposta ocasional aprovada por você cause problemas. Envios em massa ou automatizados podem levar ao bloqueio da conta.

Passe o cursor sobre uma mensagem ou toque nela e segure para reagir pelo seu WhatsApp vinculado. Escolha o mesmo emoji novamente para removê-lo ou escolha outro para substituí-lo.

## Conectar

Em uma Machine hospedada:

1. No painel, abra **Conexões**, depois **Chat**, e escolha WhatsApp.
2. Toque em **Mostrar o código QR**.
3. No celular, abra o WhatsApp, vá até Configurações, Dispositivos conectados, Conectar um dispositivo e escaneie o código QR.
4. O WhatsApp aparece como conectado em até um minuto. Seu histórico de conversas continua chegando depois disso, e o cartão mostra a contagem de mensagens enquanto elas chegam.
   Se a conexão demorar demais, uma mensagem vai avisar depois de alguns minutos. Toque em **Tentar de novo** para continuar de onde parou.

Está configurando no celular e não tem uma segunda tela para escanear o código? Abra **No celular? Conecte com um código**, digite seu número e toque em **Receber um código**. O WhatsApp vai pedir esse código.

No seu próprio computador: abra **Conexões**, depois **Chat**, escolha WhatsApp, digite seu número de telefone com o código do país e toque em **Conectar**. Um código vai aparecer. No celular, abra o WhatsApp, vá até Configurações, Dispositivos conectados, Conectar um dispositivo, depois **Conectar com número de telefone** e digite o código.

Ou execute `assistant connect whatsapp` e escaneie o código que aparece no terminal. Na primeira vez, o sistema oferece instalar o conector do WhatsApp, uma versão fixada e verificada com base na soma de verificação ([código-fonte](https://github.com/Salesflare/wacli)).

Em Dispositivos conectados, ela aparece como The Machine. Uma Machine vinculada antes mantém o nome antigo ali até que você a vincule novamente.

Se o WhatsApp desconectar sua Machine, o cartão vai mostrar **O WhatsApp desvinculou esta Machine**. Toque em **Reconectar** e vincule-a novamente: digite seu número de telefone e, depois, o código que aparece no WhatsApp, em Dispositivos conectados, **Conectar com número de telefone**. A Machine será vinculada no mesmo lugar de antes, então suas conversas continuam lá. Se você configurou seu próprio serviço para manter o WhatsApp sincronizado, ele é pausado durante a vinculação e reiniciado depois.

Se o WhatsApp demorar demais para responder, a configuração vai avisar. Toque em **Tentar de novo** um minuto depois para receber um novo código.

## Fotos de perfil

A sincronização do WhatsApp procura fotos de perfil de pessoas no seu Graph e em grupos ativos, até 50 por dia no total. As fotos ficam na sua Machine. A Caixa de entrada, o cabeçalho da conversa e as informações da conversa mostram a foto de um grupo quando o WhatsApp disponibiliza uma para você. Caso contrário, mostram as iniciais do grupo. Nada é enviado à pessoa ou ao grupo.

Se alguém ocultar a foto de perfil de quem não está salvo nos contatos, as iniciais aparecem até essa pessoa salvar seu número. Enquanto vocês continuarem conversando, a foto será procurada novamente a cada poucos dias.

## Remover

- Em uma Machine hospedada: toque em **Remover** ao lado do WhatsApp na página de configuração. Sua Machine se desvincula e apaga o que guardou do WhatsApp.
- No seu próprio computador: abra **Conexões**, abra o WhatsApp, toque em **Detalhes** e depois em **Desconectar**. Depois, desvincule o WhatsApp no celular também.

## Desvincular no WhatsApp

No celular, abra o WhatsApp, vá até Configurações, Dispositivos conectados, toque na sua Machine e saia.
