---
title: O app para computador
area: getting-started
summary: The Machine no Windows, Mac e Linux: seu painel em uma janela própria e um robô no canto da tela.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: f50c30793d8fa77c
---
O app para computador abre seu painel em uma janela própria. Um pequeno robô fica no canto da tela: clique nele para adicionar uma tarefa, perguntar sobre suas mensagens ou ver o que é para você. É um protótipo.

## Baixar o app

Cada link sempre tem a versão mais recente:

- Windows 10 ou 11, 64 bits: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac com macOS 14 ou mais recente: a [Mac App Store](https://apps.apple.com/app/id6829875215). Para macOS 13 ou sem acesso à loja: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits: o [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), o [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) para Ubuntu e Debian ou o [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) para Arch e Omarchy

Seu painel também mostra esses links. Em um computador, **Configurações**, **Apps** lista os três, com **Este computador** marcado no seu. No Mac, o link abre a Mac App Store. A tarefa **Aproveite mais a The Machine** tem a opção **Baixar o app para computador**, que baixa o app para o seu computador ou abre as instruções para Linux abaixo. Ela desaparece assim que o app entra na sua Machine. Essas opções não aparecem no celular nem dentro do app para computador.

## Windows

Abra o instalador. Ele é instalado apenas para você, sem precisar de uma conta de administrador, e tem assinatura da Salesflare. Em um computador que nunca usou o WebView2, a instalação leva alguns segundos a mais para configurá-lo. Depois disso, o app inicia na hora. O app se atualiza sozinho (veja Atualizações abaixo).

## Mac

Baixe o app na Mac App Store, em um Mac com macOS 14 ou mais recente e processador Apple silicon ou Intel. A loja mantém o app atualizado.

O arquivo zip contém o mesmo app para macOS 13 ou mais recente. Descompacte-o, mova The Machine para Aplicativos e abra o app por lá. Na primeira vez, o macOS pergunta se você quer abrir um app baixado da internet: escolha **Abrir**. O app tem assinatura e notarização da Apple e se atualiza sozinho.

## Linux

- Qualquer distribuição: torne o AppImage executável com `chmod +x` e abra-o. Se aparecer uma mensagem dizendo que o FUSE está faltando, instale `fuse3`.
- Ubuntu 22.04, Debian 12 ou mais recente: `sudo apt install ./the-machine-desktop-amd64.deb`. O pacote inclui WebKitGTK e gtk-layer-shell.
- Arch e Omarchy: coloque o PKGBUILD em uma pasta vazia e execute `makepkg -si` nela. O comando baixa essa versão, confere se ela corresponde ao checksum no arquivo e a instala. No Hyprland, como no Omarchy, o robô fica acima das outras janelas sem ter uma janela própria.

O AppImage se atualiza sozinho quando está em uma pasta sua, como ~/Applications. O pacote .deb e o pacote do Arch ficam a cargo do apt e do pacman: as Configurações avisam quando há uma versão mais recente, com a opção de baixar o .deb ou o PKGBUILD. Um AppImage descompactado em uma pasta não se atualiza sozinho. Use o AppImage como ele está.

## Atualizações

No Windows, no Mac fora da loja e ao usar o AppImage, o app procura uma nova versão a cada poucas horas e a baixa. Ele instala a atualização quando isso não atrapalha nada: quando você fecha o app, logo depois que ele inicia ou quando nenhuma de suas janelas fica aberta por meia hora. O app nunca instala uma atualização enquanto uma de suas janelas estiver aberta.

Para instalar a atualização na hora, use o ícone do app ao lado do relógio ou as Configurações. Depois de uma atualização, o app avisa nas Configurações.

## Conferir um download

Todos os arquivos incluem a procedência de compilação do GitHub, que mostra que foram compilados a partir do código da The Machine pelo próprio fluxo de trabalho dela. Com a [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Entrar

Na primeira vez, a janela do app abre na tela de login. Em uma Machine hospedada ou em uma Machine na The Machine Network, o app abre sua conta no navegador e volta para ele. Uma Machine hospedada por você precisa do próprio endereço, acessível por um computador na sua rede Tailscale. No computador onde sua Machine está rodando (Linux ou macOS), o app entra na sua conta automaticamente, sem Tailscale.

Uma página da sua Machine pode trazer o app para a frente por meio de um link próprio, `computer.themachine.desktop://open`. O link só abre o app ou uma das suas tarefas nele.

Quando **Abrir na The Machine** ou **Chat**, em uma tarefa no Todoist, Microsoft To Do ou Google Tasks, abre no navegador em um computador onde você usa o app para computador, a página pergunta **Abrir esta tarefa no app para computador?**. **Abrir** abre a tarefa no app. A página no navegador continua funcionando também.

Para usar o painel como um app do Chrome ou Edge, em vez disso, veja [Instalar o app](phone-app.md).

## O robô

O robô desaparece quando a janela do app está em primeiro plano e volta quando outra janela fica na frente ou quando você minimiza ou fecha a janela. Se você tiver mais de um monitor, ele fica naquele em que está a janela do app, até você arrastá-lo para outro (no Hyprland, Sway e KDE, fica no monitor principal). Para ativá-lo ou desativá-lo, acesse Configurações (Ctrl+comma ou Command-comma no Mac) e escolha **Mostrar o robô**.

O balão do robô avisa quando sua Machine está reiniciando ou não responde a três tentativas seguidas. A mensagem desaparece assim que ela responde.

## Gravar uma reunião

No Linux, o app pode gravar uma chamada sem a entrada de um bot: ele grava o microfone e o áudio reproduzido pelo computador em uma única faixa.

Quando uma reunião do Zoom, Meet ou Teams no seu calendário está acontecendo, o robô pergunta se você quer gravá-la (se o robô estiver desativado, uma notificação avisa). O app só começa a gravar quando você escolhe **Gravar**. Reuniões cujas notas já vêm do Zoom, Meet ou Teams não são oferecidas. A opção **Gravar uma reunião** no menu do robô grava qualquer chamada.

Durante a gravação, o robô mostra um ponto vermelho e o tempo decorrido. Clique nele para pausar ou parar a gravação. Ela para automaticamente quando a chamada termina ou depois de 2 horas. Avise às pessoas da reunião que você está gravando.

Sua Machine recebe o áudio em trechos de 30 segundos, guarda só o texto e cria notas e tarefas, como faz com uma gravação do seu [relógio](wear-os.md). Sem conexão, os trechos ficam no seu computador, legíveis só por você, e são enviados mais tarde. Uma gravação só vai para a Machine em que você estava conectado quando a fez.

As notificações do app seguem a coluna **Computador** em **Configurações**, **Notificações** no painel. Veja [Notificações](notifications.md).
