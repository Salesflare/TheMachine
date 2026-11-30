---
title: O app para celular
area: getting-started
summary: A Machine como app no iPhone e no Android: notificações das suas tarefas e compartilhamento de qualquer app para a The Machine.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice
translated: 3c7e0bfcc2f0c290
---
O app para celular abre seu próprio painel, com a sessão iniciada como na versão web. Baixe-o na [App Store](https://apps.apple.com/app/id6829875215) para iPhone e iPad ou no [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

A tarefa **Aproveite mais a The Machine**, no topo de Tarefas, sugere o app. No navegador do celular, **Baixar** abre a loja. Em um celular configurado para exibir sites para computador, aparecem os links das duas lojas. No computador, aparece um QR code para escanear com o celular, além dos links das duas lojas.

Em qualquer celular, [themachine.computer/app](https://themachine.computer/app) abre a loja certa. Em **Configurações**, **Apps**, as duas lojas aparecem no topo, ou só a loja do celular, se você estiver usando um celular. No computador, também aparece o app para Windows, Mac e Linux: veja [O app para computador](desktop-app.md).

## Conectar o app

Em uma Machine hospedada, o app inicia a sessão com sua conta. Em uma Machine auto-hospedada, abra **Configurações**, **Apps** em um computador: abaixo das lojas, **Não está na Network?** mostra um código. Instale o app e escaneie o código com a câmera do celular ou digite no app o endereço que aparece abaixo dele. O app pede sua autorização antes de se conectar, e o login da sua Machine continua valendo.

Ao tocar em **Entrar com** um serviço em **Conexões** (Shortcut, Notion, Slack, Zoom e outros), aparece a tela de login do celular. Quando terminar, você volta ao app, e a nova conexão aparece em **Conexões** automaticamente.

Quando o app não consegue acessar sua Machine, ele avisa e tenta de novo automaticamente. Em um Mac, o app também recarrega a página quando a janela volta em branco depois de suspender, e a mensagem de chat que você estava escrevendo volta junto. Em um Mac ou iPad com teclado, Cmd+R recarrega a página.

## Notificações

O app pede permissão para enviar notificações na primeira vez que é aberto. Toque em uma para abrir o conteúdo: uma tarefa aparece na sua lista, destacada; a notificação da manhã abre o dia de hoje em **Calendário**; o resumo da equipe abre Tarefas; e uma pergunta do Fleet abre a tarefa correspondente. O texto de uma tarefa nunca passa pela Apple, pelo Google nem pelo serviço da The Machine: eles só recebem uma mensagem fixa, como "Uma tarefa precisa de você".

Em seguida, o app pede à sua própria Machine o título da tarefa e a próxima etapa, como "Responder ao Sam" com "Enviar para Sam: terça-feira às 10h funciona". A notificação da manhã mostra o que está pendente e o horário da sua primeira reunião; o resumo da equipe mostra os primeiros itens; e uma atualização do Fleet mostra o que aconteceu. Se não conseguir acessar sua Machine, o app mantém a mensagem fixa. No Android, a mensagem informa quantas tarefas estão pendentes, como "2 tarefas precisam de você".

Uma notificação tem as opções **Adiar** (até amanhã) e **Marcar como feito**, além de **Fazer** para uma tarefa que ainda não começou. Elas funcionam depois que você desbloqueia o celular, sem abrir o app. O envio e as etapas finais sempre abrem o app. Há uma notificação por tarefa: "Preparando" muda para "Pronta", e a notificação desaparece quando a tarefa é concluída ou adiada, aqui ou em qualquer outro lugar.

Quando uma etapa que você confirmou é concluída, a notificação mostra **Feito** e o que aconteceu, até você tocar em **Entendi** em Tarefas. No iPhone, você pode fazer isso na próxima vez que abrir o app.

Com **Texto nas notificações** desativado em **Configurações**, **Segurança**, o app mantém a mensagem fixa. O mesmo acontece quando a tela bloqueada oculta o conteúdo das notificações. Quando não há nada que possa ser exibido, aparece "Toque para abrir". Se o celular não conseguir acessar sua Machine quando uma notificação chegar, os detalhes aparecem assim que ele voltar a ficar online.

As notificações seguem as mesmas regras das notificações push na versão web: suas escolhas por tipo em [Notificações](notifications.md), seu [horário de trabalho](work-hours.md) e nenhuma notificação enquanto você estiver usando um painel.

Cada celular com o app aparece em **Configurações**, **Notificações** como **Celular com o app**. **Remover** desativa as notificações desse celular. Uma Machine auto-hospedada precisa da The Machine Network para enviar notificações; o app funciona sem elas.

## Siri

No iPhone e no iPad, a Siri funciona com a The Machine sem nenhuma configuração. Diga o nome do app no pedido, como "Adicionar uma tarefa na The Machine". Os mesmos atalhos estão no app Atalhos.

- "Adicionar uma tarefa", com as suas próprias palavras.
- "O que está em aberto com alguém": suas tarefas e promessas em aberto com uma pessoa ou empresa.
- "O que eu prometi": suas promessas em aberto, começando pelas que vencem primeiro.
- "Adiar uma tarefa" (até amanhã) ou "Marcar uma tarefa como feita".
- "Enviar um rascunho", por e-mail, chat ou em um documento: a Siri mostra e lê o destinatário, o assunto, o rascunho completo e os anexos, e depois pede sua confirmação. O envio acontece após 10 segundos, então você ainda pode **Desfazer** no chat da tarefa. Se o rascunho mudar nesse meio-tempo, a Siri lê a nova versão e pede confirmação novamente. A atividade informa que o envio foi aprovado com a Siri.

A Siri só funciona com o celular desbloqueado. Ela precisa de uma Machine atualizada para a versão mais recente.

## Compartilhar para a The Machine

Em qualquer app, toque em Compartilhar e escolha The Machine. Uma **Nova tarefa** abre com o texto, o link ou os arquivos que você compartilhou. Confira, adicione uma data se quiser e crie a tarefa. Nada é adicionado sem a sua confirmação.

Só um arquivo já basta, como uma fatura ou uma carta. Sua Machine lê o texto de um PDF e preenche a tarefa: o que é, a próxima etapa e a data. O arquivo vai direto para sua Machine e fica lá.

O painel instalado como app no Android também recebe itens compartilhados: escolha-o na folha de compartilhamento, do mesmo jeito.

Os planos e a cobrança não aparecem no app. **Abrir conta**, em **Configurações**, continua disponível para excluir sua conta.
