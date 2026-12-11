---
title: O app para celular
area: getting-started
summary: Use a The Machine no iPhone e no Android: receba notificações de tarefas, compartilhe conteúdo de qualquer app com a The Machine e grave notas de reunião no Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: d864501ca369bd22
---
O app para celular abre seu painel, com a mesma conta que você usa na web. Baixe na [App Store](https://apps.apple.com/app/id6829875215) para iPhone e iPad ou no [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

A tarefa **Aproveite mais a The Machine**, no topo de Tarefas, mostra onde baixar o app. No navegador do celular, **Baixar** abre a loja. Se o celular estiver configurado para mostrar sites para computador, o app mostra os links das duas lojas. No computador, aparece um QR code para escanear com o celular, além dos links das duas lojas.

Em qualquer celular, [themachine.computer/app](https://themachine.computer/app) abre a loja certa. Em **Configurações**, **Apps** mostra as duas lojas no computador ou apenas a loja do seu celular. No computador, também mostra o app para Windows, Mac e Linux. Saiba mais em [O app para computador](desktop-app.md).

## Conectar o app

Em uma Machine hospedada, o app entra na sua conta. Em uma Machine hospedada por você, abra **Configurações**, **Apps** no computador. Abaixo das lojas, **Não está na Network?** mostra um código. Instale o app e escaneie o código com a câmera do celular ou digite no app o endereço que aparece abaixo dele. O app pede sua confirmação antes de se conectar, e você ainda precisa entrar na sua Machine.

No Android, **Sair**, em **Configurações**, **Conta**, leva de volta à tela de entrada do app.

Ao tocar em **Entrar com** um serviço em **Conexões** (Shortcut, Notion, Slack, Zoom e outros), abre a tela de entrada desse serviço no celular. Quando terminar, você volta ao app, e a nova conexão aparece em **Conexões** automaticamente.

Se o app não conseguir acessar sua Machine, ele avisa e tenta de novo automaticamente. No Mac, o app também recarrega a página automaticamente se a janela voltar em branco depois de sair do modo de repouso. A mensagem de chat que você estava escrevendo também volta. No Mac ou no iPad com teclado, pressione Cmd+R para recarregar a página.

## Os links abrem o app

Em uma Machine hospedada, um link para seu painel abre no app quando você toca nele no celular. Isso inclui **Abrir na The Machine** ou **Chat** em uma tarefa no Todoist, Microsoft To Do ou Google Tasks. O link abre a tarefa ou o chat dela.

Outros links para seu painel, links para a Machine de outra pessoa e links sem o app instalado continuam abrindo no navegador. Os links de uma Machine hospedada por você continuam abrindo no navegador: um app só pode abrir endereços para os quais foi desenvolvido.

## Notificações

Na primeira vez que você abre o app, ele pede permissão para enviar notificações. Toque em uma notificação para abrir o conteúdo relacionado: uma tarefa aparece destacada na sua lista, a notificação da manhã abre hoje no **Calendário**, o resumo da equipe abre Tarefas e uma pergunta do Fleet abre a tarefa correspondente. O texto de uma tarefa nunca passa pela Apple, pelo Google nem pelo serviço da The Machine. Esses serviços só transmitem uma mensagem fixa, como “Uma tarefa precisa de você”.

Em seguida, o app pede à sua Machine o título e a próxima etapa da tarefa, como “Responder ao Sam” e “Enviar para Sam: terça-feira, às 10h, funciona”. A notificação da manhã mostra o que está pendente e o horário da sua primeira reunião; o resumo da equipe mostra os primeiros itens; uma atualização do Fleet mostra o que aconteceu. Se o app não conseguir acessar sua Machine, a mensagem fixa continua aparecendo. No Android, a notificação informa quantas tarefas estão pendentes, como “2 tarefas precisam de você”.

Uma notificação inclui **Adiar** (até amanhã) e **Marcar como feita**, além de **Fazer** para uma tarefa que ainda não foi iniciada. Essas ações funcionam depois que você desbloqueia o celular, sem abrir o app. Para enviar algo ou concluir etapas finais, o app sempre abre. Há uma notificação por tarefa: “Preparando” muda para “Pronta”, e a notificação desaparece quando a tarefa é concluída ou adiada, no app ou em outro lugar.

Quando uma etapa que você confirmou é concluída, a notificação mostra **Feito** e o que aconteceu, até você tocar em **Entendi** em Tarefas. No iPhone, ela pode continuar ali até a próxima vez que você abrir o app.

Se você desativar **Texto nas notificações** em **Configurações**, **Segurança**, o app mostra a mensagem fixa. O mesmo acontece se a tela bloqueada estiver configurada para ocultar o conteúdo das notificações. Quando não houver nada para mostrar, a mensagem será “Toque para abrir”. Se o celular não conseguir acessar sua Machine quando uma notificação chegar, os detalhes aparecem assim que a conexão voltar.

As notificações seguem as mesmas regras das notificações push na web: suas preferências por tipo em [Notificações](notifications.md), seu [horário de trabalho](work-hours.md) e nenhuma notificação enquanto você estiver usando um painel.

Cada celular com o app aparece em **Configurações**, **Notificações** como **Celular com o app**. Toque em **Remover** para parar de receber notificações nele. Uma Machine hospedada por você precisa da The Machine Network para enviar notificações. O app funciona sem elas.

## Siri

No iPhone e no iPad, a Siri funciona com a The Machine sem nenhuma configuração. Inclua o nome do app no pedido, como “Adicionar uma tarefa na The Machine”. Os mesmos atalhos também estão no app Atalhos.

- “Adicionar uma tarefa”, com as suas palavras.
- “O que está em aberto com alguém”: suas tarefas em aberto e promessas feitas a uma pessoa ou empresa.
- “O que eu prometi”: suas promessas em aberto, começando pela que vence primeiro.
- “Adiar uma tarefa” (até amanhã) ou “Marcar uma tarefa como feita”.
- “Enviar um rascunho” por e-mail, chat ou em um documento: a Siri mostra e lê para quem será enviado, o assunto, o rascunho completo e os anexos, e pede sua confirmação. O rascunho é enviado depois de 10 segundos, então você ainda pode tocar em **Desfazer** no chat da tarefa. Se o rascunho tiver mudado nesse meio-tempo, a Siri lê a nova versão e pede confirmação de novo. A atividade informa que o envio foi aprovado com a Siri.

A Siri só funciona com o celular desbloqueado. É preciso ter uma Machine com a versão mais recente.

## Notificações do celular (Android)

O app para Android também pode encaminhar as notificações do celular para sua Machine, para que mensagens de qualquer app cheguem às suas tarefas. Primeiro, o app explica como funciona e depois abre as configurações do Android para permitir o acesso às notificações. Saiba mais em [Notificações do Android](android.md).

## Gravar notas de reunião (Android)

Toque e mantenha pressionado o ícone da The Machine e toque em **Gravar reunião**, ou adicione o botão **Gravar reunião** às Configurações rápidas ou o widget à tela inicial. A tela lembra você de avisar as pessoas na reunião de que a gravação será iniciada. A gravação só começa quando você toca em **Começar a gravar**.

A gravação continua com a tela desligada ou enquanto você usa outro app. A notificação mostra o tempo de gravação e as opções **Pausar**, **Retomar** e **Parar**. Uma ligação pausa a gravação, que continua quando a ligação termina. É possível gravar até 2 horas de áudio.

Sua Machine transforma a gravação em notas de reunião e tarefas de follow-up, como faz com uma gravação do [relógio](wear-os.md#record-meeting-notes). Se houver exatamente uma reunião no calendário nesse horário, as notas recebem o nome dela. Cada trecho de 30 segundos é apagado do celular assim que sua Machine o recebe.

No início de uma reunião presencial que esteja no seu calendário, tenha outra pessoa e não tenha um link de vídeo, o celular pergunta **Gravar <meeting>?**. Toque para abrir **Gravar reunião** com o nome da reunião e, em seguida, toque em **Começar a gravar**. As notas são adicionadas à reunião. Desative **Oferecer gravação de reuniões presenciais** na mesma tela.

Sem conexão, a gravação fica no celular e é enviada quando você voltar a ficar online. **Gravar reunião** mostra a gravação pendente com as opções **Enviar agora** e **Descartar**. **Descartar** apaga a gravação pendente do celular e da lista. Se não for possível apagá-la, ela continua na lista para você tentar de novo.

Se o app for fechado durante a gravação, o que já foi gravado será mantido e enviado.

## Relógio Wear OS

O app para Android inclui um app complementar para Wear OS 4 ou posterior, sem precisar entrar separadamente. Ele permite usar [Converse ao vivo](talk-live.md#on-your-watch) pelo pulso, além de um mostrador com complicação, um bloco e uma lista de tarefas (**Falar**, **Marcar como feita** e **Adiar**), e gravar notas de reunião. Saiba mais em [Aplicativo para relógios Wear OS](wear-os.md).

## Compartilhar com a The Machine

Em qualquer app, toque em Compartilhar e escolha The Machine. Uma janela de **Nova tarefa** abre com o texto, o link ou os arquivos compartilhados. Confira o conteúdo, adicione uma data se quiser e salve. Nada é adicionado antes de você confirmar.

Você também pode compartilhar só um arquivo, como uma fatura ou uma carta. Sua Machine lê o texto de um PDF e preenche a tarefa: do que se trata, qual é a próxima etapa e a data. O arquivo é enviado diretamente para sua Machine e fica lá.

No Android, também é possível compartilhar conteúdo com o painel instalado como app. Basta escolhê-lo na folha de compartilhamento.

Os planos e as cobranças não aparecem no app. A opção **Abrir conta**, em **Configurações**, continua disponível para excluir sua conta.
