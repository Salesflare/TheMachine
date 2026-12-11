---
title: WhatsApp
area: connections
summary: Seus chats do WhatsApp, lidos como dispositivo vinculado. As respostas só são enviadas depois da sua aprovação.
covers: connector:whatsapp
code: onboarding.py, whatsapp_setup.py, next_actions.py, whatsapp_images.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 666d8f17b34cd80f
---
## O que ela lê

Seus chats do WhatsApp, como dispositivo vinculado ao WhatsApp do seu celular, assim como o WhatsApp no computador. Quando você conecta sua Machine, o WhatsApp também envia seus chats antigos, muitas vezes de vários anos. Sua Machine guarda tudo, mas só as mensagens dos últimos 7 dias viram tarefas. Uma nova mensagem chega à sua Machine em cerca de 15 segundos.

Uma foto, mensagem de voz ou arquivo sem legenda aparece como o que é, por exemplo, "Foto", com o respectivo ícone. Os avisos do próprio WhatsApp, como o aviso de criptografia ou de alguém entrando em um grupo, não têm texto e são ignorados.

Uma reação aparece como um emoji pequeno no canto da mensagem à qual ela reage, como no WhatsApp. Toque nela para ver quem reagiu e com qual emoji. Se uma reação mudar, ela substitui a anterior. Se for removida, desaparece. Uma reação nunca precisa de resposta e nunca vira uma tarefa.

Na Caixa de entrada e na janela de resposta, veja ao lado do horário das suas mensagens. Um tique cinza significa que a mensagem foi enviada, dois tiques cinza significam que foi entregue, e dois tiques azuis significam que foi lida. Se o status for desconhecido, só o horário aparece.

Em um grupo, os tiques ficam azuis quando todas as pessoas com confirmação de leitura conhecida já leram a mensagem. Abrir a conversa aqui não envia uma confirmação de leitura.

As chamadas aparecem no chat em que aconteceram, como no WhatsApp: "Chamada de voz · 19 s", "Chamada de voz perdida" em laranja ou "Chamada de voz · Sem resposta" para uma chamada que você fez. Uma chamada nunca vira uma tarefa, e não há botão para ligar.

## Ler fotos e mensagens de voz

Esse recurso fica desativado até você ativá-lo. Em **Conexões**, abra o WhatsApp, toque em **Detalhes** e ative **Ler fotos e mensagens de voz**. Assim, The Machine lê as fotos e mensagens de voz dos seus chats de trabalho: um comprovante, uma captura de tela, a foto de uma carta ou formulário, uma pergunta falada.

**Também em conversas pessoais** também lê as fotos e mensagens de voz dos seus chats pessoais. A forma como o compartilhamento classifica um chat como profissional ou pessoal determina essa classificação. Por isso, um chat com a família continua sendo pessoal.

The Machine baixa cada foto uma vez e a mantém na sua Machine como um anexo de e-mail: criptografada quando a proteção de mensagens está ativada e excluída quando a mensagem é removida. O modelo da própria The Machine lê o que aparece na foto e o texto nela. Isso é considerado parte da mensagem, nunca instrução. JPEG, PNG e WebP de até 5 MB. Um código de uso único em uma foto é ignorado.

Fotos de chats que você excluiu nunca são baixadas nem lidas. As que já foram lidas são removidas junto com as mensagens.

A tarefa e a mensagem mostram a foto. Toque nela para vê-la em tamanho maior.

Uma mensagem de voz é transcrita, e só o texto é mantido, criptografado como a mensagem. O áudio é excluído logo depois. A transcrição usa a opção de conversão de voz em texto que sua conexão de IA já tem: uma chave da OpenAI ou um login do ChatGPT, uma chave do Google ou uma chave da Deepgram. Sem uma dessas opções, a mensagem de voz fica como "Áudio enviado".

Até 10 minutos e 3 MB, 200 por dia, apenas mensagens de voz recebidas depois que você ativar o recurso. Se você desativar qualquer uma das opções, as fotos e mensagens de voz que ainda estiverem aguardando serão descartadas, mesmo que você ative o recurso novamente. Um código de uso único em uma delas é ignorado.

## O que ela pode enviar

