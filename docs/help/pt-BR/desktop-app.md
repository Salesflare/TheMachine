---
title: O app para computador
area: getting-started
summary: The Machine no Windows, Mac e Linux: seu painel em uma janela própria e um robô no canto da tela.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 3ee2f50cee6b5d7c
---
O app para computador abre seu painel em uma janela própria. Um robô pequeno fica no canto da tela: clique nele para adicionar uma tarefa, perguntar sobre suas mensagens ou ver o que é para você. O app é um protótipo.

## Baixar

Cada link sempre tem a versão mais recente:

- Windows 10 ou 11, 64 bits: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac com macOS 14 ou mais recente: a [Mac App Store](https://apps.apple.com/app/id6829875215). Para macOS 13 ou sem a loja: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits: a [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), o [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) para Ubuntu e Debian ou o [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) para Arch e Omarchy

Eles também aparecem no seu painel. No computador, em **Configurações**, **Apps**, você encontra as três opções, com **Este computador** na opção do computador que está usando. No Mac, essa opção abre a Mac App Store. A tarefa **Aproveite mais a The Machine** tem a opção **Baixar o app para computador**, que baixa a versão para o seu computador ou abre as instruções para Linux abaixo. Ela desaparece quando você entra no app com sua Machine. Essas opções não aparecem no celular nem dentro do app para computador.

## Windows

Abra o instalador. Ele instala o app só para você, sem precisar de administrador, e é assinado pela Salesflare. Em um computador que ainda não usou o WebView2, a preparação leva alguns segundos a mais. Depois, o app inicia automaticamente. Ele se atualiza sozinho (veja Atualizações abaixo).

## Mac

Baixe o app pela Mac App Store, no macOS 14 ou mais recente, com Apple silicon ou Intel. A loja mantém o app atualizado.

O arquivo zip contém o mesmo app para macOS 13 ou mais recente. Descompacte o arquivo, mova The Machine para Aplicativos e abra o app por lá. Na primeira vez, o macOS pergunta se você quer abrir um app baixado da internet: escolha Abrir. O app é assinado e notarizado, e se atualiza sozinho.

## Linux

- Qualquer distribuição: torne a AppImage executável com `chmod +x` e inicie o app. Se aparecer uma mensagem dizendo que falta o FUSE, instale `fuse3`.
- Ubuntu 22.04, Debian 12 ou mais recente: `sudo apt install ./the-machine-desktop-amd64.deb`. O pacote inclui WebKitGTK e gtk-layer-shell.
- Arch e Omarchy: coloque o PKGBUILD em uma pasta vazia e execute `makepkg -si` nessa pasta. O comando baixa essa versão, verifica se ela corresponde ao checksum no arquivo e a instala. No Hyprland, como vem configurado no Omarchy, o robô fica acima das outras janelas sem ter uma janela própria.

A AppImage se atualiza sozinha quando está em uma pasta sua, como ~/Applications. O pacote .deb e o pacote para Arch são atualizados pelo apt e pelo pacman: em Configurações, você vê quando há uma versão mais recente, com a opção **Baixar** para o .deb ou o PKGBUILD. Uma AppImage descompactada em uma pasta não se atualiza sozinha. Use a AppImage como está.

## Atualizações

No Windows, no Mac fora da loja e na AppImage, o app procura uma nova versão a cada poucas horas e a baixa. A instalação acontece quando não atrapalha nada: quando você fecha o app, logo depois que ele inicia ou quando nenhuma das janelas do app está aberta há meia hora. O app nunca se atualiza enquanto uma de suas janelas está aberta.

Para instalar a atualização na hora, use o ícone do app perto do relógio ou abra as Configurações do app. Depois de uma atualização, o app avisa nas Configurações.

## Verificar um download

Todos os arquivos têm a procedência de build do GitHub, que mostra que foram criados a partir do código da The Machine pelo próprio fluxo de trabalho dela. Com o [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Entrar

Na primeira vez, a janela do app abre na tela de entrada. Para uma Machine hospedada ou uma na The Machine Network, o app abre sua conta no navegador e depois volta para o app. Uma Machine auto-hospedada precisa do próprio endereço, acessado de um computador na sua rede do Tailscale.

Uma página da sua Machine pode trazer o app para a frente com um link próprio, `computer.themachine.desktop://open`. O link só abre o app ou uma das suas tarefas nele.

Quando **Abrir na The Machine** ou **Chat** em uma tarefa no Todoist, Microsoft To Do ou Google Tasks é aberto no navegador, em um computador onde você usa o app para computador, a página pergunta **Abrir esta tarefa no app para computador?**. **Abrir** abre a tarefa no app. A página no navegador continua funcionando também.

Para usar o painel como um app do Chrome ou Edge, veja [Instalar o app](phone-app.md).

## O robô

O robô desaparece enquanto a janela do app está em primeiro plano e volta quando outra janela fica na frente, ou quando você minimiza ou fecha a janela. Se você tiver mais de um monitor, ele fica no monitor onde está a janela do app, até você arrastá-lo para outro lugar. No Hyprland, no Sway e no KDE, ele fica no monitor principal. Para ativar ou desativar o robô: **Configurações** (Ctrl+vírgula ou Command-vírgula no Mac), **Mostrar o robô**.

A caixa do robô avisa quando sua Machine está reiniciando ou não responde por três tentativas seguidas. A mensagem desaparece assim que ela responde.

## Gravar uma reunião

No Linux, o app pode gravar uma chamada sem que um bot participe: o microfone e o áudio reproduzido pelo computador ficam em uma única faixa.

Quando uma reunião do Zoom, Meet ou Teams que está no seu calendário estiver acontecendo, o robô pergunta se você quer gravá-la (sem o robô, você recebe uma notificação). O app nunca começa a gravar antes de você escolher **Gravar**. Reuniões cujas notas já vêm do Zoom, Meet ou Teams não aparecem como opção. **Gravar uma reunião**, no menu do robô, grava qualquer chamada.

Durante a gravação, o robô mostra um ponto vermelho e o tempo. Clique nele para pausar ou parar. A gravação para automaticamente quando a chamada termina ou depois de 2 horas. Avise às pessoas na reunião que você está gravando.

Sua Machine recebe o áudio em trechos de 30 segundos, guarda apenas o texto e cria as notas e tarefas como faz com uma gravação do seu [relógio](wear-os.md). Sem conexão, os trechos ficam no seu computador, só você pode lê-los, e são enviados mais tarde. A gravação só é enviada à Machine em que você estava conectado quando a fez.

As notificações do app seguem a coluna **Computador** em **Configurações**, **Notificações**, no painel. Veja [Notificações](notifications.md).
