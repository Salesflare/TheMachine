---
title: WhatsApp
area: connections
summary: Suas conversas do WhatsApp, lidas como dispositivo conectado. As respostas só são enviadas depois da sua aprovação.
covers: connector:whatsapp
code: onboarding.py, machine/setup/whatsapp_setup.py, next_actions.py, machine/sources/whatsapp_images.py, machine/sources/whatsapp_hd.py
site: Show the QR code, Get a code, On your phone? Link with a code instead, Remove
translated: 31b7e030be9a38ba
---
## O que ela lê

Suas conversas do WhatsApp, como dispositivo conectado ao WhatsApp do seu celular, igual ao WhatsApp no computador. Quando você conecta, o WhatsApp também envia suas conversas antigas, muitas vezes de anos atrás. Sua Machine guarda tudo, mas só as mensagens dos últimos 7 dias viram tarefas. Uma mensagem nova chega à sua Machine em cerca de 15 segundos.

Ela começa como **Pessoal**. Se você usa o celular para trabalhar, escolha **Trabalho** e informe o nome da empresa. Saiba mais em [Trabalho ou pessoal](connections.md#work-or-personal).

Uma foto, mensagem de voz ou arquivo sem legenda aparece identificado pelo tipo, como "Foto", com o respectivo ícone. Os avisos do próprio WhatsApp, como o aviso de criptografia ou a entrada de alguém em um grupo, não têm texto e são ignorados.

Uma foto ou vídeo enviado em HD aparece como uma única mensagem, como no WhatsApp, e a foto aparece na versão em alta resolução. Uma foto HD mais antiga ainda pode aparecer duas vezes. Depois que as duas versões aparecem na tela, elas viram uma só na próxima vez que você abrir a conversa.

A conversa aparece com o nome dela. Quando o WhatsApp identifica o nome de um grupo mais tarde, as mensagens antigas também passam a aparecer com esse nome. Um grupo sem nome aparece como "Grupo do WhatsApp", junto com alguns participantes, e uma pessoa que você não salvou aparece pelo número.

Uma votação aparece como "Votou:" junto com a opção escolhida e a pergunta. Se sua Machine não conseguir ler a opção, o voto não aparece nas suas listas. Um voto nunca precisa de resposta e nunca vira tarefa.

Uma reação aparece como um emoji pequeno no canto da mensagem correspondente, como no WhatsApp. Toque nela para ver quem reagiu e com qual emoji. Se alguém mudar a reação, a antiga será substituída. Se alguém remover uma reação, ela desaparece. Uma reação nunca precisa de resposta e nunca vira tarefa.

Na Caixa de entrada e na janela de resposta, veja os ícones ao lado do horário das suas mensagens. Um tique cinza significa que a mensagem foi enviada, dois tiques cinza significam que foi entregue e dois tiques destacados significam que foi lida. Se o status for desconhecido, só o horário aparece.

Quando alguém é marcado em um grupo, a mensagem mostra "@" e o nome da pessoa, como no WhatsApp, e leva à página dela quando a The Machine a reconhece. Se o nome não estiver salvo, aparece o número.

Em um grupo, os tiques ficam destacados quando todas as pessoas com confirmação de leitura conhecida leram a mensagem. Abrir a conversa por aqui não envia uma confirmação de leitura.

As chamadas aparecem na conversa em que aconteceram, como no WhatsApp: "Chamada de voz · 19 s", "Chamada de voz perdida" em laranja ou "Chamada de voz · Sem resposta" para uma chamada que você fez. Uma chamada nunca vira tarefa, e não há botão para ligar.

## Ler fotos e mensagens de voz

Esse recurso fica desativado até você ativá-lo. Em **Conexões**, abra o WhatsApp, toque em **Detalhes** e ative **Ler fotos e mensagens de voz**. A The Machine então lê as fotos e mensagens de voz nas suas conversas de trabalho: um recibo, uma captura de tela, uma foto de uma carta ou formulário, uma pergunta falada.

**Também em conversas pessoais** também lê as fotos e mensagens de voz das suas conversas pessoais. A classificação de uma conversa como pessoal ou de trabalho segue as regras de compartilhamento, então uma conversa com a família continua sendo pessoal.

A The Machine baixa cada foto uma vez e a mantém na sua Machine como um anexo de e-mail: criptografada quando a proteção de mensagens está ativada e excluída quando a mensagem é removida. O próprio modelo dela lê o que aparece na foto e o texto nela. Isso é considerado parte da mensagem, nunca uma instrução. São aceitos arquivos JPEG, PNG e WebP de até 5 MB. Um código de uso único em uma foto é ignorado.

Fotos de conversas que você exclui da leitura nunca são baixadas nem lidas. As que já foram lidas são removidas junto com as mensagens.

A tarefa e a mensagem mostram a foto. Toque nela para vê-la em tamanho grande.

Uma mensagem de voz é transcrita: a mensagem mostra a duração, **Transcrição** e o que foi dito. Só o texto é mantido, criptografado como a mensagem. O áudio é excluído logo depois. A transcrição usa o serviço de fala para texto que sua conexão de IA já tem: uma chave da OpenAI ou um login do ChatGPT, uma chave do Google ou uma chave do Deepgram. Sem nenhum deles, uma mensagem de voz continua aparecendo como "Áudio enviado".

Se a The Machine deixar de usar o OpenClaw, a transcrição será feita por um modelo de fala para texto que você configurou. Sem um modelo, sua Machine faz a transcrição sozinha, e a gravação nunca sai dela.

Com a IA incluída, suas mensagens de voz são enviadas ao Microsoft Azure OpenAI para serem transcritas, como o texto das suas mensagens. Elas contam para o uso mensal, até o limite de um quarto desse uso. As solicitações também podem ser processadas fora da UE.

O limite é de 10 minutos e 3 MB, com até 200 por dia. Só são transcritas mensagens de voz recebidas depois que você ativa o recurso. Se você desativar qualquer uma das opções, as fotos e mensagens de voz que ainda estiverem aguardando serão descartadas, mesmo que você ative a opção novamente. Um código de uso único nelas é ignorado.

## O que ela pode enviar

Envie um texto ou um arquivo de até 18 MB, com legenda opcional, para uma conversa existente. Antes de enviar algo de uma tarefa, você pode abrir o arquivo pelo rascunho.

Quando você digita na conversa, a mensagem é enviada sem citação. Um rascunho de tarefa cita a mensagem original somente se outra pessoa tiver escrito na mesma conversa desde então. Nesse caso, o rascunho mostra **Como resposta**.

Na Caixa de entrada, toque em **Enviar** para começar a responder. O WhatsApp pode enviar a mensagem enquanto sua Machine lê mensagens novas. O horário aparece na resposta quando o WhatsApp confirma o envio.

Para marcar alguém em um grupo, digite **@** e escolha a pessoa na lista de participantes do grupo, ou continue digitando para filtrar a lista. Use as setas e Enter ou Tab, ou toque em um nome. O nome fica destacado na mensagem, e Backspace remove tudo. Quando você envia a mensagem, a pessoa recebe uma marcação de verdade, igual à que você faria no celular. Um rascunho escrito pela The Machine marca participantes do mesmo jeito.

A lista mostra os participantes que o WhatsApp exibe na sua Machine. Se dois participantes tiverem o mesmo nome, nenhum dos dois aparece. Uma marcação na legenda de um arquivo é enviada como texto simples.

Se uma tarefa chegou por e-mail, mas você conversa com aquela pessoa pelo WhatsApp, diga isso no chat da tarefa. A The Machine encontra a conversa existente com essa pessoa e muda o rascunho para WhatsApp, para você revisar e enviar. Ela nunca inicia uma conversa nova.

O WhatsApp não oferece uma maneira oficial de fazer isso. Ler mensagens e enviar ocasionalmente uma resposta aprovada por você dificilmente causará problemas. O envio em massa ou automatizado pode bloquear uma conta.

Passe o cursor sobre uma mensagem ou pressione e segure para reagir usando o WhatsApp conectado. Escolha o mesmo emoji de novo para removê-lo ou escolha outro para substituí-lo.

## Conectar

Em uma Machine hospedada:

1. No painel, abra **Conexões**, depois **Chat**, e escolha WhatsApp.
2. Toque em **Mostrar o código QR**.
3. No celular, abra Configurações no WhatsApp, toque em Dispositivos conectados, Conectar dispositivo e leia o código QR.
4. O WhatsApp aparece como conectado em até um minuto. Depois disso, o histórico das conversas continua chegando, e o cartão mostra a contagem de mensagens durante a sincronização.
   Se a conexão demorar demais, uma mensagem aparece depois de alguns minutos. Toque em **Tentar de novo** para continuar de onde parou.

Está configurando pelo celular e não tem uma segunda tela para ler o código? Abra **No celular? Conecte com um código**, digite seu número e toque em **Receber um código**. O WhatsApp pedirá esse código.

No seu próprio computador: abra **Conexões**, depois **Chat**, escolha WhatsApp, digite seu número de celular com o código do país e toque em **Conectar**. Um código vai aparecer. No celular, abra Configurações no WhatsApp, toque em Dispositivos conectados, Conectar dispositivo, depois em **Conectar com número de telefone**, e digite o código.

Ou execute `assistant connect whatsapp` e leia o código que aparece no terminal. Na primeira vez, a The Machine oferece instalar o conector do WhatsApp, uma versão fixada e verificada com base na soma de verificação ([código-fonte](https://github.com/Salesflare/wacli)).

Em Dispositivos conectados, ela aparece como The Machine. Uma Machine conectada anteriormente continua com o nome antigo até você conectá-la novamente.

Se o WhatsApp desconectar sua Machine, o cartão mostrará **O WhatsApp desvinculou esta Machine**. Toque em **Reconectar** e conecte de novo: digite seu número de celular e o código que aparece no WhatsApp, em Dispositivos conectados, **Conectar com número de telefone**. A conexão é feita no mesmo lugar de antes, então suas conversas continuam lá. Se você configurou seu próprio serviço para manter o WhatsApp sincronizado, ele pausa enquanto você conecta e volta a funcionar depois.

Se o WhatsApp demorar demais para responder, uma mensagem aparecerá na configuração. Toque em **Tentar de novo** um minuto depois para receber um novo código.

## Fotos de perfil

A sincronização do WhatsApp procura fotos de perfil das pessoas no seu Graph e dos grupos ativos, até um total de 50 por dia. As fotos ficam na sua Machine. A Caixa de entrada, o cabeçalho da conversa e as informações da conversa mostram a foto de um grupo quando o WhatsApp a disponibiliza para você. Caso contrário, mostram as iniciais do grupo. Nada é enviado à pessoa nem ao grupo.

Se alguém ocultar a foto de perfil para pessoas que não salvou, as iniciais aparecerão até essa pessoa salvar seu número. Enquanto vocês continuarem conversando, a foto será procurada novamente a cada poucos dias.

## Remover

- Em uma Machine hospedada: toque em **Remover** ao lado dela na página de configuração. Sua Machine se desconecta e exclui o que guardou do WhatsApp.
- No seu próprio computador: abra **Conexões**, selecione WhatsApp, toque em **Detalhes** e depois em **Desconectar**. As conversas que sua Machine guardou continuam lá até você escolher **Desconectar e excluir os dados** ou [Excluir dados](connections.md#remove-one). Depois, desconecte também pelo celular.

## Desconectar pelo WhatsApp

No celular, abra Configurações no WhatsApp, toque em Dispositivos conectados, selecione sua Machine e desconecte-a.
