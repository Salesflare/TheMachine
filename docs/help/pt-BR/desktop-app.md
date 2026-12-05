---
title: O app para computador
area: getting-started
summary: Use a The Machine no Windows, Mac e Linux: seu painel em uma janela própria e um robô no canto da tela.
code: desktop/README.md, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 88200cbbe83d3b7e
---
O app para computador abre seu painel em uma janela própria. Um pequeno robô fica no canto da tela: clique nele para adicionar uma tarefa, perguntar sobre suas mensagens ou ver o que é para você. É um protótipo.

## Baixar

Cada link sempre leva à versão mais recente:

- Windows 10 ou 11, 64 bits: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac com macOS 14 ou mais recente: [Mac App Store](https://apps.apple.com/app/id6829875215). Para macOS 13 ou sem a loja: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), o [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) para Ubuntu e Debian ou o [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) para Arch e Omarchy

Seu painel também tem esses links. Em um computador, **Configurações** > **Apps** lista os três, e mostra **Este computador** no seu. No Mac, o link abre a Mac App Store. A tarefa **Aproveite mais a The Machine** inclui **Baixar o app para computador**, que baixa a versão para o seu computador ou abre as instruções para Linux abaixo. A tarefa desaparece depois que você entra na sua Machine pelo app. Nenhuma dessas opções aparece no celular ou dentro do app para computador.

## Windows

Abra o instalador. Ele é instalado só para você, sem precisar de administrador, e tem assinatura da Salesflare. Em um computador que nunca usou o WebView2, a instalação desse componente leva alguns segundos a mais. Depois, o app inicia na hora. O app se atualiza sozinho: as **Configurações** avisam quando uma nova versão está disponível.

## Mac

Baixe pela Mac App Store, em um Mac com macOS 14 ou mais recente e Apple silicon ou Intel. A loja mantém o app atualizado.

O arquivo zip contém o mesmo app para macOS 13 ou mais recente. Descompacte-o, mova The Machine para Applications e abra o app por lá. O macOS pergunta uma vez se você quer abrir um app baixado da internet: escolha **Abrir**. O app tem assinatura e reconhecimento da Apple e se atualiza sozinho.

## Linux

- Qualquer distribuição: torne o AppImage executável com `chmod +x` e inicie-o. Se aparecer uma mensagem dizendo que o FUSE está ausente, instale `fuse3`.
- Ubuntu 22.04, Debian 12 ou mais recente: `sudo apt install ./the-machine-desktop-amd64.deb`. O pacote inclui WebKitGTK e gtk-layer-shell.
- Arch e Omarchy: coloque o PKGBUILD em uma pasta vazia e execute `makepkg -si` nela. Ele baixa essa versão, confere se ela corresponde ao checksum do arquivo e a instala. No Hyprland, como no Omarchy, o robô fica sobre as outras janelas sem ter uma janela própria.

O AppImage se atualiza sozinho quando está em uma pasta sua, como ~/Applications: as **Configurações** avisam quando uma nova versão está disponível. O .deb e o pacote do Arch são atualizados pelo apt e pelo pacman: as **Configurações** avisam quando uma versão mais recente é lançada e mostram a opção **Baixar** para o .deb ou o PKGBUILD. Um AppImage descompactado em uma pasta não se atualiza sozinho. Use o AppImage sem descompactá-lo.

## Conferir um download

Todos os arquivos incluem os dados de procedência de build do GitHub, que mostram que foram compilados a partir do código da The Machine pelo próprio fluxo de trabalho dela. Com a [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Entrar

Na primeira vez, a janela abre na tela de login. Para uma Machine hospedada ou uma na The Machine Network, o app abre sua conta no navegador e depois volta para ele. Para uma Machine auto-hospedada, informe o endereço dela usando um computador da sua rede Tailscale.

Uma página da sua Machine pode trazer o app para frente com um link próprio, `computer.themachine.desktop://open`. O link só abre o app ou uma das suas tarefas nele.

Se **Abrir na The Machine** ou **Chat** em uma tarefa no Todoist, Microsoft To Do ou Google Tasks abrir no navegador de um computador em que você usa o app para computador, a página perguntará **Abrir esta tarefa no app para computador?**. **Abrir** abre a tarefa no app. A página no navegador também continua funcionando.

Para usar o painel como um app do Chrome ou Edge, consulte [Instalar o app](phone-app.md).

## O robô

O robô desaparece enquanto a janela do app está em primeiro plano e volta quando outra janela fica em primeiro plano, ou quando você minimiza ou fecha o app. Se você tiver mais de um monitor, ele fica no monitor em que está a janela do app, até você arrastá-lo para outro lugar. No Hyprland, Sway e KDE, ele fica no monitor principal. Para ativar ou desativar o robô, acesse **Configurações** (Ctrl+vírgula ou Command+vírgula no Mac) e escolha **Mostrar o robô**.

As notificações do app seguem a coluna **Computador** em **Configurações** > **Notificações** no painel. Consulte [Notificações](notifications.md).
