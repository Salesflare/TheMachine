---
title: O app para celular
area: getting-started
summary: A The Machine como app no iPhone e no Android: notificações das suas tarefas e compartilhamento com a The Machine de qualquer app.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch
translated: c372d7b1e218a420
---
O app para celular abre seu próprio painel, com a mesma conta que você usa na web. Baixe na [App Store](https://apps.apple.com/app/id6829875215) para iPhone e iPad ou no [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

A tarefa **Aproveite mais a The Machine**, no topo de Tarefas, sugere o app. No navegador do celular, **Baixar** abre a loja. Em um celular configurado para mostrar sites para computador, aparecem os links das duas lojas. No computador, aparece um QR code para escanear com o celular e links para as duas lojas.

Em qualquer celular, [themachine.computer/app](https://themachine.computer/app) abre a loja certa. Em **Configurações**, **Apps**, aparecem as duas lojas no topo ou apenas a loja do seu celular, se você estiver usando um celular. No computador, também aparece o app para Windows, Mac e Linux. Saiba mais em [O app para computador](desktop-app.md).

## Conectar

Em uma Machine hospedada, o app entra com sua conta. Em uma Machine hospedada por você, abra **Configurações**, **Apps** no computador. Abaixo das lojas, **Não está na Network?** mostra um código. Instale o app e escaneie o código com a câmera do celular ou digite no app o endereço que aparece abaixo dele. O app pede sua autorização antes de se conectar, e o login da sua Machine continua valendo.

Ao escolher **Entrar com** um serviço em **Conexões** (Shortcut, Notion, Slack, Zoom e outros), abre a tela de login do celular. Depois de entrar, você volta para o app, e a nova conexão aparece em **Conexões** automaticamente.

Quando o app não consegue acessar sua Machine, ele avisa e tenta de novo automaticamente. No Mac, o app também abre a página de novo automaticamente se a janela voltar em branco depois de sair do modo de repouso. A mensagem que você estava digitando no chat também reaparece. No Mac ou no iPad com teclado, Cmd+R recarrega a página.

## Os links abrem o app

Em uma Machine hospedada, um link para seu painel abre no app quando você está no celular. Isso vale para links como **Abrir na The Machine** ou **Chat** em uma tarefa no Todoist, Microsoft To Do ou Google Tasks. O app abre a tarefa ou o chat dela.

Outros links para seu painel, links para a Machine de outra pessoa e qualquer link compartilhado sem o app aberto continuam abrindo no navegador. Os links de uma Machine hospedada por você continuam abrindo no navegador: o app só pode assumir endereços para os quais foi criado.

## Notificações

Na primeira vez que abre, o app pede permissão para enviar notificações. Toque em uma notificação para abrir o conteúdo: uma tarefa aparece na sua lista, destacada; a notificação da manhã abre o dia de hoje em **Calendário**; o resumo da equipe abre Tarefas; e uma pergunta do Fleet abre a tarefa correspondente. O texto de uma tarefa não passa pela Apple, pelo Google nem pelo serviço da The Machine. Eles só transmitem uma mensagem fixa, como "Uma tarefa precisa de você".

Em seguida, o app pede à sua Machine o título e a próxima etapa da tarefa, como "Responder ao Sam", com "Enviar para Sam: terça-feira às 10h funciona". A notificação da manhã mostra o que está pendente e o horário da sua primeira reunião; o resumo da equipe mostra os primeiros itens; e uma atualização do Fleet mostra o que aconteceu. Se o app não conseguir acessar sua Machine, a mensagem fixa continua aparecendo. No Android, a notificação informa quantas tarefas estão pendentes, como "2 tarefas precisam de você".

Uma notificação tem as opções **Adiar** (até amanhã) e **Marcar como feito**, além de **Fazer** para uma tarefa que ainda não começou. Elas funcionam depois que você desbloqueia o celular, sem precisar abrir o app. O envio e as etapas finais sempre abrem o app. Há uma notificação por tarefa: "Preparando" muda para "Pronta", e a notificação desaparece quando a tarefa é concluída ou adiada, pelo app ou em outro lugar.

Quando uma etapa que você confirmou é concluída, a notificação mostra **Feito** e o que aconteceu até você tocar em **Entendi** em Tarefas. No iPhone, isso pode esperar até a próxima vez que você abrir o app.

Com **Texto nas notificações** desativado em **Configurações**, **Segurança**, a mensagem fixa continua aparecendo. O mesmo acontece se a tela bloqueada estiver configurada para ocultar o conteúdo das notificações. Quando não há conteúdo que possa ser exibido, aparece "Toque para abrir". Se o celular não conseguir acessar sua Machine quando uma notificação chegar, os detalhes aparecem quando ele voltar a ficar online.

Elas seguem as mesmas regras das notificações push na web: o que você escolheu para cada tipo em [Notificações](notifications.md), seu [horário de trabalho](work-hours.md) e nenhuma notificação enquanto você estiver usando um painel.

Cada celular com o app aparece em **Configurações**, **Notificações** como **Celular com o app**. **Remover** interrompe as notificações nesse celular. Uma Machine hospedada por você precisa da The Machine Network para enviá-las. O app funciona sem elas.

## Siri

No iPhone e no iPad, a Siri funciona com a The Machine sem precisar configurar nada. Diga o nome do app no pedido, como "Adicione uma tarefa na The Machine". Os mesmos atalhos também estão no app Atalhos.

- "Adicione uma tarefa", com suas próprias palavras.
- "O que está em aberto com alguém": suas tarefas e promessas em aberto com uma pessoa ou empresa.
- "O que eu prometi": suas promessas em aberto, começando pela que vence primeiro.
- "Adie uma tarefa" (até amanhã) ou "Marque uma tarefa como feita".
- "Envie um rascunho" por e-mail, chat ou em um documento: a Siri mostra e lê para quem será enviado, o assunto, o rascunho completo e os anexos, depois pede sua confirmação. Ele é enviado após 10 segundos, então você ainda pode tocar em **Desfazer** no chat da tarefa. Se o rascunho mudar nesse meio-tempo, a Siri lê a nova versão e pergunta de novo. A atividade informa que ele foi aprovado com a Siri.

A Siri só funciona com o celular desbloqueado. É preciso ter uma Machine na versão mais recente.

## Notificações do celular (Android)

O app para Android também pode encaminhar as notificações do celular para sua Machine, para que mensagens de qualquer app cheguem às suas tarefas. Primeiro, ele explica como isso funciona e depois abre as configurações do Android para permitir o acesso às notificações. Consulte [Notificações do Android](android.md).

## Relógio Wear OS

O app para Android inclui um app complementar para Wear OS 4 e versões posteriores, sem precisar entrar separadamente. Ele permite usar [Converse ao vivo](talk-live.md#on-your-watch) no pulso, com uma complicação e um bloco para suas principais tarefas (**Conversa**, **Marcar como feito** e **Adiar**), além de gravar notas de reunião. Consulte [App de relógio para Wear OS](wear-os.md).

## Compartilhar com a The Machine

Em qualquer app, toque em Compartilhar e escolha The Machine. Uma **Nova tarefa** abre com o texto, o link ou os arquivos compartilhados. Confira, adicione uma data se quiser e adicione a tarefa. Nada é adicionado antes de você confirmar.

Só um arquivo já basta, como uma fatura ou uma carta. Sua Machine lê o texto de um PDF e preenche a tarefa: o que é, a próxima etapa e a data. O arquivo vai direto para sua Machine e fica lá.

O painel instalado como app no Android também recebe itens compartilhados. Basta escolhê-lo na folha de compartilhamento.

Os planos e as cobranças não aparecem no app. **Abrir conta** continua disponível em **Configurações** para você excluir sua conta.
