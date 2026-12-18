---
title: Instalar o app e ativar notificações
area: getting-started
summary: Instale a The Machine no celular ou computador e receba uma notificação para cada tarefa. O Telegram é opcional.
covers: phone-app
code: manifest.webmanifest, sw.js, dashboard.html
order: 3
translated: 0d3f06ae64fccf77
---
Instale a The Machine como um app no celular ou computador para receber uma notificação para cada tarefa, resultado e lembrete, dentro do seu [horário de trabalho](work-hours.md). Escolha o que ela envia em [Notificações](notifications.md).

A tarefa **Aproveite mais a The Machine**, no topo de Tarefas, tem uma opção para cada recurso: **Baixe o app para celular** (veja [O app para celular](mobile-app.md)), **Baixar o app para computador** (veja [O app para computador](desktop-app.md)), **Ativar notificações** e **Instalar neste computador**. Só aparecem as opções que ainda não estão disponíveis nesse dispositivo. Toque em × em uma opção para fechá-la. Os mesmos controles ficam em **Configurações**, **Geral**, **Este dispositivo**.

**Instalar neste computador** só aparece em computadores sem o app para computador, como um Chromebook.

No app para celular, a mensagem **Receba um alerta quando algo precisar da sua atenção.** aparece quando as notificações estão desativadas. **Ativar** solicita permissão ao celular ou abre as configurações dele. **×** oculta a mensagem por 7 dias.

O app para celular nunca solicita permissão por conta própria. Quando as primeiras tarefas aparecem, uma mensagem breve, **Não perca o que precisa da sua atenção.**, oferece as opções **Ativar** e **Agora não**. Se você tocar em **Agora não**, ela aparece novamente depois de 1 dia, depois de 3 dias e, então, depois de uma semana, no máximo 5 vezes. Se você já negou a permissão no celular, o app só oferece **Abrir configurações**.

## Em um computador (Chrome ou Edge)

1. Abra o painel e clique em **Instalar app** em Configurações, **Geral**, **Este dispositivo**, ou em **Instalar** na tarefa correspondente em um Chromebook.
2. A The Machine abre em uma janela própria. Fixe-a na barra de tarefas ou no Dock.
3. Clique em **Ativar** na opção correspondente e permita as notificações. Uma notificação de teste aparece na hora.

## Em um Mac (Safari)

1. Na barra de menus do Safari, escolha Arquivo e depois Adicionar ao Dock.
2. Abra a The Machine pelo Dock e clique em **Ativar**.

## No Firefox

O Firefox não permite instalar o app. As notificações funcionam na aba: clique em **Ativar** na opção correspondente ou no sino ao lado de **Notificações** em Configurações.

## Em um iPhone ou iPad

1. Abra o painel no Safari. É necessário ter o iOS 16.4 ou posterior.
2. Toque em Compartilhar e depois em Adicionar à Tela de Início.
3. Abra a The Machine pela Tela de Início e toque em **Ativar**.

As notificações só funcionam no app da Tela de Início, não em uma aba do Safari.

## No Android

1. Abra o painel no Chrome, abra o menu e toque em Instalar app.
2. Abra o app pela tela inicial e toque em **Ativar**.

## Conferir ou alterar as configurações

Em **Configurações**, **Geral**, **Este dispositivo**, o sino ao lado de **Notificações** ativa ou desativa as notificações apenas nesse dispositivo. **Enviar um teste** envia uma notificação para ele.

As notificações estão bloqueadas? No computador, clique no ícone à esquerda do endereço e permita as notificações. No iPhone, abra o app Ajustes e toque em Notificações e The Machine.

## Abrir mais rápido

O app abre direto nas tarefas mais recentes e depois as atualiza. Essa cópia fica no dispositivo, criptografada, por no máximo 7 dias, e é removida quando você sai da conta.

## Sem conexão ou com Wi-Fi instável

O painel continua funcionando no avião ou no trem. Uma barra na parte superior mostra **Off-line** e quando as informações exibidas foram atualizadas pela última vez. Suas tarefas, os chats delas, o Calendário e as listas do Graph abrem a partir do dispositivo.

- **Adiar**, **Não precisa**, **Marcar como feita**, **Reabrir** e as mensagens de chat para a The Machine ficam na fila do dispositivo, com a opção **Cancelar**. Elas são enviadas automaticamente quando você se reconectar.
- As mensagens para outras pessoas não ficam na fila: envie-as novamente quando estiver on-line.
- O que você digita em um chat fica no dispositivo até ser enviado, mesmo que a página seja recarregada.
- O app tenta se reconectar automaticamente. **Tentar agora** faz uma tentativa na hora.
- Sua Machine é acessada pelo Tailscale, que pode ser desativado em segundo plano no celular. Quando não é possível acessar sua Machine dessa forma, a barra mostra **O Tailscale pode estar desativado neste dispositivo**. No celular, **Abrir Tailscale** abre o app ou a página dele na loja, para você ativá-lo novamente.
- Uma Machine ocupada pode demorar para responder. Nesse caso, o app mostra **Sua Machine está demorando para responder** e mantém as informações exibidas. Isso não significa que você está off-line.

## Mais dispositivos

Entre na sua conta em cada dispositivo da mesma forma. Em uma Machine hospedada, uma chave de acesso por dispositivo agiliza o login: em **Configurações** › **Conta**, toque em **Gerenciar**, ao lado de Login. Ali você também renomeia ou remove uma chave de acesso, sai do app em um dispositivo e remove um celular que recebe notificações.

Para ler as notificações do seu celular Android como fonte, veja [Notificações do Android](android.md).
