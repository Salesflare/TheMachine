---
title: O app para celular
area: getting-started
summary: Use a The Machine no iPhone e no Android: receba notificações das suas tarefas, compartilhe conteúdo de qualquer app com a The Machine e grave notas de reunião no Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: fc1cf68e0edde42b
---
O app para celular abre seu próprio painel, com a mesma conta usada na versão web. Baixe na [App Store](https://apps.apple.com/app/id6829875215) para iPhone e iPad ou no [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

A tarefa **Aproveite mais a The Machine**, no topo da lista de tarefas, sugere o app. No navegador do celular, **Baixar** abre a loja. Em um celular configurado para mostrar sites para computador, o app mostra os links das duas lojas. No computador, ele mostra um QR code para escanear com o celular e links para as duas lojas.

Em qualquer celular, [themachine.computer/app](https://themachine.computer/app) abre a loja certa. Em **Configurações**, **Apps** mostra as duas lojas no topo ou apenas a loja do seu celular, se você estiver usando um celular. No computador, também aparece o app para Windows, Mac e Linux: veja [O app para computador](desktop-app.md).

## Conectar o app

Em uma Machine hospedada, o app entra na sua conta. Em uma Machine auto-hospedada, abra **Configurações** e **Apps** em um computador. Abaixo das lojas, **Não está na Network?** mostra um código. Instale o app e escaneie o código com a câmera do celular ou digite no app o endereço exibido abaixo dele. O app pede confirmação antes de se conectar, e o login da sua Machine continua sendo necessário.

Ao tocar em **Entrar com** um serviço em **Conexões** (Shortcut, Notion, Slack, Zoom e outros), a tela de login do serviço aparece no celular. Quando terminar, você volta ao app, e a nova conexão aparece em **Conexões** automaticamente.

Quando o app não consegue acessar sua Machine, ele avisa e tenta de novo automaticamente. No Mac, o app também reabre a página automaticamente se a janela voltar em branco depois de suspender, e a mensagem de chat que você estava escrevendo reaparece. No Mac ou no iPad com teclado, pressione Cmd+R para carregar a página de novo.

## Os links abrem o app

Em uma Machine hospedada, um link para seu painel abre no app quando você o acessa pelo celular, como **Abrir na The Machine** ou **Chat** em uma tarefa no Todoist, Microsoft To Do ou Google Tasks. O link abre a tarefa ou o chat dela.

Os outros links para seu painel, links para a Machine de outra pessoa e links sem o app instalado continuam abrindo no navegador. Os links de uma Machine auto-hospedada também continuam abrindo no navegador: um app só pode assumir endereços para os quais foi criado.

## Notificações

Na primeira vez que abre, o app pede permissão para enviar notificações. Toque em uma notificação para abrir o conteúdo: uma tarefa aparece destacada na sua lista, a notificação da manhã abre o dia de hoje no **Calendário**, o resumo da equipe abre a lista de tarefas, e uma pergunta do Fleet abre a tarefa correspondente. O texto das tarefas não passa pela Apple, pelo Google nem pelo serviço da The Machine. Esses serviços só transmitem uma frase fixa, como "Uma tarefa precisa de você".

Depois, o app pede à sua Machine o título e a próxima etapa da tarefa, como "Responder ao Sam" com "Enviar para Sam: terça-feira, às 10h funciona". A notificação da manhã mostra o que está pendente e o horário da sua primeira reunião; o resumo da equipe, os primeiros itens; e uma atualização do Fleet, o que aconteceu. Se não conseguir acessar sua Machine, a frase fixa continua aparecendo. No Android, ela informa quantas tarefas estão pendentes, como "2 tarefas precisam de você".

Uma notificação tem as opções **Adiar** (até amanhã) e **Marcar como feito**, além de **Fazer** para uma tarefa que ainda não começou. Elas funcionam depois que você desbloqueia o celular, sem abrir o app. O envio e as etapas finais sempre abrem o app. Há uma notificação por tarefa: "Preparando" muda para "Pronta", e a notificação desaparece quando a tarefa é concluída ou adiada, no app ou em outro lugar.

Quando uma etapa que você confirmou é concluída, a notificação mostra **Feito** e o que aconteceu, até você tocar em **Entendi** na lista de tarefas. No iPhone, isso pode esperar até a próxima vez que você abrir o app.

Se você desativar **Texto nas notificações** em **Configurações**, **Segurança**, o app mantém a frase fixa. O mesmo vale para uma tela bloqueada que oculta o conteúdo das notificações. Se não houver nada que possa ser mostrado, a notificação diz "Toque para abrir". Se o celular não conseguir acessar sua Machine quando uma notificação chegar, os detalhes aparecem quando ele voltar a ficar online.

As notificações seguem as mesmas regras das notificações push na web: suas escolhas para cada tipo em [Notificações](notifications.md), seu [horário de trabalho](work-hours.md) e nenhuma notificação enquanto você estiver usando um painel.

Cada celular com o app aparece em **Configurações**, **Notificações** como **Celular com o app**. **Remover** desativa as notificações nele. Uma Machine auto-hospedada precisa da The Machine Network para enviar notificações. O app funciona sem elas.

## Siri

No iPhone e no iPad, a Siri funciona com a The Machine sem nenhuma configuração. Diga o nome do app no pedido, como "Adicione uma tarefa na The Machine". Os mesmos atalhos também estão no app Atalhos.

- "Adicione uma tarefa", do seu jeito.
- "O que está em aberto com alguém": suas tarefas em aberto e promessas com uma pessoa ou empresa.
- "O que eu prometi": suas promessas em aberto, começando pelas que vencem primeiro.
- "Adie uma tarefa" (até amanhã) ou "Marque uma tarefa como feita".
- "Envie um rascunho", por e-mail, chat ou em um documento: a Siri mostra e lê para quem vai, o assunto, o rascunho inteiro e os anexos, e depois pede sua confirmação. O rascunho é enviado após 10 segundos, então você ainda pode tocar em **Desfazer** no chat da tarefa. Se o rascunho mudar nesse intervalo, a Siri lê a nova versão e pergunta de novo. A atividade informa que o envio foi aprovado com a Siri.

A Siri só funciona com o celular desbloqueado. É preciso ter uma Machine na versão mais recente.

## Notificações do celular (Android)

O app para Android também pode encaminhar as notificações do celular para sua Machine, para que mensagens de qualquer app cheguem às suas tarefas. Primeiro, ele explica o recurso e depois abre as configurações do Android para permitir o acesso às notificações. Veja [Notificações do Android](android.md).

## Gravar notas de reunião (Android)

Toque e mantenha pressionado o ícone da The Machine e toque em **Gravar reunião**, ou adicione o bloco **Gravar reunião** às Configurações rápidas ou o widget à tela inicial. A tela lembra você de avisar às pessoas na reunião que a gravação será feita. A gravação só começa quando você toca em **Iniciar gravação**.

A gravação continua com a tela desligada ou enquanto você usa outro app. A notificação mostra o tempo, além das opções **Pausar**, **Retomar** e **Parar**. Uma chamada pausa a gravação, que recomeça quando a chamada termina. É possível gravar até 2 horas de áudio.

Sua Machine transforma a gravação em notas de reunião e tarefas de follow-up, como faz com uma gravação do [relógio](wear-os.md#record-meeting-notes). Ela usa o nome da reunião no calendário como título das notas quando há exatamente uma reunião nesse horário. Cada trecho de 30 segundos é apagado do celular assim que sua Machine o recebe.

Sem conexão, a gravação fica no celular e é enviada quando você voltar a ficar online. **Gravar reunião** mostra a gravação com as opções **Enviar agora** e **Descartar**. Se o app for fechado durante a gravação, o que já foi gravado é salvo e enviado.

## Relógio Wear OS

O app para Android vem com um app complementar para Wear OS 4 ou posterior, sem precisar entrar separadamente. Ele permite usar o [Converse ao vivo](talk-live.md#on-your-watch) pelo pulso, além de ter uma complicação, um bloco e uma lista de tarefas (**Conversar**, **Marcar como feito** e **Adiar**) e gravar notas de reunião. Veja [App da The Machine para Wear OS](wear-os.md).

## Compartilhar com a The Machine

Em qualquer app, toque em Compartilhar e escolha The Machine. A opção **Nova tarefa** abre com o texto, o link ou os arquivos que você compartilhou. Confira, adicione uma data se quiser e adicione a tarefa. Nada é adicionado antes disso.

Você também pode compartilhar só um arquivo, como uma fatura ou uma carta. Sua Machine lê o texto de um PDF e preenche a tarefa: o que é, a próxima etapa e a data. O arquivo vai direto para sua Machine e fica lá.

No Android, o painel instalado como app também recebe conteúdo compartilhado. Basta escolhê-lo na tela de compartilhamento.

Planos e cobrança não aparecem no app. **Abrir conta** continua em **Configurações**, para você excluir sua conta.
