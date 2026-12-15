---
title: O app para celular
area: getting-started
summary: Use a The Machine no iPhone e no Android: receba notificações de tarefas, compartilhe conteúdo de qualquer app com a The Machine e grave reuniões no Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 1586c461a2262791
---
O app para celular abre seu próprio painel, com a mesma conta que você usa na versão web. Baixe-o na [App Store](https://apps.apple.com/app/id6829875215) para iPhone e iPad ou no [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

A tarefa **Aproveite mais a The Machine**, no topo de Tarefas, sugere o app. No navegador do celular, **Baixar** abre a loja. Se o celular estiver configurado para mostrar sites para computador, o app mostra os links para as duas lojas. No computador, ele mostra um código QR para escanear com o celular e links para as duas lojas.

Em qualquer celular, [themachine.computer/app](https://themachine.computer/app) abre a loja certa. Em **Configurações**, **Apps**, você encontra as duas lojas no topo ou apenas a loja do seu celular, se estiver usando um celular. No computador, também aparece o app para Windows, Mac e Linux: veja [O app para computador](desktop-app.md).

## Conectar o app

Em uma Machine hospedada, o app entra com sua conta. Em uma Machine auto-hospedada, abra **Configurações**, **Apps** em um computador. Abaixo das lojas, **Não está na Network?** mostra um código. Instale o app e escaneie o código com a câmera do celular ou digite no app o endereço que aparece abaixo dele. O app pede sua confirmação antes de se conectar, e o login da sua Machine continua sendo necessário.

No Android, **Sair**, em **Configurações**, **Conta**, leva você de volta à tela de login do app.

Ao tocar em **Entrar com** um serviço em **Conexões** (Shortcut, Notion, Slack, Zoom e outros), a tela de login do serviço abre no celular. Depois do login, você volta ao app, e a nova conexão aparece automaticamente em **Conexões**.

Quando o app não consegue acessar sua Machine, ele avisa e tenta novamente sozinho. No Mac, se a janela voltar em branco depois que o computador sair do modo de repouso, o app abre a página novamente sozinho, e a mensagem que você estava escrevendo no chat volta com ela. No Mac ou no iPad com teclado, use Cmd+R para carregar a página novamente.

## Os links abrem no app

Em uma Machine hospedada, um link para seu painel abre no app quando você toca nele no celular, como **Abrir na The Machine** ou **Chat** em uma tarefa no Todoist, Microsoft To Do ou Google Tasks. O link abre a tarefa ou o chat dela.

Outros links para seu painel, links para a Machine de outra pessoa e qualquer link usado sem o app aberto continuam abrindo no navegador. Os links de uma Machine auto-hospedada continuam abrindo no navegador: um app só pode assumir os endereços para os quais foi criado.

## Notificações

Na primeira vez que abre, o app pede permissão para enviar notificações. Toque em uma notificação para abrir o conteúdo relacionado: uma tarefa aparece destacada na sua lista, a mensagem da manhã abre o dia de hoje no **Calendário**, o resumo da equipe abre Tarefas e uma pergunta do Fleet abre a tarefa correspondente. O texto de uma tarefa nunca passa pela Apple, pelo Google nem pelo serviço da The Machine. Eles só transmitem uma mensagem fixa, como "Uma tarefa precisa de você".

Em seguida, o app pede à sua Machine o título e a próxima etapa da tarefa, como "Responder ao Sam" e "Enviar para o Sam: terça-feira, às 10h, funciona". A mensagem da manhã inclui o que está pendente e o horário da sua primeira reunião. O resumo da equipe inclui os primeiros itens, e uma atualização do Fleet conta o que aconteceu. Se não conseguir acessar sua Machine, o app mantém a mensagem fixa. No Android, ele informa quantas tarefas estão pendentes, como "2 tarefas precisam de você".

Uma notificação tem as opções **Adiar** (até amanhã) e **Marcar como feito**, além de **Fazer** para uma tarefa que ainda não foi iniciada. Elas funcionam depois que você desbloqueia o celular, sem precisar abrir o app. Para enviar algo e concluir as etapas finais, o app sempre abre. Há uma notificação por tarefa: "Preparando" muda para "Pronta", e ela desaparece quando a tarefa é feita ou adiada, aqui ou em outro lugar.

Quando uma etapa que você confirmou é concluída, a notificação mostra **Feito** e o que aconteceu, até você tocar em **Entendi** em Tarefas. No iPhone, você pode esperar até abrir o app novamente.

Se **Texto nas notificações** estiver desativado em **Configurações**, **Segurança**, o app mantém a mensagem fixa. O mesmo acontece se a tela bloqueada estiver configurada para ocultar o conteúdo das notificações. Se não houver nada que possa ser exibido, aparece "Toque para abrir". Se o celular não conseguir acessar sua Machine quando uma notificação chegar, os detalhes aparecem assim que ele voltar a ficar online.

As notificações seguem as mesmas regras das notificações push na versão web: suas escolhas por tipo em [Notificações](notifications.md), seu [horário de trabalho](work-hours.md) e nenhuma notificação enquanto você estiver usando um painel.

Cada celular com o app aparece em **Configurações**, **Notificações**, como **Celular com o app**. **Remover** interrompe as notificações nesse celular. Uma Machine auto-hospedada precisa da The Machine Network para enviar notificações. O app funciona sem elas.

No celular, toque em **Enviar um teste**, em **Este dispositivo**. Se o teste disser que as notificações estão desativadas e aparecer **Ativar**, toque nessa opção para configurar o celular novamente.

## Siri

No iPhone e no iPad, a Siri funciona com a The Machine sem nenhuma configuração. Diga o nome do app no pedido, como "Adicione uma tarefa na The Machine". Os mesmos atalhos estão disponíveis no app Atalhos.

- "Adicione uma tarefa", com suas próprias palavras.
- "O que está pendente com alguém": suas tarefas pendentes e promessas relacionadas a uma pessoa ou empresa.
- "O que eu prometi": suas promessas pendentes, começando pelas que vencem primeiro.
- "Adie uma tarefa" (até amanhã) ou "Marque uma tarefa como feita".
- "Envie um rascunho", por e-mail, chat ou em um documento: a Siri mostra e lê para quem vai, o assunto, o rascunho completo e os anexos, e depois pede sua confirmação. Ele é enviado após 10 segundos, então você ainda pode tocar em **Desfazer** no chat da tarefa. Se o rascunho mudar nesse meio-tempo, a Siri lê a nova versão e pede confirmação novamente. A atividade informa que o envio foi aprovado com a Siri.

A Siri só funciona com o celular desbloqueado. É preciso ter uma Machine na versão mais recente.

## Notificações do celular (Android)

O app para Android também pode encaminhar as notificações do celular para sua Machine, para que mensagens de qualquer app cheguem às suas tarefas. Primeiro, ele explica como isso funciona e, em seguida, abre as configurações do Android para permitir o acesso às notificações. Veja [Notificações do Android](android.md).

## Gravar notas de reunião (Android)

No app para Android, toque em **+**, no topo, e escolha **Gravar reunião**. A tela lembra você de avisar às pessoas na reunião que ela está sendo gravada. A gravação só começa quando você toca em **Começar a gravar**.

Para abrir a gravação fora do app, toque e segure o ícone da The Machine e toque em **Gravar reunião**, ou adicione o bloco **Gravar reunião** às Configurações rápidas ou o widget à tela inicial.

A gravação continua com a tela desligada ou enquanto você usa outro app. A notificação mostra o tempo e as opções **Pausar**, **Retomar** e **Parar**. Uma chamada pausa a gravação, que continua quando a chamada termina. É possível gravar até 2 horas de áudio.

Sua Machine transforma a gravação em notas de reunião e tarefas de follow-up, assim como faz com uma gravação do [relógio](wear-os.md#record-meeting-notes). Ela dá às notas o nome da reunião da agenda que estava acontecendo naquele horário, quando há exatamente uma reunião nesse período. Cada trecho de 30 segundos é apagado do celular assim que sua Machine o recebe.

No início de uma reunião presencial da sua agenda, com outra pessoa e sem link de vídeo, o celular pergunta **Gravar <meeting>?**. Toque para abrir **Gravar reunião** com o nome da reunião e, em seguida, toque em **Começar a gravar**. As notas ficam associadas a essa reunião. Desative **Sugerir gravação de reuniões presenciais** nessa mesma tela.

Sem conexão, a gravação fica no celular e é enviada quando você voltar a ficar online. **Gravar reunião** mostra a gravação com as opções **Enviar agora** e **Descartar**. **Descartar** remove a gravação pendente do celular e da lista. Se não for possível removê-la, ela continua na lista para você tentar de novo.

Se o app fechar durante a gravação, o que foi gravado até aquele momento será mantido e enviado.

## Relógio Wear OS

O app para Android vem com um app complementar para Wear OS 4 ou posterior, sem precisar fazer outro login. No pulso, você pode usar o [Converse ao vivo](talk-live.md#on-your-watch) completo, uma complicação, um bloco e uma lista de tarefas com as opções **Conversar**, **Marcar como feito** e **Adiar**, além de gravar notas de reunião. Veja [Aplicativo para relógios Wear OS](wear-os.md).

## Compartilhar com a The Machine

Em qualquer app, toque em Compartilhar e escolha The Machine. Uma tela de **Nova tarefa** abre com o texto, link ou arquivos que você compartilhou. Confira, adicione uma data se quiser e crie a tarefa. Nada é adicionado até você fazer isso.

Também dá para compartilhar só um arquivo, como uma fatura ou uma carta. Sua Machine lê o texto de um PDF e preenche a tarefa: do que se trata, qual é a próxima etapa e a data. O arquivo vai direto para sua Machine e fica lá.

No Android, também dá para compartilhar com o painel instalado como app. Basta escolhê-lo na tela de compartilhamento.

Planos e cobranças não aparecem no app. **Abrir conta**, em **Configurações**, continua disponível para você excluir sua conta.
