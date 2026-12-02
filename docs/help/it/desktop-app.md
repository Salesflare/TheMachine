---
title: L’app desktop
area: getting-started
summary: The Machine su Windows, Mac e Linux: la tua dashboard in una finestra dedicata e un robottino in un angolo dello schermo.
code: desktop/README.md, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 9bce7571aa3475f5
---
L’app desktop apre la tua dashboard in una finestra dedicata. In un angolo dello schermo c’è un robottino: cliccaci per aggiungere un’attività, chiedere informazioni sui messaggi o vedere cosa c’è per te. È un prototipo.

## Scarica l’app

Ogni link porta sempre alla versione più recente:

- Windows 10 o 11, 64 bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac con macOS 13 o versioni successive: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bit: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), il [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) per Ubuntu e Debian oppure il [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) per Arch e Omarchy

Li trovi anche nella tua dashboard. Su un computer, in **Impostazioni** > **App** trovi tutti e tre i download; sul computer che stai usando compare **Questo computer**. L’attività **Sfrutta al meglio The Machine** include **Scarica l’app desktop**: scarica la versione per il tuo computer oppure apre le istruzioni per Linux qui sotto. L’attività scompare quando accedi alla tua Machine dall’app. Non compare sul telefono né nell’app desktop.

## Windows

Apri il programma di installazione. Si installa solo per te, senza bisogno dei permessi di amministratore, ed è firmato da Salesflare. Se sul computer non è mai stata usata un’app con WebView2, la preparazione richiede qualche secondo in più. Al termine, l’app si avvia subito. L’app si aggiorna automaticamente: nelle Impostazioni ti avvisa quando è disponibile una nuova versione.

## Mac

Estrai il file zip, sposta The Machine in Applicazioni e aprila da lì. La prima volta, macOS ti chiede se vuoi aprire un’app scaricata da internet: scegli Apri. L’app è firmata e autenticata da Apple e si aggiorna automaticamente.

## Linux

- Qualsiasi distribuzione: rendi eseguibile l’AppImage con `chmod +x` e avviala. Se compare un messaggio che segnala l’assenza di FUSE, installa `fuse3`.
- Ubuntu 22.04, Debian 12 o versioni successive: `sudo apt install ./the-machine-desktop-amd64.deb`. Include WebKitGTK e gtk-layer-shell.
- Arch e Omarchy: metti il PKGBUILD in una cartella vuota ed esegui `makepkg -si` al suo interno. Scarica quella versione, la verifica con il checksum contenuto nel file e la installa. Su Hyprland, come nella configurazione di Omarchy, il robottino resta davanti alle altre finestre senza avere una finestra propria.

L’AppImage si aggiorna automaticamente se si trova in una tua cartella, per esempio ~/Applications: nelle Impostazioni ti avvisa quando è disponibile una nuova versione. Il pacchetto .deb e quello per Arch si aggiornano con apt e pacman. Nelle Impostazioni trovi l’avviso quando è disponibile una versione più recente, con l’opzione Download per il file .deb o PKGBUILD. Un’AppImage estratta in una cartella non si aggiorna automaticamente: usa l’AppImage così com’è.

## Verifica un download

Ogni file include la provenienza della build di GitHub, che mostra che è stato creato dal workflow di The Machine a partire dal codice di The Machine. Con la [CLI di GitHub](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Accedi

Al primo avvio, si apre la finestra di accesso. Se usi una Machine ospitata o una sulla The Machine Network, si apre il tuo account nel browser e poi l’app si riapre. Per una Machine ospitata da te, serve il suo indirizzo, accessibile da un computer connesso alla tua rete Tailscale.

Una pagina della tua Machine può portare l’app in primo piano con un link dedicato, `computer.themachine.desktop://open`. Il link apre solo l’app e non contiene altri dati.

Se preferisci usare la dashboard come app di Chrome o Edge, consulta [Installa l’app](phone-app.md).

## Il robottino

Il robottino scompare quando la finestra dell’app è in primo piano e ricompare quando è in primo piano un’altra finestra, o quando riduci a icona o chiudi quella dell’app. Se hai più monitor, resta su quello in cui si trova la finestra dell’app finché non lo sposti su un altro. Su Hyprland, Sway e KDE resta sul monitor principale. Per attivarlo o disattivarlo, vai in Impostazioni (Ctrl+virgola, o Comando+virgola su Mac) e scegli **Mostra il robottino**.

Le notifiche dell’app seguono la colonna **Computer** in **Impostazioni** > **Notifiche** della dashboard. Consulta [Notifiche](notifications.md).
