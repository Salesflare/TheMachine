---
title: O app para celular
area: getting-started
summary: Use a The Machine no iPhone e no Android: receba notificações das suas tarefas, compartilhe conteúdo de qualquer app com a The Machine e grave reuniões no Android.
covers: mobile-app
code: machine/notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 2f2b8815afdd6b94
---
O app para celular abre seu painel, com a sessão iniciada como na versão web. Baixe pela [App Store](https://apps.apple.com/app/id6829875215) para iPhone e iPad ou pelo [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

A tarefa **Aproveite mais a The Machine**, no topo de Tarefas, sugere o app. No navegador do celular, **Baixar** abre a loja. Se o celular estiver configurado para mostrar sites para computador, você verá os links das duas lojas. No computador, aparece um QR code para escanear com o celular, além dos links das duas lojas.

Em qualquer celular, [themachine.computer/app](https://themachine.computer/app) abre a loja certa. Em **Configurações**, **Apps**, você encontra os links das duas lojas no topo ou apenas o da loja do seu celular. No computador, também aparece o app para Windows, Mac e Linux. Saiba mais em [O app para computador](desktop-app.md).

## Conectar

Em uma Machine hospedada, o app entra com sua conta. Em uma Machine auto-hospedada, abra **Configurações**, **Apps** em um computador. Abaixo das lojas, **Não está na Network?** mostra um código. Instale o app e escaneie o código com a câmera do celular ou digite no app o endereço que aparece abaixo dele. O app pede sua autorização antes de se conectar, e o login da sua Machine continua valendo.

No Android, **Sair**, em **Configurações**, **Conta**, leva você de volta à tela de login do app.

**Entrar com** um serviço em **Conexões** (Shortcut, Notion, Slack, Zoom e outros) abre a tela de login do celular. Depois de entrar, você volta ao app, e a nova conexão aparece em **Conexões** automaticamente.

Quando o app não consegue acessar sua Machine, avisa e tenta de novo automaticamente. No Mac, o app também abre a página novamente quando a janela volta em branco depois de sair do repouso. A mensagem de chat que você estava escrevendo também reaparece. No Mac ou no iPad com teclado, pressione Cmd+R para carregar a página novamente.

## Os links abrem o app

Em uma Machine hospedada, um link para seu painel abre no app quando você acessa pelo celular, como **Abrir na The Machine** ou **Chat** em uma tarefa no Todoist, no Microsoft To Do ou no Google Tasks. O app abre a tarefa ou o chat dela.

O link **Abrir na The Machine** no corpo de uma cópia do TickTick também abre a tarefa no app.

Outros links para seu painel, links para a Machine de outra pessoa e links sem o app instalado continuam abrindo no navegador. Os links de uma Machine auto-hospedada continuam abrindo no navegador: um app só pode abrir endereços com os quais foi criado.

## Notificações

Na primeira vez que abre, o app pede permissão para enviar notificações. Toque em uma notificação para abrir o conteúdo correspondente: uma tarefa aparece na sua lista, destacada; a mensagem da manhã abre o **Calendário** de hoje; o resumo da equipe abre Tarefas; e uma pergunta do Fleet abre a tarefa correspondente. O texto de uma tarefa não passa pelos serviços da Apple, do Google ou da The Machine. Eles só recebem uma mensagem fixa, como “Uma tarefa precisa de você”.

Em seguida, o app pede à sua Machine o título e o próximo passo da tarefa, como “Responder ao Sam” e “Enviar para Sam: terça-feira, às 10h, funciona”. A mensagem da manhã mostra o que está pendente e o horário da sua primeira reunião; o resumo da equipe mostra os primeiros itens; e uma atualização do Fleet mostra o que aconteceu. Se o app não consegue acessar sua Machine, a mensagem fixa continua aparecendo. No Android, a notificação informa quantas tarefas estão pendentes, como “2 tarefas precisam de você”.

Uma notificação tem as opções **Adiar** (até amanhã) e **Marcar como feita**, além de **Fazer** para uma tarefa que ainda não começou. Elas funcionam depois que você desbloqueia o celular, sem precisar abrir o app. Para enviar algo e concluir etapas finais, o app sempre precisa ser aberto. Há uma notificação por tarefa: “Preparando” muda para “Pronta”, e a notificação desaparece quando a tarefa é concluída ou adiada, no app ou em outro lugar.

Quando uma etapa confirmada é concluída, a notificação mostra **Feito** e o que aconteceu, até você tocar em **Entendi** em Tarefas. No iPhone, ela pode continuar aparecendo até a próxima vez que você abrir o app.

Se você desativar **Texto nas notificações** em **Configurações**, **Segurança**, o app mantém a mensagem fixa. O mesmo acontece quando a tela bloqueada oculta o conteúdo das notificações. Se não houver nada que possa mostrar, aparece “Toque para abrir”. Se o celular não conseguir acessar sua Machine quando a notificação chegar, os detalhes aparecem assim que ele voltar a ficar online.

As notificações seguem as mesmas regras das notificações push na web: suas escolhas por tipo em [Notificações](notifications.md), seu [horário de trabalho](work-hours.md) e nenhuma notificação enquanto você estiver usando um painel.

Cada celular com o app aparece em **Configurações**, **Notificações**, como **Celular com o app**. **Remover** interrompe as notificações desse celular. Uma Machine auto-hospedada precisa da The Machine Network para enviar notificações. O app funciona sem elas.

No celular, toque em **Enviar um teste**, em **Este dispositivo**. Se o teste disser que as notificações estão desativadas e aparecer **Ativar**, toque nessa opção para configurar o celular novamente.

## Siri

No iPhone e no iPad, a Siri funciona com a The Machine sem precisar configurar nada. Inclua o nome do app no pedido, como “Adicione uma tarefa na The Machine”. Os mesmos atalhos estão disponíveis no app Atalhos.

- “Adicione uma tarefa”, do jeito que preferir.
- “O que está em aberto com alguém”: suas tarefas e promessas em aberto com uma pessoa ou empresa.
- “O que eu prometi”: suas promessas em aberto, começando pela que vence primeiro.
- “Adie uma tarefa” (até amanhã) ou “Marque uma tarefa como feita”.
- “Envie um rascunho”, por e-mail, chat ou em um documento: a Siri mostra e lê para quem será enviado, o assunto, o rascunho inteiro e os anexos, e pede sua confirmação. O rascunho é enviado após 10 segundos. Nesse intervalo, você ainda pode tocar em **Desfazer** no chat da tarefa. Se o rascunho mudar nesse meio-tempo, a Siri lê a nova versão e pede sua confirmação novamente. A atividade informa que o envio foi aprovado com a Siri.

A Siri só funciona com o celular desbloqueado. É preciso ter uma Machine na versão mais recente.

## Notificações do celular (Android)

O app para Android também pode encaminhar as notificações do celular para sua Machine, para que mensagens de qualquer app cheguem às suas tarefas. Primeiro, o app explica como isso funciona e depois abre as configurações do Android para permitir o acesso às notificações. Saiba mais em [Notificações do Android](android.md).

## Gravar notas de reunião (Android)

No app para Android, toque em **+** no topo e escolha **Gravar reunião**. A tela lembra você de avisar às pessoas da reunião que a gravação será feita. A gravação só começa quando você toca em **Iniciar gravação**.

Para abrir a gravação sem entrar no app, toque e mantenha pressionado o ícone da The Machine e toque em **Gravar reunião**. Você também pode adicionar o bloco **Gravar reunião** às Configurações rápidas ou o widget à tela inicial.

A gravação continua com a tela apagada ou enquanto você usa outro app. A notificação mostra a duração e as opções **Pausar**, **Retomar** e **Parar**. Uma chamada pausa a gravação, que continua quando a chamada termina. É possível gravar até 2 horas de áudio.

Sua Machine transforma a gravação em notas de reunião e tarefas de follow-up, como faz com uma gravação do [relógio](wear-os.md#record-meeting-notes). Se houver exatamente uma reunião no calendário nesse horário, as notas recebem o nome dela. Cada trecho de 30 segundos é apagado do celular assim que sua Machine o recebe.

No início de uma reunião presencial do seu calendário, com outra pessoa e sem link de vídeo, o celular pergunta **Gravar <meeting>?**. Toque para abrir **Gravar reunião** com o nome da reunião e, em seguida, toque em **Iniciar gravação**. As notas serão adicionadas a essa reunião. Desative **Sugerir gravação de reuniões presenciais** na mesma tela.

Se não houver conexão, a gravação fica no celular e é enviada quando você voltar a ficar online. **Gravar reunião** mostra a gravação com as opções **Enviar agora** e **Descartar**. **Descartar** remove a gravação pendente do celular e da lista. Se não for possível removê-la, ela continua na lista para você tentar de novo.

Se o app for fechado durante a gravação, o que foi gravado até então é mantido e enviado.

## Relógio Wear OS

O app para Android inclui um app complementar para Wear OS 4 ou posterior, sem precisar entrar separadamente. No pulso, você pode usar o [Converse ao vivo](talk-live.md#on-your-watch) completo, uma complicação, um bloco e uma lista de tarefas (**Falar**, **Marcar como feita** e **Adiar**), além de gravar notas de reunião. Saiba mais em [App para relógios Wear OS](wear-os.md).

## Compartilhar com a The Machine

Em qualquer app, toque em Compartilhar e escolha The Machine. Uma **Nova tarefa** abre com o texto, link ou arquivo que você compartilhou. Confira o conteúdo, adicione uma data se quiser e adicione a tarefa. Nada é adicionado até você confirmar.

No iPhone ou iPad, compartilhe vários itens em sequência e abra o app depois. Eles estarão todos lá, na ordem em que foram compartilhados. Se algum item não couber em uma tarefa (5 arquivos), ele aparecerá na próxima vez que você abrir o app.

Um arquivo sozinho já basta, como uma fatura ou uma carta. Sua Machine lê o texto de um PDF e preenche a tarefa com o que é, o próximo passo e a data. O arquivo vai direto para sua Machine e fica lá.

O painel instalado como app no Android também aceita compartilhamentos. Basta escolhê-lo na tela de compartilhamento.

Planos e cobranças não aparecem no app. **Abrir conta** continua disponível em **Configurações** para você excluir sua conta.
