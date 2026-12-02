---
title: O app para computador
area: getting-started
summary: A The Machine no Windows, Mac e Linux: seu painel em uma janela própria e um robô no canto da tela.
code: desktop/README.md, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 9bce7571aa3475f5
---
O app para computador abre seu painel em uma janela própria. Um robô pequeno fica no canto da tela: clique nele para adicionar uma tarefa, perguntar sobre suas mensagens ou ver o que é para você. É um protótipo.

## Baixar

Cada link sempre tem a versão mais recente:

- Windows 10 ou 11, 64 bits: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac com macOS 13 ou mais recente: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits: o [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), o [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) para Ubuntu e Debian ou o [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) para Arch e Omarchy

Eles também aparecem no seu painel. No computador, **Configurações**, **Apps** lista os três, e no seu aparece **Este computador**. A tarefa **Aproveite mais a The Machine** inclui **Baixar o app para computador**, que baixa a versão para seu computador ou abre as instruções para Linux abaixo. Ela desaparece quando o app está conectado à sua Machine. Nenhuma das duas aparece no celular nem dentro do app para computador.

## Windows

Abra o instalador. Ele é instalado só para você, sem precisar de administrador, e é assinado pela Salesflare. Em um computador que ainda não tenha usado o WebView2, a preparação leva alguns segundos a mais. Depois, o app inicia imediatamente. O app se atualiza sozinho: em Configurações, você vê quando uma nova versão está disponível.

## Mac

Descompacte o arquivo zip, mova a The Machine para Aplicativos e abra-a lá. O macOS pergunta uma vez se você quer abrir um app baixado da internet: escolha Open. O app é assinado e autenticado pela Apple, e se atualiza sozinho.

## Linux

- Qualquer distribuição: torne o AppImage executável com `chmod +x` e inicie-o. Se aparecer uma mensagem informando que o FUSE está faltando, instale `fuse3`.
- Ubuntu 22.04, Debian 12 ou mais recente: `sudo apt install ./the-machine-desktop-amd64.deb`. O WebKitGTK e o gtk-layer-shell já vêm incluídos.
- Arch e Omarchy: coloque o PKGBUILD em uma pasta vazia e execute `makepkg -si` nela. Ele baixa essa versão, confere se corresponde à soma de verificação no arquivo e a instala. No Hyprland, como no Omarchy, o robô fica acima das outras janelas, sem ter uma janela própria.

O AppImage se atualiza sozinho quando está em uma pasta sua, como ~/Applications: em Configurações, você vê quando uma nova versão está disponível. O .deb e o pacote do Arch ficam sob o gerenciamento do apt e do pacman: em Configurações, você vê quando há uma versão mais recente, com a opção Download para o .deb ou o PKGBUILD. Um AppImage descompactado em uma pasta não se atualiza sozinho. Use o AppImage como ele é.

## Verificar um download

Todos os arquivos têm a procedência de build do GitHub, que mostra que foram compilados a partir do código da The Machine pelo próprio fluxo de trabalho. Com a [CLI do GitHub](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Entrar

Na primeira vez, a janela do app abre na tela de login. Para uma Machine hospedada ou uma na The Machine Network, o app abre sua conta no navegador e depois retorna. Uma Machine auto-hospedada precisa do próprio endereço, acessado de um computador na sua rede do Tailscale.

Uma página da sua Machine pode trazer o app para a frente com um link próprio, `computer.themachine.desktop://open`. O link só abre o app e não leva nada junto.

Para usar o painel como um app do Chrome ou do Edge, consulte [Instalar o app](phone-app.md).

## O robô

O robô desaparece enquanto a janela do app está em primeiro plano e volta quando outra janela fica na frente, ou quando você minimiza ou fecha a janela. Se você tiver mais de um monitor, ele fica no monitor onde está a janela do app até você arrastá-lo para outro lugar. No Hyprland, no Sway e no KDE, ele fica no monitor principal. Para ativá-lo ou desativá-lo: Configurações (Ctrl+comma ou Command-comma no Mac), Mostrar o robô.

As notificações do app seguem a coluna **Computador** em **Configurações**, **Notificações** no painel. Consulte [Notificações](notifications.md).
