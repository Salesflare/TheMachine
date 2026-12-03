---
title: L’app desktop
area: getting-started
summary: The Machine su Windows, Mac e Linux: la tua dashboard in una finestra dedicata e un robot in un angolo dello schermo.
code: desktop/README.md, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 243c118765b25640
---
L’app desktop apre la tua dashboard in una finestra dedicata. Un piccolo robot compare in un angolo dello schermo: cliccaci per aggiungere un’attività, fare domande sui tuoi messaggi o vedere cosa c’è per te. È un prototipo.

## Scaricala

Ogni link rimanda sempre alla versione più recente:

- Windows 10 o 11, 64 bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac con macOS 14 o versione successiva: [Mac App Store](https://apps.apple.com/app/id6829875215). Per macOS 13 o se non hai accesso allo store: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bit: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) per Ubuntu e Debian oppure [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) per Arch e Omarchy

Li trovi anche nella tua dashboard. Su un computer, **Impostazioni** > **App** mostra tutti e tre. Sul tuo computer compare **Questo computer**; quello per Mac apre il Mac App Store. Nell’attività **Sfrutta al meglio The Machine** trovi **Scarica l’app desktop**: scarica la versione per il tuo computer o apre le istruzioni per Linux qui sotto. L’attività scompare quando accedi alla tua Machine dall’app. Nessuno dei due compare sul telefono o nell’app desktop.

## Windows

Apri il programma di installazione. Si installa solo per te, senza bisogno dei permessi di amministratore, ed è firmato da Salesflare. Se sul computer non è mai stato usato WebView2, la prima volta ci vorranno alcuni secondi in più per prepararlo. Subito dopo, l’app si avvia. L’app si aggiorna da sola: nelle **Impostazioni** trovi un avviso quando è pronta una nuova versione.

## Mac

Scaricala dal Mac App Store con macOS 14 o versione successiva, su un Mac con Apple silicon o processore Intel. Lo store la mantiene aggiornata.

Il file zip contiene la stessa app, compatibile con macOS 13 o versione successiva. Estrai il file, sposta The Machine in Applicazioni e aprila da lì. macOS ti chiede una volta se vuoi aprire un’app scaricata da internet: scegli Apri. L’app è firmata e autenticata da Apple e si aggiorna da sola.

## Linux

- Qualsiasi distribuzione: rendi eseguibile l’AppImage con `chmod +x` e avviala. Se compare un messaggio che segnala l’assenza di FUSE, installa `fuse3`.
- Ubuntu 22.04, Debian 12 o versioni successive: `sudo apt install ./the-machine-desktop-amd64.deb`. Include WebKitGTK e gtk-layer-shell.
- Arch e Omarchy: inserisci il PKGBUILD in una cartella vuota ed esegui `makepkg -si` al suo interno. Scarica la versione indicata, la verifica con il checksum nel file e la installa. Su Hyprland, come configurato in Omarchy, il robot rimane sopra le altre finestre senza avere una finestra propria.

L’AppImage si aggiorna da sola se si trova in una tua cartella, come ~/Applications. Nelle **Impostazioni** trovi un avviso quando è pronta una nuova versione. Il file .deb e il pacchetto Arch si aggiornano tramite apt e pacman: nelle **Impostazioni** trovi un avviso quando è disponibile una versione più recente, con l’opzione Scarica per il file .deb o il PKGBUILD. Un’AppImage estratta in una cartella non si aggiorna da sola: usala così com’è.

## Verifica un download

Ogni file include la provenienza della build di GitHub, che mostra che è stato compilato a partire dal codice di The Machine tramite il workflow dedicato. Con [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Accedi

La prima volta, si apre la finestra dell’app per accedere. Se usi una Machine ospitata o collegata a The Machine Network, si apre il tuo account nel browser e poi l’app si riapre. Per una Machine self-hosted, inserisci il suo indirizzo da un computer sulla tua rete Tailscale.

Una pagina della tua Machine può portare l’app in primo piano con un link dedicato, `computer.themachine.desktop://open`. Il link apre solo l’app e non trasmette alcun dato.

Per usare la dashboard come app di Chrome o Edge, consulta [Installa l’app](phone-app.md).

## Il robot

Il robot scompare quando la finestra dell’app è in primo piano e ricompare quando lo è un’altra finestra, oppure quando riduci a icona o chiudi quella dell’app. Se hai più monitor, compare su quello in cui si trova la finestra dell’app finché non lo trascini altrove. Su Hyprland, Sway e KDE compare sul monitor principale. Per attivarlo o disattivarlo, vai su **Impostazioni** (Ctrl+comma o Command-comma su Mac) e scegli **Mostra il robot**.

Le notifiche dell’app seguono la colonna **Computer** in **Impostazioni** > **Notifiche** della dashboard. Consulta [Notifiche](notifications.md).
