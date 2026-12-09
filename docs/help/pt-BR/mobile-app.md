---
title: O app para celular
area: getting-started
summary: Use a The Machine no iPhone e no Android: receba notificações das suas tarefas, compartilhe conteúdo de qualquer app com a The Machine e grave notas de reunião no Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 0801c5514c029e53
---
O app para celular abre seu próprio painel, com a mesma conta que você usa na web. Baixe-o na [App Store](https://apps.apple.com/app/id6829875215) para iPhone e iPad ou no [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

A tarefa **Aproveite mais a The Machine**, no topo de Tarefas, sugere o app. No navegador do celular, **Baixar** abre a loja. Em um celular configurado para exibir sites para computador, aparecem os links das duas lojas. No computador, aparece um QR code para ler com o celular e os links das duas lojas.

Em qualquer celular, [themachine.computer/app](https://themachine.computer/app) abre a loja certa. Em **Configurações**, **Apps** mostra as duas lojas no topo ou, no celular, apenas a loja correspondente. No computador, também aparece o app para desktop para Windows, Mac e Linux: veja [O app para computador](desktop-app.md).

## Conectar

Em uma Machine hospedada, o app entra na sua conta. Em uma Machine auto-hospedada, abra **Configurações**, **Apps** em um computador. Abaixo das lojas, **Não está na Network?** mostra um código. Instale o app e leia o código com a câmera do celular ou digite nele o endereço que aparece abaixo do código. O app pede confirmação antes de se conectar, e o login da sua própria Machine continua valendo.

Ao tocar em **Entrar com** um serviço em **Conexões** (Shortcut, Notion, Slack, Zoom e outros), a tela de login do serviço abre no celular. Quando terminar, você volta ao app, e a nova conexão aparece automaticamente em **Conexões**.

Quando o app não consegue acessar sua Machine, ele avisa e tenta novamente por conta própria. No Mac, o app também abre a página novamente quando a janela volta em branco após a suspensão, e uma mensagem que você estava digitando no chat volta junto. No Mac ou no iPad com teclado, Cmd+R carrega a página novamente.

## Os links abrem o app

Em uma Machine hospedada, um link para seu painel abre no app quando é acessado pelo celular, como **Abrir na The Machine** ou **Chat** em uma tarefa no Todoist, Microsoft To Do ou Google Tasks. O link abre a tarefa ou o chat dela.

Outros links para seu painel, links para a Machine de outra pessoa e links acessados sem o app instalado continuam abrindo no navegador. Os links de uma Machine auto-hospedada continuam abrindo no navegador: um app só pode assumir os endereços para os quais foi criado.

## Notificações

Na primeira vez que abre, o app pede permissão para enviar notificações. Toque em uma notificação para abrir o conteúdo: uma tarefa aparece destacada na sua lista, a notificação da manhã abre o dia de hoje no **Calendário**, o resumo da equipe abre Tarefas e uma pergunta do Fleet abre a tarefa correspondente. O texto de uma tarefa nunca passa pela Apple, pelo Google ou pelo serviço da The Machine: eles só transmitem uma frase fixa, como "Uma tarefa precisa de você".

Em seguida, o app pede à sua própria Machine o título e a próxima etapa da tarefa, como "Responder ao Sam" e "Enviar para Sam: terça-feira às 10h funciona". A notificação da manhã mostra o que está pendente e o horário da primeira reunião; o resumo da equipe mostra os primeiros itens, e uma atualização do Fleet mostra o que aconteceu. Quando não consegue acessar sua Machine, o app mantém a frase fixa. No Android, a notificação informa quantas tarefas estão pendentes, como "2 tarefas precisam de você".

Uma notificação tem as opções **Adiar** (até amanhã) e **Marcar como feito**, além de **Fazer** para uma tarefa que ainda não começou. Elas funcionam depois que você desbloqueia o celular, sem abrir o app. O envio e as etapas finais sempre abrem o app. Há uma notificação por tarefa: "Preparando" muda para "Pronta", e a notificação desaparece quando a tarefa é concluída ou adiada, no app ou em outro lugar.

Quando uma etapa que você confirmou é concluída, a notificação mostra **Feito** e o que aconteceu, até você tocar em **Entendi** em Tarefas. No iPhone, isso pode esperar até a próxima vez que você abrir o app.

Com **Texto nas notificações** desativado em **Configurações**, **Segurança**, o app mantém a frase fixa. O mesmo acontece se a tela bloqueada estiver configurada para ocultar o conteúdo das notificações. Se não houver nada que possa ser exibido, aparece "Toque para abrir". Se o celular não conseguir acessar sua Machine quando a notificação chegar, os detalhes aparecem assim que ele voltar a ficar online.

As notificações seguem as mesmas regras das notificações push na web: suas escolhas para cada tipo em [Notificações](notifications.md), seu [horário de trabalho](work-hours.md) e nenhuma notificação enquanto você estiver usando um painel.

Cada celular com o app aparece em **Configurações**, **Notificações**, como **Celular com o app**. **Remover** desativa as notificações nesse celular. Uma Machine auto-hospedada precisa da The Machine Network para enviar notificações. O app funciona sem elas.

## Siri

No iPhone e no iPad, a Siri funciona com a The Machine sem nenhuma configuração. Diga o nome do app no pedido, como "Adicione uma tarefa na The Machine". Os mesmos atalhos estão no app Atalhos.

- "Adicione uma tarefa", com suas próprias palavras.
- "O que está em aberto com alguém": suas tarefas em aberto e promessas feitas a uma pessoa ou empresa.
- "O que eu prometi": suas promessas em aberto, começando pelas que vencem primeiro.
- "Adie uma tarefa" (até amanhã) ou "Marque uma tarefa como feita".
- "Envie um rascunho", por e-mail, chat ou em um documento: a Siri mostra e lê para quem será enviado, o assunto, o rascunho completo e os anexos, depois pede sua confirmação. O envio acontece após 10 segundos, então você ainda pode tocar em **Desfazer** no chat da tarefa. Se o rascunho mudar nesse meio-tempo, a Siri lê a nova versão e pede confirmação novamente. A atividade informa que o envio foi aprovado com a Siri.

A Siri só funciona com o celular desbloqueado. É preciso ter uma Machine na versão mais recente.

## Notificações do celular (Android)

O app para Android também pode encaminhar as notificações do celular para sua Machine, para que mensagens de qualquer app cheguem às suas tarefas. Primeiro, o app explica como isso funciona e depois abre as configurações do Android para permitir o acesso às notificações. Veja [Notificações do Android](android.md).

## Gravar notas de reunião (Android)

Mantenha o dedo pressionado no ícone da The Machine e toque em **Gravar reunião**. A tela lembra você de avisar às pessoas na reunião que está gravando. A gravação só começa quando você toca em **Iniciar gravação**.

A gravação continua com a tela apagada ou enquanto você usa outro app. A notificação mostra o tempo e as opções **Pausar**, **Retomar** e **Parar**. Uma ligação pausa a gravação, que continua quando a ligação termina. É possível gravar até 2 horas de áudio.

Sua Machine transforma a gravação em notas de reunião e tarefas de follow-up, como faz com uma gravação do [relógio](wear-os.md#record-meeting-notes). Se houver exatamente uma reunião nesse horário, as notas recebem o nome dela no calendário. Cada trecho de 30 segundos é apagado do celular assim que sua Machine o recebe.

Sem conexão, a gravação fica no celular e é enviada quando você voltar a ficar online. Em **Gravar reunião**, ela aparece com as opções **Enviar agora** e **Descartar**. Se o app for fechado durante a gravação, o que já foi gravado é salvo e enviado.

## Relógio Wear OS

O app para Android inclui um app complementar para Wear OS 4 ou posterior, sem precisar entrar em outra conta. Ele permite [Converse ao vivo](talk-live.md#on-your-watch) pelo relógio, inclui uma complicação, um bloco e uma lista de tarefas (**Conversar**, **Marcar como feito** e **Adiar**) e permite gravar notas de reunião. Veja [App da The Machine para Wear OS](wear-os.md).

## Compartilhar com a The Machine

Em qualquer app, toque em Compartilhar e escolha The Machine. Uma **Nova tarefa** abre com o texto, o link ou os arquivos que você compartilhou. Confira, adicione uma data se quiser e crie a tarefa. Nada é adicionado antes disso.

Você também pode compartilhar apenas um arquivo, como uma fatura ou uma carta. Sua Machine lê o texto de um PDF e preenche a tarefa com o que é o arquivo, a próxima etapa e a data. O arquivo vai direto para sua Machine e fica lá.

No Android, você também pode compartilhar com o painel instalado como app: escolha-o na tela de compartilhamento, como faria com qualquer outro app.

Os planos e a cobrança não aparecem no app. **Abrir conta** continua disponível em **Configurações** para excluir sua conta.
