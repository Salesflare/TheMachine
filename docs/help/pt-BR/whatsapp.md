---
title: WhatsApp
area: connections
summary: Seus chats do WhatsApp, lidos como em um aparelho conectado. As respostas só são enviadas depois da sua aprovação.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 7d84c2c914ba7be6
---
## O que ela lê

Seus chats do WhatsApp, como em um aparelho conectado ao WhatsApp do seu celular, assim como o WhatsApp no computador. Quando você conecta, o WhatsApp também envia seus chats antigos, muitas vezes de vários anos. Sua Machine guarda tudo, mas só as mensagens dos últimos 7 dias viram tarefas. Uma nova mensagem chega à sua Machine em cerca de 15 segundos.

Uma foto, mensagem de voz ou arquivo sem legenda aparece como o que é, por exemplo, "Foto", com o ícone correspondente. Avisos do próprio WhatsApp, como o aviso sobre criptografia ou sobre alguém entrando em um grupo, não têm texto e ficam de fora.

Uma reação aparece como um emoji pequeno no canto da mensagem correspondente, como no WhatsApp. Toque nela para ver quem reagiu e com qual emoji. Se alguém mudar uma reação, ela substitui a anterior. Se alguém desfizer uma reação, ela desaparece. Uma reação nunca precisa de resposta e nunca vira uma tarefa.

Na Caixa de entrada e na janela de resposta, veja o que aparece ao lado do horário nas suas mensagens. Um tique cinza significa que foi enviada, dois tiques cinza significam que foi entregue e dois tiques destacados significam que foi lida. Se o status for desconhecido, só o horário aparece.

Em um grupo, os tiques ficam destacados quando todas as pessoas com confirmação de leitura conhecida tiverem lido a mensagem. Abrir a conversa aqui não envia uma confirmação de leitura.

As chamadas aparecem no chat em que aconteceram, como no WhatsApp: "Chamada de voz · 19 s", "Chamada de voz perdida" em laranja ou "Chamada de voz · Sem resposta" para uma chamada que você fez. Uma chamada nunca vira tarefa e não há botão para ligar.

## Ler fotos e mensagens de voz

Esse recurso fica desativado até você ativá-lo. Em **Conexões**, abra o WhatsApp, toque em **Detalhes** e ative **Ler fotos e mensagens de voz**. Assim, The Machine lê fotos e mensagens de voz nos seus chats de trabalho: um recibo, uma captura de tela, a foto de uma carta ou formulário, uma pergunta falada.

**Também em conversas pessoais** também permite ler fotos e mensagens de voz nos seus chats pessoais. Um chat é considerado de trabalho ou pessoal conforme as configurações de compartilhamento. Por isso, um chat com a família continua sendo pessoal.

The Machine baixa cada foto uma vez e a mantém na sua Machine, como um anexo de e-mail: criptografada quando a proteção de mensagens está ativada e excluída quando a mensagem é removida. O modelo da própria The Machine lê o que aparece na foto e o texto nela. Isso é considerado parte da mensagem, nunca uma instrução. JPEG, PNG e WebP de até 5 MB. Um código de uso único em uma foto fica de fora.

Fotos em chats que você excluiu nunca são baixadas nem lidas. As que já foram lidas são removidas junto com as mensagens.

A tarefa e a mensagem mostram a foto. Toque nela para vê-la em tamanho grande.

Uma mensagem de voz é transcrita, e só o texto é mantido, criptografado como a mensagem. O áudio é excluído logo depois. A transcrição usa a conexão de IA que você já tem para converter fala em texto: uma chave da OpenAI ou um login do ChatGPT, uma chave do Google ou uma chave do Deepgram. Sem uma dessas opções, a mensagem de voz continua aparecendo como "Áudio enviado".

Até 10 minutos e 3 MB, 200 por dia. Só são incluídas mensagens de voz recebidas depois que você ativa o recurso. Se você desativar qualquer uma das opções, as fotos e mensagens de voz que ainda estiverem aguardando serão descartadas, mesmo que você ative a opção de novo. Um código de uso único em uma delas fica de fora.

