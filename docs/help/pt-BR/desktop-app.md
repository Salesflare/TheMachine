---
title: O app para computador
area: getting-started
summary: The Machine no Windows, Mac e Linux: seu painel em uma janela própria e um robô no canto da tela.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: f4bcddceb220a592
---
O app para computador abre seu painel em uma janela própria. Um robô pequeno fica no canto da tela: clique nele para adicionar uma tarefa, perguntar sobre suas mensagens ou ver o que é para você. É um protótipo.

## Baixe o app

Cada link sempre tem a versão mais recente:

- Windows 10 ou 11, 64 bits: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac com macOS 14 ou mais recente: [Mac App Store](https://apps.apple.com/app/id6829875215). Para macOS 13 ou sem a loja: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) para Ubuntu e Debian ou [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) para Arch e Omarchy

Eles também aparecem no seu painel. Em um computador, **Configurações**, **Apps** lista os três. No seu, aparece **Este computador**; no Mac, o link abre a Mac App Store. A tarefa **Aproveite mais a The Machine** inclui **Baixar o app para computador**, que baixa a versão para seu computador ou abre as instruções para Linux abaixo. Ela desaparece quando o app entra na sua Machine. Essas opções não aparecem no celular nem dentro do app para computador.

## Windows

Abra o instalador. Ele é instalado só para você, sem precisar de administrador, e tem assinatura da Salesflare. Em um computador que nunca usou o WebView2, a preparação leva alguns segundos a mais. Depois, o app inicia imediatamente. O app se atualiza sozinho (veja Atualizações abaixo).

## Mac

Baixe o app na Mac App Store, em um Mac com macOS 14 ou mais recente e Apple silicon ou Intel. A loja mantém o app atualizado.

O arquivo zip contém o mesmo app para macOS 13 ou mais recente. Descompacte-o, mova The Machine para Aplicativos e abra o app por lá. O macOS pergunta uma vez se você quer abrir um app baixado da internet: escolha Abrir. O app tem assinatura e notarização, e se atualiza sozinho.

## Linux

- Qualquer distribuição: torne o AppImage executável com `chmod +x` e inicie-o. Se aparecer uma mensagem dizendo que falta o FUSE, instale `fuse3`.
- Ubuntu 22.04, Debian 12 ou mais recente: `sudo apt install ./the-machine-desktop-amd64.deb`. O WebKitGTK e o gtk-layer-shell vêm incluídos.
- Arch e Omarchy: coloque o PKGBUILD em uma pasta vazia e execute `makepkg -si` nela. O comando baixa essa versão, confere se ela corresponde ao checksum no arquivo e a instala. No Hyprland, como no Omarchy, o robô fica sobre as outras janelas, sem ter uma janela própria.

O AppImage e o .deb têm assinatura. O AppImage se atualiza sozinho quando fica em uma pasta sua, como ~/Applications. O .deb e o pacote do Arch são gerenciados pelo apt e pelo pacman: quando há uma versão mais recente, o menu do robô mostra Atualização pronta… e, em Configurações, aparece Baixar para o .deb ou PKGBUILD. Um AppImage descompactado em uma pasta não se atualiza sozinho. Use o AppImage como está.

## Atualizações

No Windows, no Mac fora da loja e no AppImage, o app procura uma nova versão a cada poucas horas e a baixa. A instalação acontece quando não interrompe nada: quando você fecha o app, logo depois que ele inicia ou quando nenhuma janela dele fica aberta por meia hora. O app nunca se atualiza enquanto uma janela está aberta nem durante a gravação de uma reunião. Nesse caso, a atualização espera a gravação terminar.

Para instalar a atualização na hora, use o ícone do app perto do relógio ou abra Configurações. Depois da atualização, o app avisa em Configurações.

## Confira um download

Todos os arquivos incluem a procedência da compilação do GitHub, que mostra que foram compilados a partir do código da The Machine pelo fluxo de trabalho dela. Com a [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

O AppImage e o .deb para Linux também vêm com uma assinatura ao lado, em um arquivo com o mesmo nome seguido de `.sig`. A assinatura usa a chave que o app usa para verificar as atualizações. Veja como conferir a assinatura com minisign no [README do app para computador](https://github.com/Salesflare/TheMachine/blob/main/desktop/README.md#releases).

## Entre na sua conta

Na primeira vez, a janela do app abre para você entrar. Se sua Machine estiver hospedada ou estiver na The Machine Network, o app abre sua conta no navegador e depois retorna. Para uma Machine auto-hospedada, use o endereço dela em um computador da sua rede Tailscale. No computador em que sua Machine está instalada (Linux ou macOS), o app entra na sua conta automaticamente, sem Tailscale.

Uma página da sua Machine pode colocar o app em primeiro plano por meio de um link próprio, `computer.themachine.desktop://open`. O link só abre o app, uma das suas tarefas ou uma tela de login que você estava configurando.

Quando **Open in The Machine** ou **Chat** em uma tarefa no Todoist, Microsoft To Do ou Google Tasks abre no navegador, em um computador em que você usa o app para computador, a página pergunta **Abrir esta tarefa no app para computador?**. **Abrir** abre a tarefa no app. A página no navegador continua funcionando.

O link **Open in The Machine** no corpo de uma cópia do TickTick funciona da mesma forma.

Para usar o painel como um app do Chrome ou Edge, veja [Instale o app](phone-app.md).

## O robô

O robô desaparece enquanto a janela do app está em primeiro plano e volta quando outra janela fica na frente, ou quando você minimiza ou fecha a janela. Se você tiver mais de um monitor, ele fica no monitor onde está a janela do app, até você arrastá-lo para outro lugar. No Hyprland, Sway e KDE, ele fica no monitor principal. Para ativá-lo ou desativá-lo, abra Configurações (Ctrl+vírgula ou Command-vírgula no Mac) e selecione Mostrar o robô.

A caixa do robô avisa quando sua Machine está reiniciando ou não responde após três tentativas seguidas. A mensagem desaparece assim que ela responde.

Quando algo que você pediu fica pronto, o robô pode levantar a mão em vez de enviar uma notificação. Estamos testando esse recurso: veja [Notificações](notifications.md#the-robot-raises-its-hand).

## Faça uma captura de tela para criar uma tarefa

No menu do app, escolha **Captura de tela para The Machine**. No Windows, o menu fica no ícone perto do relógio; no Mac, na barra de menus. A opção também fica no menu do robô em todos os sistemas (clique com o botão direito no robô). Selecione uma área ou janela. **Nova tarefa** abre com a imagem. Pressione Esc para cancelar a captura. A tarefa só é adicionada quando você a adiciona.

Ou pressione Ctrl+Shift+9 (Command-Shift-9 no Mac) em qualquer programa. Em **Configurações**, você pode desativar essas teclas. No Linux com Wayland, elas vêm desativadas: ative-as em **Configurações**, e seu ambiente de desktop vai pedir permissão. Se outro programa usar as mesmas teclas, elas continuam funcionando nele.

No Mac, o macOS pergunta uma vez se The Machine pode gravar a tela. Se você não permitiu, ative a permissão em Ajustes do Sistema, Privacidade e Segurança, Gravação de Tela e Áudio do Sistema. No app da Mac App Store, você escolhe uma janela ou tela, e o macOS não pergunta nada. No Windows, não aparece nenhuma pergunta. No Linux, seu ambiente de desktop pode perguntar antes, e alguns ambientes não permitem fazer capturas de tela. Nesse caso, a opção não aparece no menu.

## Grave uma reunião

O app pode gravar uma chamada sem que um bot participe: ele grava o microfone e o áudio reproduzido pelo computador em uma única faixa. A gravação funciona no Linux e também no Windows (64 bits) e no Mac, se esse recurso estiver ativado na sua Machine.

Para gravar uma chamada, clique com o botão direito no robô (ou abra a caixa dele e clique nos três pontos) e selecione Gravar uma reunião. No Windows, também há a opção Gravar uma reunião no ícone do app perto do relógio. No Mac, ela fica no ícone do app na barra de menus.

Quando há uma reunião do Zoom, Meet ou Teams no seu calendário, o robô pergunta se você quer gravá-la (sem o robô, você recebe uma notificação). A gravação só começa quando você seleciona Gravar. Reuniões cujas anotações já vêm do Zoom, Meet ou Teams não são oferecidas. Uma reunião do Zoom organizada por outra pessoa é oferecida, porque o Zoom só fornece as anotações das reuniões que você organiza.

Durante a gravação, o robô mostra um ponto vermelho e o tempo. Clique nele para pausar ou parar. A gravação para automaticamente quando a chamada termina ou após 2 horas. Avise às pessoas na reunião que você está gravando.

Sua Machine recebe o áudio em trechos de 30 segundos, guarda apenas o texto e cria as anotações e tarefas, assim como faz com uma gravação do seu [relógio](wear-os.md). Sem conexão, os trechos ficam no seu computador, legíveis só por você, e são enviados depois. Uma gravação só é enviada à Machine em que você estava conectado quando a fez.

As notificações do app seguem a coluna **Computador** em **Configurações**, **Notificações** no painel. Veja [Notificações](notifications.md).
