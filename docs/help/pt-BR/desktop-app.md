---
title: O app para computador
area: getting-started
summary: A The Machine no Windows, Mac e Linux: seu painel em uma janela própria e um robô no canto da tela.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 6489e4a1534c66fc
---
O app para computador abre seu painel em uma janela própria. Um robô pequeno fica no canto da tela: clique nele para adicionar uma tarefa, perguntar sobre suas mensagens ou ver o que é para você. É um protótipo.

## Baixar

Cada link sempre tem a versão mais recente:

- Windows 10 ou 11, 64 bits: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac com macOS 14 ou posterior: [Mac App Store](https://apps.apple.com/app/id6829875215). Para macOS 13 ou sem a loja: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), o [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) para Ubuntu e Debian ou o [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) para Arch e Omarchy

Você também encontra os links no seu painel. No computador, em **Configurações**, **Apps** aparecem as três opções. No seu, aparece **Este computador**; no Mac, o link abre a Mac App Store. A tarefa **Aproveite mais a The Machine** tem a opção **Baixar o app para computador**, que baixa a versão para seu computador ou abre as instruções para Linux abaixo. Ela desaparece quando você entra no app com sua Machine. Essas opções não aparecem no celular nem no app para computador.

## Windows

Abra o instalador. Ele instala o app só para você, sem precisar de uma conta de administrador, e é assinado pela Salesflare. Em computadores que ainda não usam o WebView2, a instalação leva alguns segundos a mais. Depois, o app abre imediatamente. O app se atualiza sozinho (veja Atualizações abaixo).

## Mac

Baixe o app na Mac App Store, em um Mac com macOS 14 ou posterior e Apple silicon ou Intel. A loja mantém o app atualizado.

O arquivo zip contém o mesmo app para macOS 13 ou posterior. Descompacte-o, mova The Machine para Aplicativos e abra o app de lá. O macOS pergunta uma vez se você quer abrir um app baixado da internet: escolha Abrir. O app é assinado e autenticado pela Apple e se atualiza sozinho.

## Linux

- Qualquer distribuição: torne o AppImage executável com `chmod +x` e inicie-o. Se aparecer uma mensagem dizendo que falta o FUSE, instale `fuse3`.
- Ubuntu 22.04, Debian 12 ou posterior: `sudo apt install ./the-machine-desktop-amd64.deb`. O pacote já inclui WebKitGTK e gtk-layer-shell.
- Arch e Omarchy: coloque o PKGBUILD em uma pasta vazia e execute `makepkg -si` nela. O comando baixa essa versão, confere se ela corresponde ao checksum no arquivo e a instala. No Hyprland, como no Omarchy, o robô fica acima das outras janelas sem ter uma janela própria.

O AppImage e o .deb são assinados. O AppImage se atualiza sozinho quando está em uma pasta sua, como ~/Applications. O .deb e o pacote Arch são gerenciados pelo apt e pelo pacman: o menu do robô mostra Atualização pronta… quando há uma versão mais recente, e as Configurações têm a opção Baixar para o .deb ou o PKGBUILD. Um AppImage descompactado em uma pasta não se atualiza sozinho. Use o AppImage como está.

## Atualizações

No Windows, no Mac fora da loja e no AppImage, o app procura uma nova versão a cada poucas horas e faz o download. A instalação só acontece quando não interrompe nada: quando você fecha o app, logo depois de abri-lo ou quando nenhuma das janelas fica aberta por meia hora. O app nunca se atualiza enquanto uma janela está aberta.

Para instalar a atualização na hora, use o ícone do app perto do relógio ou acesse as Configurações. Depois de atualizar, as Configurações avisam.

## Conferir um download

Todos os arquivos incluem a procedência da compilação do GitHub, que mostra que foram compilados a partir do código da The Machine pelo próprio fluxo de trabalho. Com a [CLI do GitHub](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

O AppImage e o .deb do Linux também têm uma assinatura ao lado, em um arquivo com o mesmo nome seguido de `.sig`. A assinatura usa a chave que verifica as atualizações do app. Veja como conferi-la com o minisign no [README do app para computador](https://github.com/Salesflare/TheMachine/blob/main/desktop/README.md#releases).

## Entrar

Na primeira vez, a janela do app abre na tela de entrada. Para uma Machine hospedada ou uma na The Machine Network, o app abre sua conta no navegador e depois volta para o app. Uma Machine auto-hospedada precisa do próprio endereço, acessado por um computador na sua rede Tailscale. No computador em que sua Machine está instalada (Linux ou macOS), o app entra na sua conta automaticamente, sem Tailscale.

Uma página da sua Machine pode trazer o app para a frente com um link próprio, `computer.themachine.desktop://open`. O link só abre o app ou uma das suas tarefas nele.

Quando **Abrir na The Machine** ou **Chat** em uma tarefa no Todoist, Microsoft To Do ou Google Tasks abre no navegador, em um computador onde você usa o app para computador, a página pergunta **Abrir esta tarefa no app para computador?** A opção Abrir abre a tarefa no app. Você também pode continuar usando a página no navegador.

O link **Abrir na The Machine** no corpo de uma cópia do TickTick funciona da mesma forma.

Para usar o painel como um app do Chrome ou Edge, veja [Instalar o app](phone-app.md).

## O robô

O robô desaparece enquanto a janela do app está em primeiro plano e volta quando outra janela fica em primeiro plano ou quando você minimiza ou fecha a janela. Se você tiver mais de um monitor, ele fica no monitor onde está a janela do app, até você arrastá-lo para outro lugar (no Hyprland, no Sway e no KDE, ele fica no monitor principal). Para desativá-lo ou ativá-lo: Configurações (Ctrl+vírgula ou Command-vírgula no Mac), Mostrar o robô.

A caixa do robô avisa quando sua Machine está reiniciando ou não responde após três tentativas seguidas. A mensagem desaparece assim que ela responde.

## Gravar uma reunião

O app pode gravar uma chamada sem que um bot participe: ele grava o microfone e o áudio que o computador reproduz em uma única faixa. O app faz isso no Linux e também no Windows (64 bits) e no Mac, se sua Machine tiver a opção ativada.

Para gravar qualquer chamada, clique com o botão direito no robô (ou abra a caixa dele e clique nos três pontos) e escolha Gravar uma reunião. No Windows, o ícone do app perto do relógio também tem a opção Gravar uma reunião. No Mac, ela fica no ícone do app na barra de menus.

Quando há uma reunião do Zoom, Meet ou Teams na sua agenda, o robô pergunta se você quer gravá-la (sem o robô, aparece uma notificação). A gravação só começa quando você escolhe Gravar. Reuniões cujas notas já vêm do Zoom, Meet ou Teams não aparecem como opção. Uma reunião do Zoom organizada por outra pessoa aparece, já que o Zoom só fornece as notas das suas próprias reuniões.

Durante a gravação, o robô mostra um ponto vermelho e o tempo. Clique nele para pausar ou parar. A gravação para sozinha quando a chamada termina ou após 2 horas. Avise as pessoas na reunião que você está gravando.

Sua Machine recebe o áudio em trechos de 30 segundos, guarda apenas o texto e cria as notas e tarefas, como faz com uma gravação do seu [relógio](wear-os.md). Sem conexão, os trechos ficam no seu computador, onde só você pode lê-los, e são enviados mais tarde. A gravação só é enviada à Machine em que você estava conectado quando a fez.

As notificações do app seguem a coluna **Computador** em **Configurações**, **Notificações** do painel. Veja [Notificações](notifications.md).