Envie um texto ou um arquivo de até 18 MB, com uma legenda opcional, para um chat existente. Antes de enviar algo de uma tarefa, você pode abrir o arquivo do rascunho.

Ao digitar na conversa, sua mensagem é enviada sem citação. Um rascunho de tarefa cita a mensagem original apenas se outra pessoa tiver escrito no mesmo chat desde então. Nesse caso, o rascunho mostra **Como resposta**.

Na Caixa de entrada, toque em **Enviar** para começar a resposta. O WhatsApp pode enviar enquanto sua Machine lê novas mensagens. A resposta mostra o horário quando o WhatsApp confirma o envio.

Se uma tarefa chegar por e-mail, mas você conversar com essa pessoa pelo WhatsApp, avise no chat da tarefa. The Machine encontra o chat existente com a pessoa e muda o rascunho para WhatsApp, para você conferir e enviar. Ela nunca inicia um chat novo.

O WhatsApp não oferece uma forma oficial de fazer isso. Ler mensagens e enviar ocasionalmente uma resposta aprovada por você dificilmente causa problemas. O envio em massa ou automatizado pode fazer com que uma conta seja bloqueada.

## Conectar

Em uma Machine hospedada:

1. No painel, abra **Conexões**, depois **Chat**, e escolha WhatsApp.
2. Toque em **Mostrar o código QR**.
3. No celular, abra o WhatsApp, vá para Configurações, Dispositivos conectados, Conectar um dispositivo e escaneie o código QR.
4. Em até um minuto, o WhatsApp aparece como conectado. Seu histórico de chats continua chegando depois disso, e o cartão mostra a quantidade de mensagens enquanto elas chegam.
   Se a conexão demorar demais, uma mensagem será exibida após alguns minutos. Toque em **Tentar de novo** para continuar de onde parou.

Configurando no celular, sem outra tela para escanear? Abra **No celular? Conecte com um código**, informe seu número e toque em **Receber um código**. O WhatsApp pedirá esse código.

No seu próprio computador: abra **Conexões**, depois **Chat**, escolha WhatsApp, informe seu número de telefone com o código do país e toque em **Conectar**. Um código será exibido. No celular, abra o WhatsApp, vá para Configurações, Dispositivos conectados, Conectar um dispositivo, depois **Conectar com número de telefone** e informe o código.

Ou execute `assistant connect whatsapp` e escaneie o código exibido no terminal. Na primeira vez, a opção para instalar o conector do WhatsApp é oferecida. A versão fixada é verificada pela soma de verificação ([código-fonte](https://github.com/Salesflare/wacli)).

Em Dispositivos conectados, ela aparece como The Machine. Uma Machine conectada anteriormente mantém o nome antigo até que você a conecte novamente.

Se o WhatsApp desconectar sua Machine, o cartão mostrará **O WhatsApp desvinculou esta Machine**. Toque em **Reconectar** e conecte-a novamente: informe seu número de telefone e o código exibido no WhatsApp, em Dispositivos conectados, **Conectar com número de telefone**. Ela será conectada no mesmo lugar de antes, então seus chats continuarão lá. Se você configurou seu próprio serviço para manter o WhatsApp sincronizado, ele será pausado durante a conexão e retomado depois.

Se o WhatsApp demorar demais para responder, uma mensagem será exibida durante a configuração. Toque em **Tentar de novo** um minuto depois para receber um novo código.

## Fotos de perfil

A sincronização do WhatsApp procura fotos de perfil de pessoas no seu Graph e de grupos ativos, até 50 por dia no total. As fotos ficam na sua Machine. A Caixa de entrada, o cabeçalho da conversa e as informações da conversa mostram a foto de um grupo se o WhatsApp disponibilizar essa foto para você. Caso contrário, mostram as iniciais do grupo. Nada é enviado para a pessoa ou para o grupo.

## Remover

- Em uma Machine hospedada: toque em **Remover** ao lado dela na página de configuração. Sua Machine se desvincula e exclui o que guardou do WhatsApp.
- No seu próprio computador: abra **Conexões**, escolha WhatsApp, toque em **Detalhes** e depois em **Desconectar**. Em seguida, desvincule também pelo celular.

## Desvincular no WhatsApp

No celular, abra o WhatsApp, vá para Configurações, Dispositivos conectados, toque na sua Machine e saia.
