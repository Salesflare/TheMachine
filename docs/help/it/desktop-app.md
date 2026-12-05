---
title: L’app desktop
area: getting-started
summary: The Machine su Windows, Mac e Linux: la tua dashboard in una finestra tutta sua e un robot in un angolo dello schermo.
code: desktop/README.md, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 88200cbbe83d3b7e
---
L’app desktop apre la tua dashboard in una finestra tutta sua. Un piccolo robot compare in un angolo dello schermo: cliccaci per aggiungere un’attività, chiedere informazioni sui tuoi messaggi o vedere cosa c’è per te. È un prototipo.

## Scarica l’app

Ogni link rimanda sempre alla versione più recente:

- Windows 10 o 11, 64 bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac con macOS 14 o versioni successive: [Mac App Store](https://apps.apple.com/app/id6829875215). Per macOS 13 o se non hai accesso allo store: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bit: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), il pacchetto [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) per Ubuntu e Debian oppure il [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) per Arch e Omarchy

Li trovi anche nella tua dashboard. Su un computer, in **Impostazioni** > **App** trovi tutti e tre i download; quello per **Questo computer** è il tuo. Su Mac, il link apre il Mac App Store. Nell’attività **Sfrutta al meglio The Machine** trovi **Scarica l’app desktop**: scarica la versione per il tuo computer oppure apre le istruzioni per Linux qui sotto. L’attività scompare quando l’app ha effettuato l’accesso alla tua Machine. Nessuna delle due opzioni è visibile sul telefono o nell’app desktop.

## Windows

Apri il programma di installazione. Si installa solo per te, senza bisogno dei permessi di amministratore, ed è firmato da Salesflare. Se sul computer non è mai stato usato WebView2, la preparazione richiede qualche secondo in più; poi l’app si avvia subito. L’app si aggiorna da sola: nelle **Impostazioni** ti avvisa quando è pronta una nuova versione.

## Mac

Scaricala dal Mac App Store. È compatibile con macOS 14 o versioni successive, con Apple silicon o Intel. Lo store la mantiene aggiornata.

Il file zip contiene la stessa app per macOS 13 o versioni successive. Estrailo, sposta The Machine in Applicazioni e aprila da lì. macOS ti chiede una volta se vuoi aprire un’app scaricata da internet: scegli **Apri**. L’app è firmata e autenticata da Apple e si aggiorna da sola.

## Linux

- Qualsiasi distribuzione: rendi eseguibile l’AppImage con `chmod +x` e avviala. Se compare un messaggio che indica che manca FUSE, installa `fuse3`.
- Ubuntu 22.04, Debian 12 o versioni successive: `sudo apt install ./the-machine-desktop-amd64.deb`. Include WebKitGTK e gtk-layer-shell.
- Arch e Omarchy: metti il PKGBUILD in una cartella vuota ed esegui `makepkg -si` al suo interno. Scarica quella versione, ne verifica la corrispondenza con il checksum nel file e la installa. Su Hyprland, come configurato da Omarchy, il robot resta sopra le altre finestre senza avere una finestra propria.

L’AppImage si aggiorna da sola se si trova in una tua cartella, come ~/Applications: nelle **Impostazioni** ti avvisa quando è pronta una nuova versione. Il pacchetto .deb e quello per Arch restano gestiti da apt e pacman: nelle **Impostazioni** trovi un avviso quando è disponibile una versione più recente, con il pulsante **Scarica** per il file .deb o il PKGBUILD. Un’AppImage estratta in una cartella non si aggiorna da sola; usa l’AppImage così com’è.

## Verifica un download

Ogni file include le attestazioni di compilazione di GitHub, che mostrano che è stato creato dal workflow di The Machine a partire dal codice di The Machine. Con la [CLI di GitHub](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Accedi

La prima volta, si apre una finestra per accedere. Se usi una Machine ospitata o una sulla The Machine Network, l’app apre il tuo account nel browser e poi torna all’app. Una Machine ospitata in autonomia richiede il suo indirizzo, da un computer sulla tua rete Tailscale.

Una pagina della tua Machine può portare l’app in primo piano con un link dedicato, `computer.themachine.desktop://open`. Il link apre solo l’app oppure una delle tue attività al suo interno.

Se **Apri in The Machine** o **Chat** su un’attività in Todoist, Microsoft To Do o Google Tasks si apre nel browser, su un computer dove usi l’app desktop, la pagina ti chiede **Aprire questa attività nell’app desktop?**. **Apri** la apre nell’app. Puoi continuare a usare anche la pagina del browser.

Per usare la dashboard come app di Chrome o Edge, invece, consulta [Installa l’app](phone-app.md).

## Il robot

Il robot scompare quando la finestra dell’app è in primo piano e ricompare quando lo è un’altra finestra, oppure quando riduci a icona o chiudi la finestra dell’app. Se hai più monitor, si posiziona su quello in cui si trova la finestra dell’app, finché non lo trascini altrove. Su Hyprland, Sway e KDE si posiziona sul monitor principale. Per attivarlo o disattivarlo: **Impostazioni** (Ctrl+virgola o Command-virgola su Mac), **Mostra il robot**.

Le notifiche dell’app seguono la colonna **Computer** in **Impostazioni** > **Notifiche** nella dashboard. Consulta [Notifiche](notifications.md).
