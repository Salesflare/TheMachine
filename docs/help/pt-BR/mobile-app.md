---
title: O app para celular
area: getting-started
summary: Use a The Machine no iPhone e no Android: receba notificações das suas tarefas, compartilhe conteúdo de qualquer app com a The Machine e grave notas de reunião no Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: cf4e84522c95ec91
---
O app para celular abre seu próprio painel, com a mesma conta que você usa na web. Baixe-o na [App Store](https://apps.apple.com/app/id6829875215) para iPhone e iPad ou no [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

A tarefa **Aproveite mais a The Machine**, no topo de Tarefas, sugere o app. No navegador do celular, **Baixar** abre a loja. Se o celular estiver configurado para mostrar sites para computador, o app mostra os links das duas lojas. No computador, ele mostra um código QR para escanear com o celular e links para as duas lojas.

Em qualquer celular, [themachine.computer/app](https://themachine.computer/app) abre a loja certa. **Configurações**, **Apps** mostra as duas lojas no topo, ou apenas a loja do seu celular, se você estiver usando um celular. No computador, também mostra o app para Windows, Mac e Linux. Saiba mais em [O app para computador](desktop-app.md).

## Conecte o app

Em uma Machine hospedada, o app entra na sua conta. Em uma Machine auto-hospedada, abra **Configurações**, **Apps** no computador. Abaixo das lojas, **Não está na Network?** mostra um código. Instale o app e escaneie o código com a câmera do celular ou digite no app o endereço que aparece abaixo dele. O app pede sua autorização antes de se conectar, e o login da sua Machine continua valendo.

Ao tocar em **Entrar com** um serviço em **Conexões** (Shortcut, Notion, Slack, Zoom e outros), a tela de login do serviço abre no celular. Quando terminar, você volta ao app, e a nova conexão aparece automaticamente em **Conexões**.

Quando o app não consegue se conectar à sua Machine, ele avisa e tenta novamente sozinho. No Mac, o app também abre a página de novo automaticamente se a janela voltar em branco depois de entrar em repouso. Uma mensagem de chat que você estava escrevendo também volta. No Mac ou no iPad com teclado, pressione Cmd+R para carregar a página de novo.

## Os links abrem o app

Em uma Machine hospedada, um link para o seu painel abre no app quando você o acessa pelo celular, como **Abrir na The Machine** ou **Chat** em uma tarefa no Todoist, Microsoft To Do ou Google Tasks. O app abre a tarefa ou o chat dela.

Os outros links para o seu painel, links para a Machine de outra pessoa e links usados sem o app instalado continuam abrindo no navegador. Os links de uma Machine auto-hospedada continuam abrindo no navegador: um app só pode abrir endereços para os quais foi criado.

## Notificações

Na primeira vez que abre, o app pede permissão para enviar notificações. Toque em uma notificação para ver o conteúdo: uma tarefa aparece destacada na sua lista, o resumo da manhã abre o dia de hoje no **Calendário**, o resumo da equipe abre Tarefas, e uma pergunta do Fleet abre a tarefa correspondente. O texto de uma tarefa nunca passa pela Apple, pelo Google nem pelo serviço da The Machine. Esses serviços só recebem uma mensagem fixa, como "Uma tarefa precisa da sua atenção".

Em seguida, o app pede à sua própria Machine o título e a próxima etapa da tarefa, como "Responder ao Sam" e "Enviar para Sam: terça-feira às 10h funciona". O resumo da manhã mostra o que está por vir e o horário da sua primeira reunião; o resumo da equipe mostra os primeiros itens; uma atualização do Fleet mostra o que aconteceu. Se não conseguir se conectar à sua Machine, o app mantém a mensagem fixa. No Android, a notificação informa quantas tarefas estão esperando, como "2 tarefas precisam da sua atenção".

Uma notificação inclui **Adiar** (até amanhã) e **Marcar como feito**, além de **Fazer** para uma tarefa que ainda não começou. As opções funcionam depois que você desbloqueia o celular, sem precisar abrir o app. Para enviar algo ou concluir etapas finais, o app sempre precisa abrir. Há uma notificação por tarefa: "Preparando" muda para "Para revisar", e a notificação desaparece quando a tarefa é concluída ou adiada, no app ou em qualquer outro lugar.

Quando uma etapa que você confirmou é concluída, a notificação mostra **Feito** e o que aconteceu, até você tocar em **Entendi** em Tarefas. No iPhone, ela pode ficar lá até a próxima vez que você abrir o app.

Com **Texto nas notificações** desativado em **Configurações**, **Segurança**, o app mantém a mensagem fixa. O mesmo acontece quando a tela bloqueada oculta o conteúdo das notificações. Se não houver nada que possa ser exibido, a notificação diz "Toque para abrir". Se o celular não conseguir se conectar à sua Machine quando uma notificação chegar, os detalhes aparecem assim que ele voltar a ficar online.

As notificações seguem as mesmas regras das notificações push na web: as opções que você escolheu para cada tipo em [Notificações](notifications.md), seu [horário de trabalho](work-hours.md) e a pausa das notificações enquanto você estiver usando um painel.

Cada celular com o app aparece em **Configurações**, **Notificações** como um **Celular com o app**. **Remover** interrompe as notificações desse celular. Para receber notificações em uma Machine auto-hospedada, é preciso usar a The Machine Network. O app funciona sem elas.

## Siri

No iPhone e no iPad, a Siri funciona com a The Machine sem precisar configurar nada. Diga o nome do app no pedido, como "Adicione uma tarefa na The Machine". Os mesmos atalhos também estão disponíveis no app Atalhos.

- "Adicione uma tarefa", do seu jeito.
- "O que está em aberto com alguém": suas tarefas em aberto e promessas com uma pessoa ou empresa.
- "O que eu prometi": suas promessas em aberto, começando pelas que vencem primeiro.
- "Adie uma tarefa" (até amanhã) ou "Marque uma tarefa como feita".
- "Envie um rascunho", por e-mail, chat ou em um documento: a Siri mostra e lê para quem será enviado, o assunto, o rascunho completo e os anexos, e pede sua confirmação. O envio acontece depois de 10 segundos, então você ainda pode tocar em **Desfazer** no chat da tarefa. Se o rascunho mudar nesse meio-tempo, a Siri lê a nova versão e pede confirmação de novo. A atividade informa que o envio foi aprovado com a Siri.

A Siri só funciona com o celular desbloqueado. É preciso ter uma Machine na versão mais recente.

## Notificações do celular (Android)

O app para Android também pode encaminhar as notificações do celular para sua Machine, para que mensagens de qualquer app cheguem às suas tarefas. Primeiro, o app explica como isso funciona e depois abre as configurações do Android para permitir o acesso às notificações. Saiba mais em [Notificações do Android](android.md).

## Gravar notas de reunião (Android)

Toque no ícone da The Machine e segure. Depois, toque em **Gravar reunião**. Você também pode adicionar o bloco **Gravar reunião** às Configurações rápidas ou o widget à tela inicial. A tela lembra você de avisar às pessoas da reunião que a gravação está sendo feita. A gravação só começa quando você toca em **Começar a gravar**.

A gravação continua com a tela desligada ou em outro app. A notificação mostra o tempo, **Pausar** ou **Retomar** e **Parar**. Se você receber uma chamada, a gravação pausa e recomeça quando a chamada terminar. É possível gravar até 2 horas de áudio.

Sua Machine transforma a gravação em notas de reunião e tarefas de follow-up, assim como faz com uma gravação do [relógio](wear-os.md#record-meeting-notes). Se houver exatamente uma reunião na agenda nesse horário, as notas recebem o nome dela. Cada trecho de 30 segundos é apagado do celular assim que sua Machine o recebe.

No início de uma reunião presencial da sua agenda, com outra pessoa e sem link de vídeo, o celular pergunta **Gravar <meeting>?**. Toque na opção para abrir **Gravar reunião** com o nome da reunião e, em seguida, toque em **Começar a gravar**. As notas são adicionadas à reunião. Desative **Sugerir gravação de reuniões presenciais** nessa mesma tela.

Sem conexão, a gravação fica no celular e é enviada quando você voltar a ficar online. **Gravar reunião** mostra a gravação com as opções **Enviar agora** e **Descartar**. Se o app fechar durante a gravação, o que já foi gravado será salvo e enviado.

## Relógio Wear OS

O app para Android inclui um app complementar para Wear OS 4 ou mais recente, sem precisar entrar separadamente. Ele oferece [Converse ao vivo](talk-live.md#on-your-watch) pelo pulso, um indicador, um bloco e uma lista das suas tarefas (**Conversar**, **Marcar como feito** e **Adiar**), além da gravação de notas de reunião. Saiba mais em [Aplicativo para relógios Wear OS](wear-os.md).

## Compartilhe com a The Machine

Em qualquer app, toque em Compartilhar e escolha The Machine. Um **Nova tarefa** é aberto com o texto, o link ou os arquivos que você compartilhou. Confira o conteúdo, adicione uma data se quiser e salve a tarefa. Nada é adicionado antes disso.

Também dá para compartilhar apenas um arquivo, como uma fatura ou uma carta. Sua Machine lê o texto de um PDF e preenche a tarefa com o que é o arquivo, a próxima etapa e a data. O arquivo vai direto para sua Machine e fica lá.

No Android, o painel instalado como app também recebe conteúdo compartilhado. Basta escolhê-lo na tela de compartilhamento.

Os planos e a cobrança não aparecem no app. **Abrir conta** continua disponível em **Configurações** para você excluir sua conta.
