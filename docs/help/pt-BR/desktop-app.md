---
title: O app para computador
area: getting-started
summary: A The Machine no Windows, Mac e Linux: seu painel em uma janela própria e um robô no canto da tela.
code: desktop/README.md, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: f1f496364c90373d
---
O app para computador abre seu painel em uma janela própria. Um robô pequeno fica no canto da tela: clique nele para adicionar uma tarefa, perguntar sobre suas mensagens ou ver o que é para você. É um protótipo.

## Baixar

Cada link sempre traz a versão mais recente:

- Windows 10 ou 11, 64 bits: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac com macOS 14 ou mais recente: a [Mac App Store](https://apps.apple.com/app/id6829875215). Para macOS 13 ou sem acesso à loja: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits: o [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), o [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) para Ubuntu e Debian ou o [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) para Arch e Omarchy

Os links também estão no seu painel. No computador, **Configurações**, **Apps** mostra as três opções, com **Este computador** indicando a sua. No Mac, essa opção abre a Mac App Store. A tarefa **Aproveite mais a The Machine** tem a opção **Baixar o app para computador**, que baixa a versão para o seu computador ou abre as instruções para Linux abaixo. Ela desaparece quando você entra na sua Machine pelo app. Essas opções não aparecem no celular nem dentro do app para computador.

## Windows

Abra o instalador. Ele instala o app apenas para você, sem precisar de uma conta de administrador, e tem assinatura da Salesflare. Se nenhum outro programa no computador tiver usado o WebView2, a instalação leva alguns segundos a mais. Depois disso, o app abre imediatamente. Ele se atualiza automaticamente (veja Atualizações abaixo).

## Mac

Baixe o app pela Mac App Store, no macOS 14 ou mais recente, com Apple silicon ou Intel. A loja mantém o app atualizado.

O arquivo zip contém o mesmo app para macOS 13 ou mais recente. Descompacte o arquivo, mova a The Machine para Aplicativos e abra o app por lá. Na primeira vez, o macOS pergunta se você quer abrir um app baixado da internet: escolha **Abrir**. O app tem assinatura e autenticação da Apple e se atualiza automaticamente.

## Linux

- Qualquer distribuição: torne o AppImage executável com `chmod +x` e abra-o. Se aparecer uma mensagem dizendo que o FUSE está ausente, instale `fuse3`.
- Ubuntu 22.04, Debian 12 ou mais recente: `sudo apt install ./the-machine-desktop-amd64.deb`. Ele já inclui WebKitGTK e gtk-layer-shell.
- Arch e Omarchy: coloque o PKGBUILD em uma pasta vazia e execute `makepkg -si` nela. O comando baixa essa versão, confere se ela corresponde ao checksum no arquivo e a instala. No Hyprland, como no Omarchy, o robô fica acima das outras janelas, sem ter uma janela própria.

O AppImage se atualiza automaticamente quando está em uma pasta sua, como ~/Applications. O arquivo .deb e o pacote do Arch são gerenciados pelo apt e pelo pacman. As Configurações avisam quando uma versão mais recente está disponível, com a opção **Baixar** para o .deb ou o PKGBUILD. Um AppImage descompactado em uma pasta não se atualiza automaticamente. Use o AppImage como está.

## Atualizações

No Windows, no Mac fora da loja e no AppImage, o app procura uma nova versão a cada poucas horas e faz o download. Ele instala a atualização quando isso não interrompe nada: quando você fecha o app, logo depois que ele abre ou quando nenhuma das janelas fica aberta por meia hora. O app nunca instala uma atualização enquanto uma janela está aberta.

Para instalar a atualização na hora, use o ícone do app ao lado do relógio ou acesse as Configurações. Depois de uma atualização, as Configurações avisam.

## Verificar um download

Todos os arquivos têm a procedência de compilação do GitHub, que mostra que foram compilados a partir do código da The Machine pelo fluxo de trabalho da própria The Machine. Com o [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Entrar

Na primeira vez, a janela do app abre na tela de login. Em uma Machine hospedada ou em uma na The Machine Network, o app abre sua conta no navegador e depois retorna. Para uma Machine auto-hospedada, é necessário usar o endereço dela, em um computador na sua rede Tailscale.

Uma página da sua Machine pode trazer o app para a frente com um link próprio, `computer.themachine.desktop://open`. O link só abre o app ou uma das suas tarefas nele.

Se **Abrir na The Machine** ou **Chat** em uma tarefa no Todoist, Microsoft To Do ou Google Tasks abrir no navegador, em um computador onde você usa o app para computador, a página pergunta **Abrir esta tarefa no app para computador?**. **Abrir** abre a tarefa no app. A página no navegador continua funcionando.

Para usar o painel como um app do Chrome ou Edge, veja [Instalar o app](phone-app.md).

## O robô

O robô desaparece quando a janela do app está em primeiro plano e volta quando outra janela fica em primeiro plano, ou quando você minimiza ou fecha a janela do app. Se você tiver mais de um monitor, ele fica no monitor onde está a janela do app, até você arrastá-lo para outro lugar. No Hyprland, no Sway e no KDE, ele fica no monitor principal. Para ativar ou desativar o robô, acesse Configurações (Ctrl+comma ou Command-comma no Mac) e **Mostrar o robô**.

As notificações do app seguem a coluna **Computador** em **Configurações**, **Notificações** no painel. Veja [Notificações](notifications.md).
