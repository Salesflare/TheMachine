---
title: O app para celular
area: getting-started
summary: Use The Machine como app no iPhone e no Android: receba notificações das suas tarefas e compartilhe conteúdo de qualquer app com The Machine.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice
translated: e02b9483d5dca2b5
---
O app para celular abre seu próprio painel, com a mesma conta usada na versão web. Baixe-o na [App Store](https://apps.apple.com/app/id6829875215) para iPhone e iPad ou no [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

A tarefa **Aproveite mais a The Machine**, no topo de Tarefas, sugere o app. No navegador do celular, **Baixar** abre a loja. Em um celular configurado para mostrar sites para computador, o app mostra os links das duas lojas. No computador, mostra um código QR para escanear com o celular e links para as duas lojas.

Em qualquer celular, [themachine.computer/app](https://themachine.computer/app) abre a loja certa. Em **Configurações**, **Apps**, você encontra as duas lojas no topo ou apenas a loja do seu celular, se estiver usando um celular. No computador, também aparece o app para Windows, Mac e Linux. Veja [O app para computador](desktop-app.md).

## Conectar o app

Em uma Machine hospedada, o app faz login com sua conta. Em uma Machine auto-hospedada, abra **Configurações** e **Apps** no computador. Abaixo das lojas, **Não está na Network?** mostra um código. Instale o app e escaneie o código com a câmera do celular ou digite no app o endereço mostrado abaixo dele. O app pede sua autorização antes de se conectar, e o login da sua Machine continua valendo.

Ao tocar em **Entrar com** um serviço em **Conexões** (Shortcut, Notion, Slack, Zoom e outros), a tela de login do serviço abre no celular. Quando terminar, você volta ao app, e a nova conexão aparece automaticamente em **Conexões**.

Quando o app não consegue acessar sua Machine, ele avisa e tenta de novo automaticamente. No Mac, o app também reabre a página automaticamente se a janela voltar em branco depois de suspender. Uma mensagem de chat que você estava escrevendo também reaparece. No Mac ou no iPad com teclado, Cmd+R recarrega a página.

## Os links abrem o app

Em uma Machine hospedada, um link para seu painel abre no app quando você o acessa pelo celular. Isso inclui **Abrir no The Machine** ou **Chat** em uma tarefa no Todoist, Microsoft To Do ou Google Tasks. O link abre a tarefa ou o chat dela.

Outros links para seu painel, links para a Machine de outra pessoa e links sem o app instalado continuam abrindo no navegador. Os links de uma Machine auto-hospedada continuam abrindo no navegador: um app só pode reivindicar os endereços para os quais foi criado.

## Notificações

Na primeira vez que abre, o app pede permissão para enviar notificações. Toque em uma notificação para abrir o conteúdo relacionado: uma tarefa aparece destacada na sua lista, a notificação da manhã abre o dia de hoje no **Calendário**, o resumo da equipe abre Tarefas e uma pergunta do Fleet abre a tarefa correspondente. O texto de uma tarefa nunca passa pela Apple, pelo Google nem pelo serviço da The Machine. Eles só recebem uma mensagem fixa, como “Uma tarefa precisa de você”.

Em seguida, o app pede à sua própria Machine o título e a próxima etapa da tarefa, por exemplo, “Responder ao Sam” e “Enviar para Sam: terça-feira às 10h funciona”. A notificação da manhã mostra o que está pendente e o horário da sua primeira reunião; o resumo da equipe mostra os primeiros itens; e uma atualização do Fleet informa o que aconteceu. Quando não consegue acessar sua Machine, o app mantém a mensagem fixa. No Android, a mensagem informa quantas tarefas estão pendentes, como “2 tarefas precisam de você”.

Uma notificação tem as opções **Adiar** (até amanhã) e **Marcar como feito**, além de **Fazer** para uma tarefa que ainda não começou. Elas funcionam depois que você desbloqueia o celular, sem abrir o app. O envio e as etapas finais sempre abrem o app. Há uma notificação por tarefa: “Preparando” muda para “Pronta”, e a notificação desaparece quando a tarefa é feita ou adiada, neste celular ou em qualquer outro lugar.

Quando uma etapa que você confirmou é concluída, a notificação mostra **Feito** e o que aconteceu, até você tocar em **Entendi** em Tarefas. No iPhone, isso pode esperar até a próxima vez que você abrir o app.

Com **Texto nas notificações** desativado em **Configurações**, **Segurança**, o app mantém a mensagem fixa. O mesmo acontece quando a tela bloqueada oculta o conteúdo das notificações. Se não houver nada que possa ser mostrado, aparece “Toque para abrir”. Se o celular não conseguir acessar sua Machine quando uma notificação chegar, os detalhes aparecem quando ele voltar a ficar on-line.

As notificações seguem as mesmas regras das notificações push na web: suas escolhas por tipo em [Notificações](notifications.md), seu [horário de trabalho](work-hours.md) e nenhuma notificação enquanto você estiver usando um painel.

Cada celular com o app aparece em **Configurações**, **Notificações**, como **Celular com o app**. **Remover** desativa as notificações nesse celular. Uma Machine auto-hospedada precisa da The Machine Network para enviá-las, mas o app funciona sem elas.

## Siri

No iPhone e no iPad, a Siri funciona com The Machine sem nenhuma configuração. Diga o nome do app no pedido, como “Adicionar uma tarefa no The Machine”. Os mesmos atalhos estão disponíveis no app Atalhos.

- “Adicionar uma tarefa”, com suas próprias palavras.
- “O que está em aberto com alguém”: suas tarefas e promessas em aberto com uma pessoa ou empresa.
- “O que eu prometi”: suas promessas em aberto, começando pelas que vencem primeiro.
- “Adiar uma tarefa” (até amanhã) ou “Marcar uma tarefa como feita”.
- “Enviar um rascunho”, por e-mail, chat ou em um documento: a Siri mostra e lê o destinatário, o assunto, o rascunho completo e os anexos, e depois pede sua confirmação. O envio acontece após 10 segundos, então você ainda pode tocar em **Desfazer** no chat da tarefa. Se o rascunho mudar nesse meio-tempo, a Siri lê a nova versão e pede confirmação novamente. A atividade informa que o envio foi aprovado com a Siri.

A Siri só funciona com o celular desbloqueado. É preciso ter uma Machine na versão mais recente.

## Notificações do seu celular (Android)

O app para Android também pode encaminhar as notificações do celular para sua Machine, para que mensagens de qualquer app cheguem às suas tarefas. Primeiro, o app explica como isso funciona e depois abre as configurações do Android para permitir o acesso às notificações. Veja [Notificações do Android](android.md).

## Compartilhar com The Machine

Em qualquer app, toque em Compartilhar e escolha The Machine. Uma **Nova tarefa** abre com o texto, o link ou os arquivos que você compartilhou. Confira o conteúdo, adicione uma data se quiser e crie a tarefa. Nada é adicionado sem sua confirmação.

Você também pode compartilhar apenas um arquivo, como uma fatura ou uma carta. Sua Machine lê o texto de um PDF e preenche a tarefa com o que é o documento, a próxima etapa e a data. O arquivo vai direto para sua Machine e fica lá.

No Android, também dá para compartilhar conteúdo com o painel instalado como app. Basta selecioná-lo na folha de compartilhamento.

Os planos e a cobrança não aparecem no app. **Abrir conta** continua disponível em **Configurações** para excluir sua conta.
