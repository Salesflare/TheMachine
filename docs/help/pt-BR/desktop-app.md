---
title: O app para computador
area: getting-started
summary: A The Machine no Windows, Mac e Linux: seu painel em uma janela própria e um robô no canto da tela.
code: desktop/README.md, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 243c118765b25640
---
O app para computador abre seu painel em uma janela própria. Um robô pequeno fica no canto da tela: clique nele para adicionar uma tarefa, perguntar sobre suas mensagens ou ver o que é para você. É um protótipo.

## Baixar o app

Cada link sempre tem a versão mais recente:

- Windows 10 ou 11, 64 bits: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac com macOS 14 ou mais recente: a [Mac App Store](https://apps.apple.com/app/id6829875215). Para macOS 13 ou sem a loja: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits: o [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), o [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) para Ubuntu e Debian ou o [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) para Arch e Omarchy

Os links também aparecem no seu painel. Em um computador, **Configurações**, **Apps** lista os três e marca o seu com **Este computador**. No Mac, o link abre a Mac App Store. A tarefa **Aproveite mais a The Machine** inclui **Baixar o app para computador**, que baixa a versão para o seu computador ou abre as instruções para Linux abaixo. Ela desaparece quando você entra na sua Machine pelo app. Os links e a tarefa não aparecem no celular nem dentro do app para computador.

## Windows

Abra o instalador. Ele é instalado só para você, sem precisar de administrador, e tem assinatura digital da Salesflare. Em um computador que nunca usou WebView2, a instalação leva alguns segundos a mais, e o app abre assim que ela termina. O app se atualiza sozinho: em **Configurações**, você vê quando há uma nova versão disponível.

## Mac

Baixe o app pela Mac App Store em um Mac com macOS 14 ou mais recente, com Apple silicon ou Intel. A loja mantém o app atualizado.

O arquivo zip contém o mesmo app para macOS 13 ou mais recente. Descompacte o arquivo, mova a The Machine para Aplicativos e abra-a por lá. O macOS pergunta uma vez se você quer abrir um app baixado da internet: escolha Abrir. O app tem assinatura digital e reconhecimento da Apple, e se atualiza sozinho.

## Linux

- Qualquer distribuição: torne o AppImage executável com `chmod +x` e inicie-o. Se aparecer uma mensagem dizendo que falta FUSE, instale `fuse3`.
- Ubuntu 22.04, Debian 12 ou mais recente: `sudo apt install ./the-machine-desktop-amd64.deb`. O pacote inclui WebKitGTK e gtk-layer-shell.
- Arch e Omarchy: coloque o PKGBUILD em uma pasta vazia e execute `makepkg -si` nela. O comando baixa essa versão, confere se ela corresponde ao checksum no arquivo e a instala. No Hyprland, como vem configurado no Omarchy, o robô fica acima das outras janelas sem ter uma janela própria.

O AppImage se atualiza sozinho quando está em uma pasta sua, como ~/Applications: em **Configurações**, você vê quando há uma nova versão disponível. O .deb e o pacote do Arch continuam sendo gerenciados pelo apt e pelo pacman: em **Configurações**, você vê quando há uma versão mais recente, com a opção **Baixar** para o .deb ou o PKGBUILD. Um AppImage descompactado em uma pasta não se atualiza sozinho. Use o AppImage como está.

## Verificar um download

Todos os arquivos têm a procedência de build do GitHub, que mostra que foram criados a partir do código da The Machine pelo próprio fluxo de trabalho. Com o [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Entrar

Na primeira vez, a janela do app abre na tela de entrada. Para uma Machine hospedada ou uma na The Machine Network, o app abre sua conta no navegador e depois volta. Uma Machine auto-hospedada precisa do próprio endereço, acessível por um computador na sua rede Tailscale.

Uma página da sua Machine pode trazer o app para a frente com um link próprio, `computer.themachine.desktop://open`. O link só abre o app e não carrega nada.

Para usar o painel como um app do Chrome ou do Edge, consulte [Instalar o app](phone-app.md).

## O robô

O robô desaparece quando a janela do app está em primeiro plano e volta quando outra janela fica na frente ou quando você minimiza ou fecha a janela. Se você tiver mais de um monitor, ele aparece naquele em que está a janela do app, até você arrastá-lo para outro (no Hyprland, Sway e KDE, ele aparece no monitor principal). Para desativar ou ativar o robô: **Configurações** (Ctrl+vírgula ou Command+vírgula no Mac), **Mostrar o robô**.

As notificações do app seguem a coluna **Computador** em **Configurações**, **Notificações** do painel. Consulte [Notificações](notifications.md).
