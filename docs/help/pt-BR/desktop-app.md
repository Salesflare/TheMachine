---
title: O app para computador
area: getting-started
summary: A The Machine no Windows, Mac e Linux: seu painel em uma janela própria e um robô no canto da tela.
code: desktop/README.md, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: b24609fdf1aca889
---
O app para computador abre seu painel em uma janela própria. Um robô pequeno fica no canto da tela: clique nele para adicionar uma tarefa, perguntar sobre suas mensagens ou ver o que é para você. É um protótipo.

## Baixar o app

Cada link sempre leva à versão mais recente:

- Windows 10 ou 11, 64 bits: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac com macOS 14 ou mais recente: [Mac App Store](https://apps.apple.com/app/id6829875215). Para macOS 13 ou sem acesso à loja: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), o [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) para Ubuntu e Debian ou o [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) para Arch e Omarchy

Os links também ficam no seu painel. Em um computador, **Configurações** > **Apps** lista os três, com **Este computador** ao lado do link correspondente. No Mac, o link abre a Mac App Store. A tarefa **Aproveite mais a The Machine** tem a opção **Baixar o app para computador**, que baixa a versão para seu computador ou abre as instruções para Linux abaixo. A tarefa desaparece quando você entra no app com sua Machine. Esses links não aparecem no celular nem dentro do app para computador.

## Windows

Abra o instalador. Ele instala o app só para você, sem precisar de administrador, e tem assinatura da Salesflare. Em um computador que nunca usou o WebView2, a configuração leva alguns segundos a mais. Depois, o app abre na hora. O app se atualiza automaticamente (veja a seção Atualizações abaixo).

## Mac

Baixe o app pela Mac App Store, no macOS 14 ou mais recente, com Apple silicon ou Intel. A loja mantém o app atualizado.

O arquivo zip contém o mesmo app, compatível com macOS 13 ou mais recente. Descompacte o arquivo, mova The Machine para Aplicativos e abra o app por lá. Na primeira vez, o macOS pergunta se você quer abrir um app baixado da internet: escolha **Abrir**. O app tem assinatura e autenticação da Apple e se atualiza automaticamente.

## Linux

- Qualquer distribuição: torne o AppImage executável com `chmod +x` e abra-o. Se aparecer uma mensagem dizendo que o FUSE está faltando, instale `fuse3`.
- Ubuntu 22.04, Debian 12 ou mais recente: `sudo apt install ./the-machine-desktop-amd64.deb`. O pacote inclui WebKitGTK e gtk-layer-shell.
- Arch e Omarchy: coloque o PKGBUILD em uma pasta vazia e execute `makepkg -si` nela. O comando baixa essa versão, verifica se ela corresponde à soma de verificação no arquivo e a instala. No Hyprland, como vem configurado no Omarchy, o robô fica sobre as outras janelas sem ter uma janela própria.

O AppImage se atualiza automaticamente quando está em uma pasta sua, como ~/Applications. O .deb e o pacote do Arch são atualizados pelo apt e pelo pacman. As Configurações informam quando há uma versão mais recente, com a opção **Baixar** para o .deb ou o PKGBUILD. Um AppImage descompactado em uma pasta não se atualiza automaticamente. Use o AppImage como ele está.

## Atualizações

No Windows, no Mac fora da loja e ao usar o AppImage, o app procura uma nova versão a cada poucas horas e a baixa. Ele instala a atualização quando isso não interrompe nada: quando você fecha o app, logo depois de abri-lo ou quando nenhuma das janelas dele fica aberta por meia hora. O app nunca instala uma atualização enquanto uma janela está aberta.

Para instalar a atualização na hora, use o ícone do app ao lado do relógio ou acesse as Configurações dele. Depois de uma atualização, as Configurações avisam.

## Verificar um download

Todos os arquivos incluem a procedência de build do GitHub, que mostra que foram compilados a partir do código da The Machine pelo workflow dela. Com a [interface de linha de comando do GitHub](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Entrar

Na primeira vez, a janela do app abre na tela de login. Se você usa uma Machine hospedada ou uma na The Machine Network, o app abre sua conta no navegador e volta para ele. Uma Machine auto-hospedada exige o endereço dela, acessível por um computador da sua rede Tailscale.

Uma página da sua Machine pode trazer o app para frente com um link próprio, `computer.themachine.desktop://open`. O link só abre o app ou uma das suas tarefas nele.

Quando **Abrir na The Machine** ou **Chat** em uma tarefa no Todoist, Microsoft To Do ou Google Tasks abre no navegador, em um computador onde você usa o app para computador, a página pergunta **Abrir esta tarefa no app para computador?**. **Abrir** abre a tarefa no app. A página no navegador também continua funcionando.

Para usar o painel como um app do Chrome ou Edge, veja [Instalar o app](phone-app.md).

## O robô

O robô fica oculto enquanto a janela do app está em primeiro plano. Ele reaparece quando outra janela fica em primeiro plano ou quando você minimiza ou fecha a janela do app. Se você usa mais de um monitor, ele fica no monitor onde está a janela do app, até você arrastá-lo para outro lugar. No Hyprland, Sway e KDE, ele fica no monitor principal. Para ativar ou desativar o robô, acesse **Configurações** (Ctrl+comma ou Command-comma no Mac) e escolha **Mostrar o robô**.

O balão informa quando sua Machine está reiniciando ou não responde a três tentativas seguidas. A mensagem desaparece assim que ela responde.

As notificações do app seguem a coluna **Computador** em **Configurações** > **Notificações** do painel. Veja [Notificações](notifications.md).