## O que ela pode enviar

Um texto ou um arquivo com legenda opcional, para um chat existente, só depois que você aprovar o envio na tarefa. Antes do envio, a tarefa mostra o arquivo e você pode abri-lo. O arquivo pode ter até 18 MB. Uma resposta à mensagem do WhatsApp que originou uma tarefa cita essa mensagem quando alguém enviou outra depois dela ou quando ela está em um grupo. O rascunho mostra **Como resposta**.

Se uma tarefa chegou por e-mail, mas você conversa com a pessoa pelo WhatsApp, diga isso no chat da tarefa. The Machine encontra o chat existente com essa pessoa e muda o rascunho para WhatsApp, para você revisar e enviar. Ela nunca inicia um chat novo.

O WhatsApp não oferece uma forma oficial de fazer isso. É muito improvável que a leitura e uma resposta ocasional aprovada por você causem problemas. O envio em massa ou automatizado pode levar ao bloqueio da conta.

## Conectar

Em uma Machine hospedada:

1. No painel, abra **Conexões**, depois **Chat**, e escolha WhatsApp.
2. Toque em **Mostrar o código QR**.
3. No celular, abra Configurações no WhatsApp, toque em Aparelhos conectados, Conectar um aparelho e escaneie o código QR.
4. O WhatsApp aparecerá como conectado em até um minuto. O histórico dos seus chats continuará sendo carregado, e o cartão mostrará a contagem de mensagens durante o processo.
   Se a conexão demorar demais, uma mensagem avisará depois de alguns minutos. Toque em **Tentar de novo** para continuar de onde parou.

Está configurando no celular e não tem outra tela para escanear o código? Abra **No celular? Conecte com um código**, digite seu número e toque em **Receber um código**. O WhatsApp pedirá esse código.

No seu próprio computador: abra **Conexões**, depois **Chat**, escolha WhatsApp, digite seu número com o código do país e toque em **Conectar**. Um código será exibido. No celular, abra Configurações no WhatsApp, toque em Aparelhos conectados, Conectar um aparelho e depois em **Conectar com número de telefone**, e digite o código.

Ou execute `assistant connect whatsapp` e escaneie o código exibido no terminal. Na primeira vez, será oferecida a instalação do conector do WhatsApp, uma versão fixada e verificada com base na soma de verificação ([código-fonte](https://github.com/Salesflare/wacli)).

Em Aparelhos conectados, ela aparece como The Machine. Uma Machine conectada anteriormente mantém o nome antigo até você conectá-la de novo.

Se o WhatsApp desconectar sua Machine, o cartão mostrará **O WhatsApp desvinculou esta Machine**. Toque em **Reconectar** e conecte-a de novo: digite seu número e o código exibido no WhatsApp em Aparelhos conectados, **Conectar com número de telefone**. Ela será conectada no mesmo lugar de antes, então seus chats serão mantidos. Se você configurou seu próprio serviço para manter o WhatsApp sincronizado, ele será pausado enquanto você conecta e retomado depois.

Se o WhatsApp demorar demais para responder, uma mensagem será exibida durante a configuração. Toque em **Tentar de novo** um minuto depois para receber um novo código.

## Fotos

A sincronização do WhatsApp procura fotos de pessoas no seu Graph e de grupos ativos, até um total de 50 por dia. As fotos ficam na sua Machine. A Caixa de entrada, o cabeçalho da conversa e as informações da conversa mostram a foto do grupo, se o WhatsApp disponibilizar uma para você. Caso contrário, mostram as iniciais do grupo. Nada é enviado à pessoa ou ao grupo.

## Remover

- Em uma Machine hospedada: toque em **Remover** ao lado dela na página de configuração. Sua Machine se desvincula e exclui o que guardou do WhatsApp.
- No seu próprio computador: abra **Conexões**, depois WhatsApp e **Detalhes**, e toque em **Desconectar**. Em seguida, desvincule também no celular.

## Desvincular no WhatsApp

No celular, abra Configurações no WhatsApp, toque em Aparelhos conectados, selecione sua Machine e saia.
