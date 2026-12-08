---
title: O app para celular
area: getting-started
summary: Use a The Machine no iPhone e no Android: receba notificações das suas tarefas e compartilhe conteúdo de qualquer app com a The Machine.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch
translated: 889ad986b1f8da56
---
O app para celular abre seu painel, com sua conta conectada como na versão web. Baixe na [App Store](https://apps.apple.com/app/id6829875215) para iPhone e iPad ou no [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

A tarefa **Aproveite mais a The Machine**, no topo de Tarefas, recomenda o app. No navegador do celular, **Baixar** abre a loja. Em um celular configurado para mostrar sites para computador, aparecem os links das duas lojas. No computador, aparece um QR code para escanear com o celular, além dos links das duas lojas.

Em qualquer celular, [themachine.computer/app](https://themachine.computer/app) abre a loja certa. Em **Configurações**, **Apps**, aparecem as duas lojas no topo ou só a loja do seu celular, se você estiver usando um. No computador, também aparece o app para Windows, Mac e Linux. Saiba mais em [O app para computador](desktop-app.md).

## Conectar o app

Em uma Machine hospedada, o app entra com a sua conta. Em uma Machine auto-hospedada, abra **Configurações**, **Apps** em um computador. Abaixo das lojas, **Não está na Network?** mostra um código. Instale o app e escaneie o código com a câmera do celular ou digite no app o endereço que aparece abaixo dele. O app pede sua autorização antes de se conectar, e o acesso à sua Machine continua exigindo login.

Ao tocar em **Entrar com** um serviço em **Conexões** (Shortcut, Notion, Slack, Zoom e outros), a tela de login do serviço abre no celular. Quando terminar, você volta ao app, e a nova conexão aparece automaticamente em **Conexões**.

Quando o app não consegue acessar sua Machine, ele avisa e tenta novamente sozinho. No Mac, o app também abre a página de novo automaticamente se a janela voltar em branco depois de sair do modo de repouso. A mensagem que você estava digitando no chat também volta. No Mac ou no iPad com teclado, pressione Cmd+R para carregar a página de novo.

## Links abrem o app

Em uma Machine hospedada, um link para seu painel abre no app quando você está no celular. Isso inclui **Abrir na The Machine** ou **Chat** em uma tarefa no Todoist, Microsoft To Do ou Google Tasks. O link abre a tarefa ou o chat dela.

Outros links para seu painel, links para a Machine de outra pessoa e qualquer link sem o app instalado continuam abrindo no navegador. Os links de uma Machine auto-hospedada continuam abrindo no navegador: um app só pode assumir os endereços para os quais foi criado.

## Notificações

Na primeira vez que abre, o app pede permissão para enviar notificações. Toque em uma delas para abrir o conteúdo: uma tarefa aparece destacada na sua lista, a notificação da manhã abre o dia de hoje no **Calendário**, o resumo da equipe abre Tarefas e uma pergunta do Fleet abre a tarefa correspondente. O texto de uma tarefa não passa pela Apple, pelo Google nem pelo serviço da The Machine. Eles só transmitem uma frase fixa, como "Uma tarefa precisa de você".

Em seguida, o app pede à sua Machine o título da tarefa e a próxima etapa, como "Responder ao Sam" com "Enviar para Sam: terça-feira, às 10h, funciona". A notificação da manhã mostra o que está pendente e o horário da sua primeira reunião. O resumo da equipe mostra os primeiros itens, e uma atualização do Fleet mostra o que aconteceu. Se o app não consegue acessar sua Machine, a frase fixa continua aparecendo. No Android, a notificação também informa quantas tarefas estão pendentes, como "2 tarefas precisam de você".

Uma notificação inclui **Adiar** (até amanhã) e **Marcar como feita**, além de **Fazer** para uma tarefa que ainda não começou. Essas ações funcionam depois que você desbloqueia o celular, sem precisar abrir o app. O envio e as etapas finais sempre abrem o app. Cada tarefa tem uma única notificação: "Preparando" muda para "Pronta", e a notificação desaparece quando a tarefa é feita ou adiada, no app ou em outro lugar.

Quando uma etapa que você confirmou é concluída, a notificação mostra **Feito** e o que aconteceu até você tocar em **Entendi** em Tarefas. No iPhone, você pode fazer isso na próxima vez que abrir o app.

Se **Texto nas notificações** estiver desativado em **Configurações**, **Segurança**, o app mantém a frase fixa. O mesmo acontece quando a tela bloqueada oculta o conteúdo das notificações. Se não houver nada que o app possa mostrar, aparece "Toque para abrir". Se o celular não conseguir acessar sua Machine quando a notificação chegar, os detalhes aparecem quando ele voltar a ficar online.

As notificações seguem as mesmas regras das notificações push na web: suas escolhas por tipo em [Notificações](notifications.md), seu [horário de trabalho](work-hours.md) e nenhuma notificação enquanto você estiver usando um painel.

Cada celular com o app aparece em **Configurações**, **Notificações**, como um **Celular com o app**. **Remover** interrompe as notificações nesse celular. Uma Machine auto-hospedada precisa da The Machine Network para enviar notificações. O app funciona sem elas.

## Siri

No iPhone e no iPad, a Siri funciona com a The Machine sem precisar configurar nada. Diga o nome do app no pedido, como "Adicione uma tarefa na The Machine". Os mesmos atalhos estão no app Atalhos.

- "Adicione uma tarefa", com suas próprias palavras.
- "O que está em aberto com alguém": suas tarefas e promessas em aberto com uma pessoa ou empresa.
- "O que eu prometi": suas promessas em aberto, começando pela que vence primeiro.
- "Adie uma tarefa" (até amanhã) ou "Marque uma tarefa como feita".
- "Envie um rascunho", por e-mail, chat ou em um documento: a Siri mostra e lê para quem vai, o assunto, o rascunho completo e os anexos, e pede sua confirmação. O envio acontece depois de 10 segundos, então você ainda pode **Desfazer** no chat da tarefa. Se o rascunho tiver mudado nesse meio-tempo, a Siri lê a nova versão e pede confirmação de novo. A atividade informa que você aprovou o envio com a Siri.

A Siri só funciona com o celular desbloqueado. É preciso ter uma Machine na versão mais recente.

## Notificações do celular (Android)

O app para Android também pode encaminhar para sua Machine as notificações do celular, para que mensagens de qualquer app cheguem às suas tarefas. Primeiro, ele explica como isso funciona e depois abre as configurações do Android para permitir o acesso às notificações. Saiba mais em [Notificações do Android](android.md).

## Relógio Wear OS

O app para Android inclui um app complementar para Wear OS 4 e versões posteriores. Não é preciso fazer outro login. Ele oferece [Converse ao vivo](talk-live.md#on-your-watch) no pulso, um indicador, um bloco e uma lista de tarefas (**Conversar**, **Marcar como feita** e **Adiar**), além da gravação de notas de reunião. Saiba mais em [App para relógio Wear OS](wear-os.md).

## Compartilhar com a The Machine

Em qualquer app, toque em Compartilhar e escolha The Machine. Uma **Nova tarefa** abre com o texto, o link ou os arquivos compartilhados. Confira, adicione uma data se quiser e salve. Nada é adicionado até você fazer isso.

Só um arquivo já basta, como uma fatura ou uma carta. Sua Machine lê o texto de um PDF e preenche a tarefa: o que é, qual é a próxima etapa e a data. O arquivo vai direto para sua Machine e fica lá.

No Android, você também pode compartilhar conteúdo com o painel instalado como app: basta escolher o painel na lista de compartilhamento.

Os planos e a cobrança não aparecem no app. **Abrir conta** continua disponível em **Configurações** para você excluir sua conta.
