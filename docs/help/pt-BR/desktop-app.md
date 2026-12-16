---
title: O app para computador
area: getting-started
summary: A The Machine no Windows, Mac e Linux: seu painel em uma janela própria e um robô em um canto da tela.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 7e4f0a4921c98af6
---
O app para computador abre seu painel em uma janela própria. Um pequeno robô fica em um canto da tela: clique nele para adicionar uma tarefa, perguntar sobre suas mensagens ou ver o que é para você. É um protótipo.

## Baixar

Cada link sempre tem a versão mais recente:

- Windows 10 ou 11, 64 bits: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac com macOS 14 ou mais recente: [Mac App Store](https://apps.apple.com/app/id6829875215). Para macOS 13 ou sem a loja: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) para Ubuntu e Debian ou [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) para Arch e Omarchy

O painel também tem esses links. No computador, em **Configurações**, **Apps** lista os três, e mostra **Este computador** ao lado do app instalado. No Mac, o link abre a Mac App Store. A tarefa **Aproveite mais a The Machine** tem a opção **Baixar o app para computador**, que baixa a versão para seu computador ou abre as instruções para Linux abaixo. Essa opção desaparece quando o app está conectado à sua Machine. Ela não aparece no celular nem dentro do app para computador.

## Windows

Abra o instalador. Ele instala o app só para você, sem precisar de administrador, e é assinado pela Salesflare. Se nenhum outro app do computador tiver usado o WebView2, pode levar alguns segundos a mais para prepará-lo. Depois disso, o app abre na hora. O app se atualiza automaticamente (veja Atualizações abaixo).

## Mac

Baixe o app na Mac App Store, no macOS 14 ou mais recente, com Apple silicon ou Intel. A loja mantém o app atualizado.

O arquivo zip contém o mesmo app para macOS 13 ou mais recente. Descompacte-o, mova The Machine para Aplicativos e abra o app por lá. O macOS pergunta uma vez se você quer abrir um app baixado da internet: escolha Abrir. O app é assinado e autenticado pela Apple, e se atualiza automaticamente.

## Linux

- Qualquer distribuição: torne o AppImage executável com `chmod +x` e inicie-o. Se aparecer uma mensagem dizendo que falta FUSE, instale `fuse3`.
- Ubuntu 22.04, Debian 12 ou mais recente: `sudo apt install ./the-machine-desktop-amd64.deb`. O pacote inclui WebKitGTK e gtk-layer-shell.
- Arch e Omarchy: coloque o PKGBUILD em uma pasta vazia e execute `makepkg -si` nela. O comando baixa essa versão, verifica se ela corresponde ao checksum do arquivo e a instala. No Hyprland, como no Omarchy, o robô fica acima das outras janelas sem ter uma janela própria.

O AppImage se atualiza automaticamente quando está em uma pasta sua, como ~/Applications. O pacote .deb e o pacote do Arch são atualizados pelo apt e pelo pacman: em Configurações, o app avisa quando há uma versão nova e oferece Download para o .deb ou o PKGBUILD. Um AppImage descompactado em uma pasta não se atualiza automaticamente. Use o AppImage como está.

## Atualizações

No Windows, no Mac fora da loja e quando é usado como AppImage, o app procura uma nova versão a cada poucas horas e faz o download. Ele instala a atualização quando isso não interrompe nada: quando você fecha o app, logo depois que ele inicia ou quando nenhuma das janelas fica aberta por meia hora. O app nunca instala uma atualização enquanto uma janela está aberta.

Para instalar a atualização na hora, use o ícone do app perto do relógio ou abra as Configurações do app. Depois de uma atualização, as Configurações avisam.

## Verificar um download

Todos os arquivos têm a procedência de build do GitHub, que mostra que foram criados a partir do código da The Machine pelo próprio fluxo de trabalho. Com a [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Entrar

Na primeira vez, a janela do app abre na tela de login. Para uma Machine hospedada ou uma Machine na The Machine Network, o app abre sua conta no navegador e depois volta para ele. Uma Machine hospedada por você precisa do próprio endereço, acessível por um computador na sua rede Tailscale. No computador em que sua Machine está instalada (Linux ou macOS), o app entra automaticamente, sem Tailscale.

Uma página da sua Machine pode trazer o app para a frente usando um link próprio, `computer.themachine.desktop://open`. O link só abre o app ou uma das suas tarefas nele.

Quando **Abrir na The Machine** ou **Chat**, em uma tarefa no Todoist, Microsoft To Do ou Google Tasks, abre no navegador em um computador onde você usa o app para computador, a página pergunta **Abrir esta tarefa no app para computador?**. **Abrir** abre a tarefa no app. A página do navegador continua funcionando também.

O link **Abrir na The Machine** no corpo de uma cópia do TickTick funciona da mesma forma.

Para usar o painel como um app do Chrome ou Edge, veja [Instalar o app](phone-app.md).

## O robô

O robô desaparece enquanto a janela do app está em primeiro plano e volta quando outra janela fica em primeiro plano, ou quando você minimiza ou fecha a janela. Se você tiver mais de um monitor, o robô fica no monitor em que está a janela do app, até você arrastá-lo para outro (no Hyprland, Sway e KDE, ele fica no monitor principal). Para ativá-lo ou desativá-lo: Configurações (Ctrl+comma ou Command-comma no Mac), **Mostrar o robô**.

A caixa do robô avisa quando sua Machine está reiniciando ou não responde a três tentativas seguidas. A mensagem desaparece assim que ela responde.

## Gravar uma reunião

No Linux, o app pode gravar uma chamada sem que um bot participe: o microfone e o áudio reproduzido pelo computador ficam em uma única faixa.

Quando uma reunião do Zoom, Meet ou Teams do seu calendário está acontecendo, o robô pergunta se você quer gravá-la. Se o robô estiver desativado, você recebe uma notificação. O app nunca grava até você escolher Gravar. Reuniões cujas notas já vêm do Zoom, Meet ou Teams não aparecem como opção. **Gravar uma reunião**, no menu do robô, grava qualquer chamada.

Durante a gravação, o robô mostra um ponto vermelho e o tempo. Clique nele para pausar ou parar. A gravação para automaticamente quando a chamada termina ou depois de 2 horas. Avise às pessoas da reunião que você está gravando.

Sua Machine recebe o áudio em trechos de 30 segundos, guarda somente o texto e cria as notas e tarefas como faz com uma gravação do seu [relógio](wear-os.md). Se não houver conexão, os trechos ficam no seu computador, acessíveis só para você, e são enviados depois. A gravação só é enviada para a Machine em que você estava conectado quando a fez.

As notificações do app seguem a coluna **Computador** em **Configurações**, **Notificações** no painel. Veja [Notificações](notifications.md).
