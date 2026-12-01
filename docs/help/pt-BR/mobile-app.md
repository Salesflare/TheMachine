---
title: O app para celular
area: getting-started
summary: A The Machine como app para iPhone e Android: notificações de tarefas e compartilhamento com a The Machine a partir de qualquer app.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice
translated: aaa455a08eb6dd9d
---
O app para celular abre seu próprio painel, com a mesma conta usada na versão web. Baixe-o na [App Store](https://apps.apple.com/app/id6829875215) para iPhone e iPad ou no [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

A tarefa **Aproveite mais a The Machine**, no topo de Tarefas, sugere o app. No navegador do celular, **Baixar** abre a loja. Se o celular estiver configurado para exibir sites para computador, aparecem os links das duas lojas. No computador, aparece um QR code para escanear com o celular, além dos links das duas lojas.

Em qualquer celular, [themachine.computer/app](https://themachine.computer/app) abre a loja certa. Em **Configurações**, **Apps**, aparecem as duas lojas no topo ou apenas a loja do celular, se você estiver no celular. No computador, também aparece o app para Windows, Mac e Linux: veja [O app para computador](desktop-app.md).

## Conectar

Em uma Machine hospedada, o app entra na sua conta. Em uma Machine auto-hospedada, abra **Configurações**, **Apps** no computador. Abaixo das lojas, **Não está na Network?** exibe um código. Instale o app e escaneie o código com a câmera do celular ou digite no app o endereço que aparece abaixo dele. O app pede sua autorização antes de se conectar, e o login da sua Machine continua valendo.

Ao tocar em **Entrar com** um serviço em **Conexões** (Shortcut, Notion, Slack, Zoom e outros), abre a tela de login do celular. Quando terminar, você volta ao app, e a nova conexão aparece em **Conexões** automaticamente.

Quando o app não consegue se conectar à sua Machine, avisa e tenta de novo automaticamente. No Mac, o app também recarrega a página automaticamente se a janela voltar em branco depois de suspender, e a mensagem de chat que você estava escrevendo também reaparece. No Mac ou no iPad com teclado, Cmd+R recarrega a página.

## Notificações

Na primeira vez que abre, o app pede permissão para enviar notificações. Toque em uma delas para abrir o conteúdo correspondente: uma tarefa aparece destacada na sua lista, a notificação da manhã abre o dia de hoje no **Calendário**, o resumo da equipe abre Tarefas e uma pergunta do Fleet abre a tarefa correspondente. O texto de uma tarefa nunca passa pela Apple, pelo Google ou pelo serviço da The Machine. Eles só transmitem uma frase fixa, como “Uma tarefa precisa de você”.

Em seguida, o app pede à sua Machine o título e a próxima etapa da tarefa, como “Responder ao Sam”, com “Enviar para Sam: terça-feira às 10h funciona”. A notificação da manhã mostra o que está por vir e o horário da sua primeira reunião; o resumo da equipe mostra os primeiros itens; uma atualização do Fleet mostra o que aconteceu. Se não conseguir se conectar à sua Machine, a frase fixa continua aparecendo. No Android, a notificação informa quantas tarefas estão esperando, como “2 tarefas precisam de você”.

Uma notificação tem **Adiar** (até amanhã) e **Marcar como feito**, além de **Fazer** para uma tarefa que ainda não foi iniciada. Essas ações funcionam depois que você desbloqueia o celular, sem abrir o app. O envio e as etapas finais sempre abrem o app. Há uma notificação por tarefa: “Preparando” muda para “Para revisar”, e ela desaparece quando a tarefa é concluída ou adiada, aqui ou em qualquer outro lugar.

Quando uma etapa que você confirmou é concluída, a notificação mostra **Feito** e o que aconteceu, até você tocar em **Entendi** em Tarefas. No iPhone, você pode fazer isso na próxima vez que abrir o app.

Com **Texto nas notificações** desativado em **Configurações**, **Segurança**, o app mantém a frase fixa. O mesmo acontece quando a tela de bloqueio oculta o conteúdo das notificações. Se não houver nada que possa ser exibido, aparece “Toque para abrir”. Se o celular não conseguir se conectar à sua Machine quando uma notificação chegar, os detalhes aparecem assim que ele voltar a ficar online.

Elas seguem as mesmas regras das notificações push na web: suas escolhas para cada tipo em [Notificações](notifications.md), seu [horário de trabalho](work-hours.md) e nenhuma notificação enquanto você estiver usando um painel.

Cada celular com o app aparece em **Configurações**, **Notificações**, como **Celular com o app**. **Remover** interrompe as notificações desse celular. Uma Machine auto-hospedada precisa da The Machine Network para enviá-las. O app funciona sem elas.

## Siri

No iPhone e no iPad, a Siri funciona com a The Machine sem nenhuma configuração. Diga o nome do app no pedido, como “Adicione uma tarefa na The Machine”. Os mesmos atalhos estão no app Atalhos.

- “Adicione uma tarefa”, com suas próprias palavras.
- “O que está em aberto com alguém”: suas tarefas e promessas em aberto com uma pessoa ou empresa.
- “O que eu prometi”: suas promessas em aberto, começando pelas que vencem primeiro.
- “Adie uma tarefa” (até amanhã) ou “Marque uma tarefa como feita”.
- “Envie um rascunho”, por e-mail, chat ou em um documento: a Siri mostra e lê para quem será enviado, o assunto, o rascunho completo e os anexos, e pede sua confirmação. O envio acontece após 10 segundos, então você ainda pode **Desfazer** no chat da tarefa. Se o rascunho mudar nesse meio-tempo, a Siri lê a nova versão e pergunta de novo. A atividade informa que o envio foi aprovado com a Siri.

A Siri só funciona com o celular desbloqueado. É necessário ter uma Machine na versão mais recente.

## Notificações do celular (Android)

O app para Android também pode encaminhar as notificações do celular para sua Machine, para que mensagens de qualquer app cheguem às suas tarefas. Primeiro, ele explica como isso funciona e, em seguida, abre as configurações do Android para permitir o acesso às notificações. Veja [Notificações do Android](android.md).

## Compartilhar com a The Machine

Em qualquer app, toque em Compartilhar e escolha The Machine. Uma **Nova tarefa** será aberta com o texto, o link ou os arquivos que você compartilhou. Confira, adicione uma data se quiser e adicione a tarefa. Nada é adicionado até você confirmar.

Um arquivo sozinho já basta, como uma fatura ou uma carta. Sua Machine lê o texto de um PDF e preenche a tarefa: o que é, a próxima etapa e a data. O arquivo vai direto para sua Machine e fica lá.

O painel instalado como app no Android também recebe compartilhamentos: escolha-o na folha de compartilhamento da mesma forma.

Os planos e a cobrança não aparecem no app. **Abrir conta** em **Configurações** continua disponível para excluir sua conta.
