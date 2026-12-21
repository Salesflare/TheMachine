---
title: O app para celular
area: getting-started
summary: Use a The Machine como app no iPhone e no Android: receba notificações das suas tarefas, compartilhe conteúdo de qualquer app com a The Machine e grave notas de reunião no Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 14334420eeb12fd6
---
O app para celular abre seu próprio painel, com a mesma conta que você usa na versão web. Baixe na [App Store](https://apps.apple.com/app/id6829875215) para iPhone e iPad ou no [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

A tarefa **Aproveite mais a The Machine**, no topo de Tarefas, sugere o app. No navegador do celular, **Baixar** abre a loja. Em um celular configurado para exibir sites para computador, aparecem os links das duas lojas. No computador, aparece um código QR para escanear com o celular, além dos links das duas lojas.

Em qualquer celular, [themachine.computer/app](https://themachine.computer/app) abre a loja certa. Em **Configurações**, **Apps**, os links das duas lojas aparecem no topo, ou só o da loja do seu celular. No computador, também aparece o app para Windows, Mac e Linux. Saiba mais em [O app para computador](desktop-app.md).

## Conecte o app

Em uma Machine hospedada, o app entra com sua conta. Em uma Machine auto-hospedada, abra **Configurações**, **Apps** em um computador. Abaixo das lojas, **Não está na Network?** mostra um código. Instale o app e escaneie o código com a câmera do celular ou digite no app o endereço que aparece abaixo dele. O app pede sua autorização antes de se conectar, e o login da sua Machine continua valendo.

No Android, **Sair**, em **Configurações**, **Conta**, leva você de volta à tela de login do app.

Ao tocar em **Entrar com** um serviço em **Conexões** (Shortcut, Notion, Slack, Zoom e outros), a tela de login do serviço abre no celular. Depois de entrar, você volta ao app, e a nova conexão aparece automaticamente em **Conexões**.

Quando o app não consegue acessar sua Machine, ele avisa e tenta de novo automaticamente. No Mac, o app também abre a página novamente quando a janela volta em branco após entrar em repouso. A mensagem de chat que você estava escrevendo também reaparece. No Mac ou no iPad com teclado, Cmd+R carrega a página novamente.

## Os links abrem o app

Em uma Machine hospedada, um link para seu painel abre no app quando você toca nele pelo celular, como **Abrir na The Machine** ou **Chat** em uma tarefa no Todoist, Microsoft To Do ou Google Tasks. O app abre a tarefa ou o chat dela.

O link **Abrir na The Machine** no corpo de uma cópia do TickTick também abre a tarefa no app.

Outros links para seu painel, links para a Machine de outra pessoa e links sem o app instalado continuam abrindo no navegador. Os links de uma Machine auto-hospedada continuam abrindo no navegador: o app só pode assumir endereços para os quais foi criado.

## Notificações

Na primeira vez que abre, o app pede permissão para enviar notificações. Toque em uma delas para abrir o conteúdo: uma tarefa aparece destacada na sua lista, a notificação da manhã abre o dia de hoje em **Calendário**, o resumo da equipe abre Tarefas e uma pergunta do Fleet abre a tarefa correspondente. O texto de uma tarefa nunca passa pela Apple, pelo Google ou pelo serviço da The Machine. Esses serviços só recebem uma frase fixa, como “Uma tarefa precisa de você”.

Em seguida, o app pede à sua Machine o título e a próxima etapa da tarefa, como “Responder ao Sam” e “Enviar para Sam: terça-feira, às 10h, funciona”. A notificação da manhã mostra o que está pendente e o horário da sua primeira reunião. O resumo da equipe mostra os primeiros itens, e uma atualização do Fleet mostra o que aconteceu. Se o app não consegue acessar sua Machine, a notificação mantém a frase fixa. No Android, ela informa quantas tarefas estão pendentes, como “2 tarefas precisam de você”.

Uma notificação tem as opções **Adiar** (até amanhã) e **Marcar como feito**, além de **Fazer** para uma tarefa que ainda não foi iniciada. Elas funcionam depois que você desbloqueia o celular, sem abrir o app. Para enviar algo ou concluir etapas finais, é sempre necessário abrir o app. Há uma notificação por tarefa: “Preparando” muda para “Pronta”, e ela desaparece quando a tarefa é concluída ou adiada, pelo app ou em outro lugar.

Quando uma etapa que você confirmou é concluída, a notificação mostra **Feito** e o que aconteceu, até você tocar em **Entendi** em Tarefas. No iPhone, você pode deixar isso para a próxima vez que abrir o app.

Quando **Texto nas notificações** está desativado em **Configurações**, **Segurança**, o app mantém a frase fixa. O mesmo acontece se a tela bloqueada estiver configurada para ocultar o conteúdo das notificações. Se não houver nada que possa ser exibido, aparece “Toque para abrir”. Se o celular não conseguir acessar sua Machine quando uma notificação chegar, os detalhes aparecem assim que ele voltar a ficar on-line.

As notificações seguem as mesmas regras das notificações push na versão web: as opções que você definiu para cada tipo em [Notificações](notifications.md), seu [horário de trabalho](work-hours.md) e nenhuma notificação enquanto você estiver usando um painel.

Cada celular com o app aparece em **Configurações**, **Notificações**, como **Celular com o app**. **Remover** desativa as notificações desse celular. Uma Machine auto-hospedada precisa da The Machine Network para enviar notificações. O app funciona sem elas.

No celular, toque em **Enviar um teste**, em **Este dispositivo**. Se o teste avisar que as notificações estão desativadas e aparecer **Ativar**, toque nessa opção para configurar o celular novamente.

## Siri

No iPhone e no iPad, a Siri funciona com a The Machine sem precisar configurar nada. Inclua o nome do app no pedido, como “Adicione uma tarefa na The Machine”. Os mesmos atalhos estão no app Atalhos.

- “Adicione uma tarefa”, do seu jeito.
- “O que está em aberto com alguém”: suas tarefas e promessas em aberto com uma pessoa ou empresa.
- “O que eu prometi”: suas promessas em aberto, começando pelas que vencem primeiro.
- “Adie uma tarefa” (até amanhã) ou “Marque uma tarefa como feita”.
- “Envie um rascunho”, por e-mail, chat ou em um documento: a Siri mostra e lê para quem será enviado, o assunto, o rascunho inteiro e os anexos. Depois, pede sua confirmação. O rascunho é enviado após 10 segundos, então você ainda pode tocar em **Desfazer** no chat da tarefa. Se o rascunho mudar nesse intervalo, a Siri lê a nova versão e pede sua confirmação novamente. A atividade informa que o envio foi aprovado com a Siri.

A Siri só funciona com o celular desbloqueado. É preciso ter uma Machine na versão mais recente.

## Notificações do celular (Android)

O app para Android também pode encaminhar as notificações do celular para sua Machine, para que mensagens de qualquer app cheguem às suas tarefas. Primeiro, o app explica como funciona e, em seguida, abre as configurações do Android para permitir o acesso às notificações. Saiba mais em [Notificações do Android](android.md).

## Grave notas de reunião (Android)

No app para Android, toque em **+** no topo e escolha **Gravar reunião**. A tela lembra você de avisar às pessoas na reunião que a gravação será feita. A gravação só começa quando você toca em **Começar a gravar**.

Para abrir o recurso fora do app, toque e segure o ícone da The Machine e toque em **Gravar reunião**. Você também pode adicionar o bloco **Gravar reunião** às Configurações rápidas ou o widget à tela inicial.

A gravação continua com a tela desligada ou enquanto você usa outro app. A notificação mostra o tempo, as opções **Pausar** ou **Retomar** e **Parar**. Uma ligação pausa a gravação, que continua quando a ligação termina. O limite é de 2 horas de áudio.

Sua Machine transforma a gravação em notas de reunião e tarefas de follow-up, da mesma forma que uma gravação feita pelo [relógio](wear-os.md#record-meeting-notes). Se houver exatamente uma reunião no calendário nesse horário, as notas recebem o nome dela. Cada trecho de 30 segundos é apagado do celular assim que sua Machine o recebe.

No início de uma reunião presencial do seu calendário, com outra pessoa e sem link de vídeo, o celular pergunta **Gravar <meeting>?**. Toque na opção para abrir **Gravar reunião** com o nome da reunião e, em seguida, toque em **Começar a gravar**. As notas ficam associadas a essa reunião. Desative **Oferecer gravação de reuniões presenciais** na mesma tela.

Sem conexão, a gravação fica no celular e é enviada quando você voltar a ficar on-line. **Gravar reunião** mostra a gravação com as opções **Enviar agora** e **Descartar**. **Descartar** remove a gravação pendente do celular e da lista. Se não for possível removê-la, ela continua na lista para você tentar de novo.

Se o app fechar durante a gravação, o trecho gravado até então é salvo e enviado.

## Relógio Wear OS

O app para Android vem com um app complementar para Wear OS 4 ou posterior, sem precisar fazer outro login. Ele oferece [Conversa ao vivo](talk-live.md#on-your-watch) completa no pulso, um elemento na tela do relógio, um bloco e uma lista de tarefas (**Conversar**, **Marcar como feito** e **Adiar**), além de gravação de notas de reunião. Saiba mais em [App da The Machine para relógios Wear OS](wear-os.md).

## Compartilhe com a The Machine

Em qualquer app, toque em Compartilhar e escolha The Machine. A opção **Nova tarefa** abre com o texto, link ou arquivos que você compartilhou. Confira, adicione uma data se quiser e crie a tarefa. Nada é adicionado antes de você fazer isso.

Você pode compartilhar só um arquivo, como uma fatura ou uma carta. Sua Machine lê o texto de um PDF e preenche a tarefa: o que é, a próxima etapa e a data. O arquivo vai direto para sua Machine e fica lá.

O painel instalado como app no Android também recebe itens compartilhados. Basta escolhê-lo no menu de compartilhamento.

Os planos e a cobrança não aparecem no app. **Abrir conta**, em **Configurações**, continua disponível para você excluir sua conta.
