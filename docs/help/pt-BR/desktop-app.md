---
title: O app para computador
area: getting-started
summary: A The Machine no Windows, Mac e Linux: seu painel em uma janela própria e um robô no canto da tela.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: e3cbd7fcb2423cc4
---
O app para computador abre seu painel em uma janela própria. Um robozinho fica no canto da tela: clique nele para adicionar uma tarefa, perguntar sobre suas mensagens ou ver o que é para você. É um protótipo.

## Baixar

Cada link sempre leva à versão mais recente:

- Windows 10 ou 11, 64 bits: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac com macOS 14 ou mais recente: a [Mac App Store](https://apps.apple.com/app/id6829875215). Para macOS 13 ou sem acesso à loja: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), o [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) para Ubuntu e Debian ou o [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) para Arch e Omarchy

Os links também estão no seu painel. No computador, **Configurações**, **Apps** lista os três, com **Este computador** ao lado do que corresponde ao seu. No Mac, o link abre a Mac App Store. A tarefa **Aproveite mais a The Machine** tem a opção **Baixar o app para computador**, que baixa a versão para seu computador ou abre as instruções para Linux abaixo. Ela desaparece quando o app está conectado à sua Machine. Essas opções não aparecem no celular nem dentro do app para computador.

## Windows

Abra o instalador. Ele é instalado só para você, sem precisar de uma conta de administrador, e é assinado pela Salesflare. Em um computador que ainda não tenha usado o WebView2, a preparação leva alguns segundos a mais. Depois disso, o app inicia na hora. O app se atualiza sozinho (veja Atualizações abaixo).

## Mac

Baixe o app na Mac App Store. Ele funciona no macOS 14 ou mais recente, tanto em computadores com Apple silicon quanto com Intel. A loja mantém o app atualizado.

O arquivo zip contém o mesmo app para macOS 13 ou mais recente. Descompacte-o, mova The Machine para Aplicativos e abra-o por lá. Na primeira vez, o macOS pergunta se você quer abrir um app baixado da internet. Escolha Abrir. O app é assinado e notarizado, e se atualiza sozinho.

## Linux

- Qualquer distribuição: torne o AppImage executável com `chmod +x` e inicie-o. Se aparecer uma mensagem dizendo que o FUSE está ausente, instale `fuse3`.
- Ubuntu 22.04, Debian 12 ou mais recente: `sudo apt install ./the-machine-desktop-amd64.deb`. O WebKitGTK e o gtk-layer-shell já vêm incluídos.
- Arch e Omarchy: coloque o PKGBUILD em uma pasta vazia e execute `makepkg -si` nela. O comando baixa essa versão, confere se ela corresponde ao checksum no arquivo e a instala. No Hyprland, como no Omarchy, o robô fica acima das outras janelas sem ter uma janela própria.

O AppImage e o .deb são assinados. O AppImage se atualiza sozinho quando está em uma pasta sua, como ~/Applications. O .deb e o pacote do Arch ficam a cargo do apt e do pacman: o menu do robô mostra Atualização pronta… quando há uma versão mais recente, e as Configurações têm a opção Baixar para o .deb ou o PKGBUILD. Um AppImage descompactado em uma pasta não se atualiza sozinho. Use o AppImage sem descompactá-lo.

## Atualizações

No Windows, no Mac fora da loja e ao usar o AppImage, o app procura uma nova versão a cada poucas horas e a baixa. Ele a instala quando isso não interrompe nada: quando você fecha o app, logo depois que ele inicia ou quando nenhuma das janelas fica aberta por meia hora. O app nunca instala uma atualização enquanto uma janela estiver aberta.

Para instalar a atualização na hora, use o ícone do app ao lado do relógio ou acesse as Configurações. Depois da atualização, o app avisa nas Configurações.

## Verificar um download

Todos os arquivos têm a procedência de build do GitHub, que mostra que foram compilados a partir do código da The Machine pelo próprio fluxo de trabalho do projeto. Com a [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

O AppImage e o .deb para Linux também têm uma assinatura ao lado, em um arquivo com o mesmo nome seguido de `.sig`. A assinatura usa a chave com a qual as atualizações do app são verificadas. As instruções para verificá-la com o minisign estão no [README do app para computador](https://github.com/Salesflare/TheMachine/blob/main/desktop/README.md#releases).

## Entrar

Na primeira vez, a janela do app abre na tela de login. Se você usa uma Machine hospedada ou uma na The Machine Network, o app abre sua conta no navegador e depois volta para ele. Uma Machine auto-hospedada precisa do próprio endereço, acessível por um computador na sua rede Tailscale. No computador em que sua Machine está rodando (Linux ou macOS), o app entra automaticamente, sem precisar do Tailscale.

Uma página da sua Machine pode trazer o app para a frente por meio de um link próprio, `computer.themachine.desktop://open`. O link só abre o app ou uma das suas tarefas nele.

Quando **Abrir na The Machine** ou **Chat**, em uma tarefa no Todoist, Microsoft To Do ou Google Tasks, abre no navegador em um computador onde você usa o app para computador, a página pergunta **Abrir esta tarefa no app para computador?**. **Abrir** abre a tarefa no app. A página no navegador continua funcionando também.

O link **Abrir na The Machine** no corpo de uma cópia do TickTick funciona da mesma forma.

Para usar o painel como um app do Chrome ou Edge, veja [Instalar o app](phone-app.md).

## O robô

O robô desaparece quando a janela do app está em primeiro plano e volta quando outra janela fica em primeiro plano ou quando você minimiza ou fecha a janela. Se você tiver mais de um monitor, ele fica no monitor em que está a janela do app, até você arrastá-lo para outro lugar. No Hyprland, Sway e KDE, ele fica no monitor principal. Para ativá-lo ou desativá-lo, acesse Configurações (Ctrl+vírgula ou Command-vírgula no Mac) e escolha Mostrar o robô.

A caixa do robô avisa quando sua Machine está reiniciando ou não responde a três tentativas seguidas. A mensagem desaparece assim que ela responde.

## Gravar uma reunião

No Linux, o app pode gravar uma chamada sem que um bot participe: o microfone e o áudio reproduzido pelo computador ficam em uma única faixa.

Quando uma reunião do Zoom, Meet ou Teams no seu calendário está acontecendo, o robô pergunta se você quer gravá-la. Se o robô não estiver ativo, uma notificação faz a pergunta. Ele nunca começa a gravar até você escolher Gravar. Reuniões cujas notas já vêm do Zoom, Meet ou Teams não aparecem como opção. A opção Gravar uma reunião no menu do robô grava qualquer chamada.

Durante a gravação, o robô mostra um ponto vermelho e o tempo decorrido. Clique nele para pausar ou parar. A gravação para automaticamente quando a chamada termina ou depois de 2 horas. Avise às pessoas na reunião que você está gravando.

Sua Machine recebe o áudio em trechos de 30 segundos, guarda apenas o texto e cria as notas e tarefas, como faz com uma gravação do seu [relógio](wear-os.md). Se não houver conexão, os trechos ficam no seu computador, legíveis apenas por você, e são enviados depois. A gravação só vai para a Machine em que você estava conectado quando a fez.

As notificações do app seguem a coluna **Computador** em **Configurações**, **Notificações** no painel. Veja [Notificações](notifications.md).
