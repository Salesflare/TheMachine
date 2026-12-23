---
title: O app para celular
area: getting-started
summary: Use a The Machine no iPhone e no Android: receba notificações das suas tarefas, compartilhe conteúdo de qualquer app com a The Machine e grave notas de reunião no Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 92210b217f0e295b
---
O app para celular abre seu painel pessoal, com a mesma conta que você usa na web. Baixe na [App Store](https://apps.apple.com/app/id6829875215) para iPhone e iPad ou no [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

A tarefa **Aproveite mais a The Machine**, no topo de Tarefas, sugere o app. No navegador do celular, **Baixar** abre a loja. Em um celular configurado para mostrar sites para computador, são exibidos os links das duas lojas. No computador, aparece um QR code para escanear com o celular e links para as duas lojas.

Em qualquer celular, [themachine.computer/app](https://themachine.computer/app) abre a loja certa. Em **Configurações**, **Apps**, você encontra as duas lojas no topo ou, no celular, apenas a loja correspondente. No computador, também aparece o app para Windows, Mac e Linux. Saiba mais em [O app para computador](desktop-app.md).

## Conectar o app

Em uma Machine hospedada, o app entra com sua conta. Em uma Machine auto-hospedada, abra **Configurações** e **Apps** no computador. Abaixo das lojas, **Não está na Network?** mostra um código. Instale o app e escaneie o código com a câmera do celular ou digite no app o endereço que aparece abaixo dele. O app pede sua autorização antes de se conectar, e o login da sua Machine continua sendo necessário.

No Android, **Sair**, em **Configurações** e **Conta**, leva você de volta à tela de login do app.

Ao tocar em **Entrar com** um serviço em **Conexões** (Shortcut, Notion, Slack, Zoom e outros), abre a tela de login do celular. Quando terminar, você volta ao app, e a nova conexão aparece automaticamente em **Conexões**.

Quando o app não consegue acessar sua Machine, ele avisa e tenta de novo automaticamente. No Mac, o app também reabre a página sozinho se a janela ficar em branco depois de sair do repouso. A mensagem que você estava escrevendo no chat também volta. No Mac ou no iPad com teclado, Cmd+R recarrega a página.

## Os links abrem o app

Em uma Machine hospedada, um link para seu painel abre no app quando você toca nele pelo celular, como **Abrir na The Machine** ou **Chat** em uma tarefa no Todoist, Microsoft To Do ou Google Tasks. O link abre a tarefa ou o chat dela.

O link **Abrir na The Machine** no corpo de uma cópia do TickTick também abre essa tarefa no app.

Os outros links para seu painel, os links para a Machine de outra pessoa e qualquer link sem o app instalado continuam abrindo no navegador. Os links de uma Machine auto-hospedada também continuam abrindo no navegador: um app só pode reivindicar endereços com os quais foi criado.

## Notificações

Na primeira vez que abre, o app pergunta se pode enviar notificações. Toque em uma notificação para abrir o conteúdo correspondente: uma tarefa aparece destacada na sua lista, a notificação da manhã abre o dia de hoje no **Calendário**, o resumo da equipe abre Tarefas e uma pergunta do Fleet abre a tarefa correspondente. O texto de uma tarefa não passa pela Apple, pelo Google nem pelo serviço da The Machine: eles só transmitem uma frase fixa, como "Uma tarefa precisa de você".

Em seguida, o app pede à sua Machine o título e a próxima etapa da tarefa, como "Responder ao Sam" e "Enviar para o Sam: terça-feira às 10h funciona". A notificação da manhã informa o que está esperando por você e o horário da primeira reunião; o resumo da equipe mostra os primeiros itens; uma atualização do Fleet informa o que aconteceu. Se não conseguir acessar sua Machine, o app mantém a frase fixa. No Android, a notificação informa quantas tarefas estão esperando, como "2 tarefas precisam de você".

Uma notificação tem as opções **Adiar** (até amanhã) e **Marcar como feito**, além de **Fazer** para uma tarefa que ainda não foi iniciada. Elas funcionam depois que você desbloqueia o celular, sem precisar abrir o app. Para enviar algo e concluir etapas, é sempre preciso abrir o app. Você recebe uma notificação por tarefa: "Preparando" muda para "Pronta", e a notificação desaparece quando a tarefa é concluída ou adiada, no app ou em outro lugar.

Quando uma etapa que você confirmou é concluída, a notificação mostra **Feito** e o que aconteceu. Ela fica ali até você tocar em **Entendi** em Tarefas. No iPhone, isso pode esperar até a próxima vez que você abrir o app.

Se **Texto nas notificações** estiver desativado em **Configurações**, **Segurança**, a notificação mostra a frase fixa. O mesmo acontece se a tela bloqueada estiver configurada para ocultar o conteúdo das notificações. Se não houver nada que possa ser exibido, aparece "Toque para abrir". Se o celular não conseguir acessar sua Machine quando uma notificação chegar, os detalhes aparecem quando ele voltar a ficar online.

As notificações seguem as mesmas regras das notificações push na web: suas escolhas para cada tipo em [Notificações](notifications.md), seu [horário de trabalho](work-hours.md) e nenhuma notificação enquanto você estiver usando um painel.

Cada celular com o app aparece em **Configurações**, **Notificações**, como **Celular com o app**. **Remover** desativa as notificações nesse celular. Para receber notificações em uma Machine auto-hospedada, é preciso ter a The Machine Network. O app funciona sem elas.

No celular, toque em **Enviar um teste**, abaixo de **Este dispositivo**. Se o teste disser que as notificações estão desativadas e aparecer **Ativar**, toque nessa opção para configurar o celular novamente.

## Siri

No iPhone e no iPad, Siri funciona com a The Machine sem nenhuma configuração. Diga o nome do app no pedido, como "Adicione uma tarefa na The Machine". Os mesmos atalhos também estão no app Atalhos.

- "Adicione uma tarefa", com suas próprias palavras.
- "O que está em aberto com alguém": suas tarefas e promessas em aberto com uma pessoa ou empresa.
- "O que eu prometi": suas promessas em aberto, começando pelas que vencem primeiro.
- "Adie uma tarefa" (até amanhã) ou "Marque uma tarefa como feita".
- "Envie um rascunho", por e-mail, chat ou em um documento: Siri mostra e lê para quem será enviado, o assunto, o rascunho completo e os anexos, e depois pede sua confirmação. O envio acontece em 10 segundos, então você ainda pode tocar em **Desfazer** no chat da tarefa. Se o rascunho mudar nesse meio-tempo, Siri lê a nova versão e pede sua confirmação de novo. A atividade informa que você aprovou o envio com Siri.

Siri só funciona com o celular desbloqueado. É preciso ter uma Machine na versão mais recente.

## Notificações do celular (Android)

O app para Android também pode encaminhar as notificações do celular para sua Machine, para que mensagens de qualquer app cheguem às suas tarefas. Primeiro, o app explica como isso funciona e depois abre as configurações do Android para permitir o acesso às notificações. Saiba mais em [Notificações do Android](android.md).

## Gravar notas de reunião (Android)

No app para Android, toque em **+** no topo e escolha **Gravar reunião**. A tela lembra você de avisar as pessoas na reunião que está gravando. A gravação só começa quando você toca em **Iniciar gravação**.

Para abrir o recurso fora do app, mantenha o ícone da The Machine pressionado e toque em **Gravar reunião**. Você também pode adicionar o bloco **Gravar reunião** às Configurações rápidas ou o widget à tela inicial.

A gravação continua com a tela desligada ou enquanto você usa outro app. A notificação mostra o tempo e as opções **Pausar**, **Retomar** e **Parar**. Uma ligação pausa a gravação, que continua quando a ligação termina. É possível gravar até 2 horas de áudio.

Sua Machine transforma a gravação em notas de reunião e tarefas de follow-up, como faz com uma gravação do [relógio](wear-os.md#record-meeting-notes). Se houver exatamente uma reunião no calendário nesse horário, as notas recebem o nome dela. Cada trecho de 30 segundos é apagado do celular assim que sua Machine o recebe.

No início de uma reunião presencial do seu calendário, com outra pessoa e sem link de vídeo, o celular pergunta **Gravar <meeting>?**. Toque para abrir **Gravar reunião** com o nome da reunião preenchido e, em seguida, toque em **Iniciar gravação**. As notas serão adicionadas a essa reunião. Desative **Sugerir gravação de reuniões presenciais** nessa mesma tela.

Se não houver conexão, a gravação fica no celular e é enviada quando você voltar a ficar online. **Gravar reunião** mostra a gravação pendente com as opções **Enviar agora** e **Descartar**. **Descartar** remove a gravação pendente do celular e da lista. Se não for possível removê-la, ela continua na lista para você tentar de novo.

Se o app fechar durante a gravação, o que foi gravado até aquele momento será mantido e enviado.

## Relógio Wear OS

O app para Android inclui um app complementar para Wear OS 4 ou posterior, sem precisar entrar em outra conta. Ele permite usar o [Conversar ao vivo](talk-live.md#on-your-watch) no pulso, além de uma complicação, um bloco e uma lista de tarefas (**Talk**, **Marcar como feito** e **Adiar**), e também gravar notas de reunião. Saiba mais em [App da The Machine para Wear OS](wear-os.md).

## Compartilhar com a The Machine

Em qualquer app, toque em Compartilhar e escolha The Machine. Uma **Nova tarefa** será aberta com o texto, link ou arquivos compartilhados. Confira, adicione uma data se quiser e crie a tarefa. Nada é adicionado até você fazer isso.

No iPhone ou iPad, compartilhe várias coisas em sequência e abra o app depois: todas estarão lá, na ordem em que foram compartilhadas. Se algo não couber em uma tarefa (5 arquivos), será aberto na próxima vez que você abrir o app.

Também é possível compartilhar apenas um arquivo, como uma fatura ou uma carta. Sua Machine lê o texto de um PDF e preenche a tarefa com o que é, a próxima etapa e a data. O arquivo vai direto para sua Machine e fica lá.

No Android, você também pode compartilhar conteúdo com o painel instalado como app: escolha o painel na tela de compartilhamento, como faria com qualquer outro app.

Os planos e a cobrança não aparecem no app. A opção **Abrir conta** continua em **Configurações**, para você excluir sua conta.
