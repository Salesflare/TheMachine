---
title: O app para celular
area: getting-started
summary: A The Machine como app para iPhone e Android: notificações das suas tarefas, compartilhamento com a The Machine a partir de qualquer app e gravação de notas de reunião no Android.
covers: mobile-app
code: machine/notify.py, assistant.py, machine/file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: f7c8309c19f10b44
---
O app para celular abre seu próprio painel, com a mesma conta que você usa na web. Baixe na [App Store](https://apps.apple.com/app/id6829875215) para iPhone e iPad ou no [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

A tarefa **Aproveite mais a The Machine**, no topo de Tarefas, sugere que você baixe o app. No navegador do celular, **Baixar** abre a loja. Em um celular configurado para mostrar sites para computador, aparecem os links para as duas lojas. No computador, aparece um QR code para escanear com o celular, além dos links para as duas lojas.

Em qualquer celular, [themachine.computer/app](https://themachine.computer/app) abre a loja certa. Em **Configurações**, **Apps**, você encontra as duas lojas no topo ou, se estiver no celular, apenas a loja correspondente. No computador, também aparece o app para Windows, Mac e Linux. Saiba mais em [O app para computador](desktop-app.md).

## Conectar o app

Em uma Machine hospedada, o app faz login com sua conta. Em uma Machine auto-hospedada, abra **Configurações**, **Apps** no computador. Abaixo das lojas, **Não está na Network?** mostra um código. Instale o app e escaneie o código com a câmera do celular ou digite no app o endereço que aparece abaixo dele. O app pede confirmação antes de se conectar, e o login da sua Machine continua valendo.

No Android, **Sair**, em **Configurações**, **Conta**, leva você de volta à tela de login do app.

Ao tocar em **Entrar com** um serviço em **Conexões** (Shortcut, Notion, Slack, Zoom e outros), a tela de login do serviço abre no celular. Quando terminar, você volta ao app, e a nova conexão aparece automaticamente em **Conexões**.

Quando o app não consegue acessar sua Machine, ele avisa e tenta de novo automaticamente. No Mac, o app também abre a página de novo automaticamente se a janela voltar em branco depois de suspender o computador. A mensagem de chat que você estava digitando também reaparece. No Mac ou no iPad com teclado, pressione Cmd+R para carregar a página novamente.

## Os links abrem o app

Em uma Machine hospedada, um link para seu painel abre no app quando você toca nele no celular. Isso inclui **Open in The Machine** ou **Chat** em uma tarefa no Todoist, Microsoft To Do ou Google Tasks. O app abre a tarefa ou o chat dela.

O link **Open in The Machine** no corpo de uma cópia do TickTick também abre a tarefa no app.

Outros links para seu painel, links para a Machine de outra pessoa e links sem o app instalado continuam abrindo no navegador. Os links de uma Machine auto-hospedada continuam abrindo no navegador, porque um app só pode reivindicar os endereços com que foi criado.

## Notificações

Na primeira vez que abre, o app pede permissão para enviar notificações. Toque em uma notificação para abrir o conteúdo correspondente: uma tarefa aparece destacada na sua lista, a mensagem da manhã abre o dia de hoje em **Calendário**, o resumo da equipe abre Tarefas e uma pergunta do Fleet abre a tarefa correspondente. O texto de uma tarefa nunca passa pela Apple, pelo Google nem pelo serviço da The Machine. Esses serviços só recebem uma mensagem fixa, como "Uma tarefa precisa de você".

Depois, o app pede à sua Machine o título e a próxima etapa da tarefa, por exemplo, "Responder ao Sam", com "Enviar para Sam: terça-feira, às 10h, funciona". A mensagem da manhã mostra o que está pendente e o horário da sua primeira reunião. O resumo da equipe mostra os primeiros itens, e uma atualização do Fleet mostra o que aconteceu. Se o app não consegue acessar sua Machine, a mensagem fixa continua aparecendo. No Android, a notificação informa quantas tarefas estão pendentes, por exemplo, "2 tarefas precisam de você".

A notificação tem as opções **Adiar** (por 2 horas ou até amanhã, no caso de um lembrete) e **Marcar como feita**, além de **Fazer** para uma tarefa que ainda não foi iniciada. Elas funcionam depois que você desbloqueia o celular, sem abrir o app. O envio e as etapas finais sempre abrem o app. Cada tarefa tem uma notificação: “Preparando” muda para “Pronta”, e a notificação desaparece quando a tarefa é feita ou adiada, aqui ou em qualquer outro lugar.

Quando uma etapa que você confirmou é concluída, a notificação mostra **Feito** e o que aconteceu, até você tocar em **Entendi** em Tarefas. No iPhone, você pode fazer isso na próxima vez que abrir o app.

Com **Texto nas notificações** desativado em **Configurações**, **Segurança**, a mensagem fixa continua aparecendo. O mesmo acontece quando a tela bloqueada está configurada para ocultar o conteúdo das notificações. Se não houver nada que possa mostrar, aparece "Toque para abrir". Se o celular não conseguir acessar sua Machine quando uma notificação chegar, os detalhes aparecem quando ele voltar a ficar on-line.

As notificações seguem as mesmas regras das notificações push na web: o que você escolheu para cada tipo em [Notificações](notifications.md), seu [horário de trabalho](work-hours.md) e nenhuma notificação enquanto você estiver usando um painel.

Cada celular com o app aparece em **Configurações**, **Notificações**, como **Celular com o app**. **Remover** desativa as notificações desse celular. Para receber notificações em uma Machine auto-hospedada, é necessário usar a The Machine Network. O app funciona sem elas.

No celular, toque em **Enviar um teste**, em **Este dispositivo**. Se o teste disser que as notificações estão desativadas e aparecer **Ativar**, toque nessa opção para configurar o celular novamente.

## Siri

No iPhone e no iPad, a Siri funciona com a The Machine sem precisar configurar nada. Diga o nome do app no pedido, como "Adicione uma tarefa na The Machine". Os mesmos atalhos estão disponíveis no app Atalhos.

- "Adicione uma tarefa", com as suas próprias palavras.
- "O que está pendente com alguém": suas tarefas pendentes e promessas relacionadas a uma pessoa ou empresa.
- "O que eu prometi": suas promessas pendentes, começando pelas que vencem primeiro.
- "Adie uma tarefa" (até amanhã) ou "Marque uma tarefa como feita".
- "Envie um rascunho", por e-mail, chat ou em um documento: a Siri mostra e lê para quem será enviado, o assunto, o rascunho completo e os anexos, e pede sua confirmação. O envio acontece depois de 10 segundos, então você ainda pode tocar em **Desfazer** no chat da tarefa. Se o rascunho mudar nesse meio-tempo, a Siri lê a nova versão e pede confirmação de novo. A atividade informa que o envio foi aprovado com a Siri.

A Siri só funciona com o celular desbloqueado. É preciso ter uma Machine atualizada para a versão mais recente.

## Notificações do celular (Android)

O app para Android também pode encaminhar as notificações do celular para sua Machine, para que mensagens de qualquer app cheguem às suas tarefas. Primeiro, o app explica como isso funciona e depois abre as configurações do Android para permitir o acesso às notificações. Saiba mais em [Notificações do Android](android.md).

## Falar de qualquer app (Android)

No Android 10 ou posterior, sua Machine pode ser o app de assistente digital do celular. Com o gesto de assistente, você abre a [conversa por voz](talk-live.md) de qualquer app.

1. No app, acesse **Configurações**, **Geral**, **Este dispositivo** e toque em **Escolher**, ao lado de **Falar de qualquer app**. As configurações do Android serão abertas.
2. Toque em “App de assistente digital” ou “App de assistente digital padrão” e escolha The Machine. O Android avisa que uma assistente pode ler o que aparece na tela. Esse aviso aparece para todos os apps de assistente. A The Machine não faz isso.

Depois, deslize para dentro a partir de um dos cantos inferiores da tela ou mantenha pressionado o botão liga/desliga. O que funciona depende do celular. Talvez seja necessário escolher “Assistente digital” nas configurações do botão liga/desliga. Se o celular tiver três botões na parte de baixo, mantenha pressionado o botão do meio.

- Se o celular estiver bloqueado, desbloqueie-o primeiro. A conversa por voz começa em seguida.
- Volte para encerrar a conversa por voz e retornar ao app que estava usando.
- Se a conversa por voz ainda não estiver pronta na sua Machine, **Nova tarefa** será aberta e começará a ouvir.
- Se você tiver saído da conta, o app abrirá na tela de login.

Para esse gesto, ela substitui a assistente que você usava, como Gemini. Para voltar, escolha a assistente anterior na mesma lista.

Sem usar o gesto, toque e segure o ícone da The Machine e toque em **Falar**.

## Gravar notas de reunião (Android)

No app para Android, toque em **+**, no topo, e escolha **Gravar reunião**. A tela lembra você de avisar às pessoas na reunião que ela está sendo gravada. A gravação só começa quando você toca em **Começar a gravar**.

Para abrir essa opção sem entrar no app, toque e segure o ícone da The Machine e toque em **Gravar reunião**. Você também pode adicionar o bloco **Gravar reunião** às Configurações rápidas ou adicionar o widget à tela inicial.

A gravação continua com a tela apagada ou enquanto você usa outro app. A notificação mostra o tempo e as opções **Pausar**, **Retomar** e **Parar**. Se você receber uma ligação, a gravação pausa e continua quando a ligação terminar. É possível gravar até 2 horas de áudio.

Sua Machine transforma a gravação em notas de reunião e tarefas de follow-up, assim como faz com uma gravação do [relógio](wear-os.md#record-meeting-notes). Se houver exatamente uma reunião no calendário naquele horário, as notas recebem o nome dela. Cada trecho de 30 segundos é apagado do celular assim que sua Machine o recebe.

No início de uma reunião presencial do calendário, com outra pessoa e sem link de vídeo, o celular pergunta **Gravar <meeting>?**. Toque na opção para abrir **Gravar reunião** com o nome da reunião e, em seguida, toque em **Começar a gravar**. As notas ficam vinculadas a essa reunião. Desative **Sugerir gravação de reuniões presenciais** nessa mesma tela.

Se não houver conexão, a gravação fica no celular e é enviada quando você voltar a ficar on-line. Em **Gravar reunião**, ela aparece com as opções **Enviar agora** e **Descartar**. **Descartar** remove a gravação pendente do celular e da lista. Se não for possível removê-la, ela continua na lista para você tentar de novo.

Se o app fechar durante a gravação, o trecho gravado até aquele momento é mantido e enviado.

## Relógio Wear OS

O app para Android vem com um app complementar para Wear OS 4 ou posterior, sem precisar fazer outro login. Ele oferece acesso completo a [Falar ao vivo](talk-live.md#on-your-watch) no pulso, uma complicação, um bloco e uma lista de tarefas (**Conversar**, **Marcar como feita** e **Adiar**), além da gravação de notas de reunião. Saiba mais em [App de relógio para Wear OS](wear-os.md).

## Compartilhar com a The Machine

Em qualquer app, toque em Compartilhar e escolha The Machine. Uma **Nova tarefa** abre com o texto, o link ou os arquivos compartilhados. Confira, adicione uma data se quiser e crie a tarefa. Nada é adicionado antes de você fazer isso.

No iPhone ou iPad, compartilhe vários itens em sequência e abra o app depois. Todos estarão lá, na ordem em que foram compartilhados. Se um item não couber em uma tarefa (5 arquivos), ele aparecerá na próxima vez que você abrir o app.

Você também pode compartilhar apenas um arquivo, como uma fatura ou uma carta. Sua Machine lê o texto de um PDF e preenche a tarefa com o que é o arquivo, a próxima etapa e a data. O arquivo vai diretamente para sua Machine e fica lá.

No Android, o painel instalado como app também recebe itens compartilhados. Basta escolhê-lo na tela de compartilhamento.

Os planos e as cobranças não aparecem no app. **Abrir conta**, em **Configurações**, continua disponível para você excluir sua conta.
