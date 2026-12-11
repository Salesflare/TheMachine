---
title: O app para celular
area: getting-started
summary: A The Machine como app no iPhone e Android: notificações das suas tarefas, compartilhamento com a The Machine a partir de qualquer app e gravação de notas de reunião no Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 69c90d27198cba58
---
O app para celular abre seu próprio painel, com a mesma sessão iniciada que na versão web. Baixe na [App Store](https://apps.apple.com/app/id6829875215) para iPhone e iPad ou no [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) para Android.

A tarefa **Aproveite mais a The Machine**, no topo de Tarefas, sugere o app. No navegador do celular, **Baixar** abre a loja. Em um celular configurado para mostrar sites para computador, aparecem os links das duas lojas. No computador, aparece um código QR para ler com o celular, além dos links das duas lojas.

Em qualquer celular, [themachine.computer/app](https://themachine.computer/app) abre a loja certa. Em **Configurações**, **Apps** mostra as duas lojas no topo ou apenas a loja do seu celular, se você estiver usando um celular. No computador, também aparece o app para Windows, Mac e Linux. Saiba mais em [O app para computador](desktop-app.md).

## Conectar o app

Em uma Machine hospedada, o app entra com sua conta. Em uma Machine auto-hospedada, abra **Configurações**, **Apps** em um computador. Abaixo das lojas, **Não está na Network?** mostra um código. Instale o app e leia o código com a câmera do celular ou digite no app o endereço que aparece abaixo dele. O app pede sua confirmação antes de se conectar, e o login da sua própria Machine continua valendo.

No Android, **Sair**, em **Configurações**, **Conta**, leva você de volta à tela de login do app.

Ao tocar em **Entrar com** um serviço em **Conexões** (Shortcut, Notion, Slack, Zoom e outros), abre a tela de login do celular. Quando terminar, você volta ao app, e a nova conexão aparece automaticamente em **Conexões**.

Quando o app não consegue se conectar à sua Machine, ele avisa e tenta de novo automaticamente. Em um Mac, o app também abre a página de novo automaticamente se a janela voltar em branco depois de sair do modo de repouso. A mensagem de chat que você estava escrevendo também volta. Em um Mac ou iPad com teclado, pressione Cmd+R para carregar a página novamente.

## Os links abrem o app

Em uma Machine hospedada, um link para seu painel abre no app quando você acessa pelo celular, como **Abrir na The Machine** ou **Chat** em uma tarefa no Todoist, Microsoft To Do ou Google Tasks. O link abre a tarefa ou o chat dela.

Outros links para seu painel, links para a Machine de outra pessoa e links sem o app instalado continuam abrindo no navegador. Os links de uma Machine auto-hospedada continuam abrindo no navegador: um app só pode assumir os endereços para os quais foi criado.

## Notificações

Na primeira vez que abre, o app pede permissão para enviar notificações. Toque em uma para abrir o conteúdo relacionado: uma tarefa aparece na sua lista, destacada; a notificação da manhã abre o dia de hoje em **Calendário**; o resumo da equipe abre Tarefas; e uma pergunta do Fleet abre a tarefa correspondente. O texto de uma tarefa nunca passa pela Apple, pelo Google ou pelo serviço da The Machine. Eles só enviam uma mensagem fixa, como "Uma tarefa precisa de você".

Em seguida, o app pede à sua própria Machine o título da tarefa e a próxima etapa, como "Responder para Sam" e "Enviar para Sam: terça-feira às 10h funciona". A notificação da manhã mostra o que está pendente e o horário da sua primeira reunião; o resumo da equipe mostra os primeiros itens; e uma atualização do Fleet mostra o que aconteceu. Se não conseguir se conectar à sua Machine, a mensagem fixa continua aparecendo. No Android, ela informa quantas tarefas estão pendentes, como "2 tarefas precisam de você".

Uma notificação tem as opções **Adiar** (até amanhã) e **Marcar como feito**, além de **Fazer** para uma tarefa que ainda não começou. Elas funcionam depois que você desbloqueia o celular, sem abrir o app. O envio e as etapas finais sempre abrem o app. Há uma notificação por tarefa: "Preparando" muda para "Para revisar", e a notificação desaparece quando a tarefa é concluída ou adiada, no app ou em outro lugar.

Quando uma etapa que você confirmou é concluída, a notificação mostra **Feito** e o que aconteceu, até você tocar em **Entendi** em Tarefas. No iPhone, isso pode esperar até a próxima vez que você abrir o app.

Se **Texto nas notificações** estiver desativado em **Configurações**, **Segurança**, a mensagem fixa continua aparecendo. O mesmo acontece quando a tela bloqueada oculta o conteúdo das notificações. Se não houver nada que possa mostrar, o aviso será "Toque para abrir". Se o celular não conseguir se conectar à sua Machine quando uma notificação chegar, os detalhes aparecem assim que a conexão voltar.

As notificações seguem as mesmas regras das notificações push na versão web: suas escolhas por tipo em [Notificações](notifications.md), seu [horário de trabalho](work-hours.md) e nenhuma notificação enquanto você estiver usando um painel.

Cada celular com o app aparece em **Configurações**, **Notificações**, como um **Celular com o app**. **Remover** interrompe as notificações nesse celular. Uma Machine auto-hospedada precisa da The Machine Network para enviar notificações. O app funciona sem elas.

## Siri

No iPhone e no iPad, a Siri funciona com a The Machine sem nenhuma configuração. Diga o nome do app no pedido, como "Adicionar uma tarefa na The Machine". Os mesmos atalhos estão disponíveis no app Atalhos.

- "Adicionar uma tarefa", do seu jeito.
- "O que está pendente com alguém": suas tarefas pendentes e promessas com uma pessoa ou empresa.
- "O que eu prometi": suas promessas pendentes, começando pelas que vencem primeiro.
- "Adiar uma tarefa" (até amanhã) ou "Marcar uma tarefa como feita".
- "Enviar um rascunho" por e-mail, chat ou em um documento: a Siri mostra e lê para quem vai, o assunto, o rascunho inteiro e os anexos, e então pede sua confirmação. O envio acontece após 10 segundos, então você ainda pode **Desfazer** no chat da tarefa. Se o rascunho mudar nesse meio-tempo, a Siri lê a nova versão e pede confirmação novamente. A atividade informa que ele foi aprovado com a Siri.

A Siri só funciona com o celular desbloqueado. É preciso ter uma Machine na versão mais recente.

## Notificações do celular (Android)

O app para Android também pode encaminhar as notificações do celular para sua Machine, para que mensagens de qualquer app cheguem às suas tarefas. Primeiro, ele explica como isso funciona e depois abre as configurações do Android para permitir o acesso às notificações. Saiba mais em [Notificações do Android](android.md).

## Gravar notas de reunião (Android)

No app para Android, toque em **+** no topo e escolha **Gravar reunião**. A tela lembra você de avisar às pessoas na reunião que a gravação será feita. A gravação só começa quando você toca em **Iniciar gravação**.

Para abrir essa opção sem entrar no app, toque e segure o ícone da The Machine e toque em **Gravar reunião**, ou adicione o bloco **Gravar reunião** às Configurações rápidas ou o widget à tela inicial.

A gravação continua com a tela desligada ou enquanto você usa outro app. A notificação mostra o tempo, **Pausar** ou **Retomar**, e **Parar**. Uma ligação pausa a gravação, que continua quando a ligação termina. É possível gravar até 2 horas de áudio.

Sua Machine transforma a gravação em notas de reunião e tarefas de follow-up, como faz com uma gravação do [relógio](wear-os.md#record-meeting-notes). Quando há exatamente uma reunião no calendário que coincide com o horário, as notas recebem o nome dela. Cada trecho de 30 segundos é apagado do celular assim que sua Machine o recebe.

No início de uma reunião presencial do seu calendário, com outra pessoa e sem link de vídeo, o celular pergunta **Gravar <meeting>?**. Toque para abrir **Gravar reunião** com o nome da reunião e depois toque em **Iniciar gravação**. As notas serão adicionadas à reunião. Desative **Sugerir gravação de reuniões presenciais** na mesma tela.

Se não houver conexão, a gravação fica no celular e é enviada quando você voltar a ficar online. **Gravar reunião** mostra a gravação com as opções **Enviar agora** e **Descartar**. **Descartar** remove a gravação pendente do celular e da lista. Se não for possível removê-la, ela continua na lista para você tentar novamente.

Se o app for fechado durante a gravação, o que foi gravado até então será mantido e enviado.

## Relógio Wear OS

O app para Android vem com um app complementar para Wear OS 4 ou posterior, sem precisar entrar separadamente: use [Converse ao vivo](talk-live.md#on-your-watch) no pulso, além de uma complicação, um bloco e uma lista das suas tarefas (**Conversa**, **Marcar como feito** e **Adiar**), e grave notas de reunião. Saiba mais em [Aplicativo para relógios Wear OS](wear-os.md).

## Compartilhar com a The Machine

Em qualquer app, toque em Compartilhar e escolha The Machine. Uma **Nova tarefa** abre com o texto, o link ou os arquivos que você compartilhou. Confira, adicione uma data se quiser e crie a tarefa. Nada é adicionado até você confirmar.

Um arquivo sozinho já basta, como uma fatura ou uma carta. Sua Machine lê o texto de um PDF e preenche a tarefa: o que é, a próxima etapa e a data. O arquivo vai direto para sua Machine e fica lá.

No Android, o painel instalado como app também recebe itens compartilhados. Basta escolhê-lo na tela de compartilhamento.

Os planos e a cobrança não aparecem no app. **Abrir conta** continua disponível em **Configurações** para você excluir sua conta.
