---
title: L’app desktop
area: getting-started
summary: The Machine su Windows, Mac e Linux: la tua dashboard in una finestra tutta sua e un robottino in un angolo dello schermo.
code: desktop/README.md, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: b24609fdf1aca889
---
L’app desktop apre la tua dashboard in una finestra tutta sua. Un robottino resta in un angolo dello schermo: fai clic per aggiungere un’attività, chiedere informazioni sui tuoi messaggi o vedere cosa c’è per te. È un prototipo.

## Scarica l’app

Ogni link porta sempre alla versione più recente:

- Windows 10 o 11, 64 bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac con macOS 14 o versioni successive: [Mac App Store](https://apps.apple.com/app/id6829875215). Per macOS 13 o se non hai accesso allo store: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bit: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), il file [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) per Ubuntu e Debian oppure il [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) per Arch e Omarchy

Trovi i link anche nella dashboard. Su un computer, in **Impostazioni**, **App** trovi tutte e tre le versioni. Quella per il tuo computer è contrassegnata da **Questo computer**; su Mac, il link apre il Mac App Store. Nell’attività **Sfrutta al meglio The Machine** trovi **Scarica l’app desktop**: scarica la versione per il tuo computer oppure apre le istruzioni per Linux qui sotto. L’attività scompare quando accedi alla tua Machine dall’app. I link non sono disponibili sul telefono né nell’app desktop.

## Windows

Apri il programma di installazione. Si installa solo per te, senza bisogno dei permessi di amministratore, ed è firmato da Salesflare. Se sul computer non è mai stato usato WebView2, occorrono alcuni secondi in più per prepararlo. Al termine, l’app si avvia subito. L’app si aggiorna automaticamente (vedi Aggiornamenti qui sotto).

## Mac

Scaricala dal Mac App Store, su macOS 14 o versioni successive, con Apple silicon o processore Intel. Lo store la mantiene aggiornata.

Il file zip contiene la stessa app per macOS 13 o versioni successive. Estrailo, sposta The Machine in Applicazioni e aprila da lì. macOS ti chiederà una volta se vuoi aprire un’app scaricata da internet: scegli Apri. L’app è firmata e autenticata da Apple e si aggiorna automaticamente.

## Linux

- Qualsiasi distribuzione: rendi eseguibile l’AppImage con `chmod +x` e avviala. Se segnala che manca FUSE, installa `fuse3`.
- Ubuntu 22.04, Debian 12 o versioni successive: `sudo apt install ./the-machine-desktop-amd64.deb`. Include WebKitGTK e gtk-layer-shell.
- Arch e Omarchy: metti il PKGBUILD in una cartella vuota ed esegui `makepkg -si` da lì. Scarica quella versione, la verifica con il checksum nel file e la installa. Su Hyprland, come in Omarchy, il robottino resta sopra le altre finestre senza avere una finestra propria.

L’AppImage si aggiorna automaticamente se si trova in una tua cartella, per esempio ~/Applications. Il file .deb e il pacchetto Arch vengono gestiti da apt e pacman: nelle Impostazioni viene indicato quando è disponibile una versione più recente, con l’opzione Scarica per il file .deb o il PKGBUILD. Un’AppImage estratta in una cartella non si aggiorna automaticamente: usala così com’è.

## Aggiornamenti

Su Windows, su Mac fuori dallo store e con l’AppImage, l’app cerca una nuova versione ogni poche ore e la scarica. La installa quando non interrompe nulla: quando chiudi l’app, subito dopo l’avvio o quando nessuna delle sue finestre è stata aperta per mezz’ora. Non installa mai aggiornamenti mentre una sua finestra è aperta.

Per installarla subito, usa l’icona dell’app accanto all’orologio oppure vai nelle sue Impostazioni. Al termine dell’aggiornamento, l’app te lo segnala nelle Impostazioni.

## Verifica un download

Ogni file include le informazioni di provenienza della build di GitHub, che mostrano che è stato creato dal workflow di The Machine a partire dal codice di The Machine. Con [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Accedi

Al primo avvio, si apre la finestra per accedere. Se usi una Machine ospitata o una Machine su The Machine Network, l’app apre il tuo account nel browser e poi torna all’app. Per una Machine ospitata da te, serve il suo indirizzo, da un computer collegato alla tua rete Tailscale.

Una pagina della tua Machine può portare l’app in primo piano con il link dedicato, `computer.themachine.desktop://open`. Il link apre solo l’app o una delle tue attività.

Se, su un computer dove usi l’app desktop, **Apri in The Machine** o **Chat** su un compito in Todoist, Microsoft To Do o Google Tasks si apre nel browser, la pagina ti chiede **Aprire questa attività nell’app desktop?**. **Apri** la apre nell’app. Puoi continuare a usare anche la pagina nel browser.

Per usare la dashboard come app di Chrome o Edge, consulta [Installa l’app](phone-app.md).

## Il robottino

Il robottino scompare quando la finestra dell’app è in primo piano e ricompare quando lo è un’altra finestra oppure quando riduci a icona o chiudi l’app. Se hai più monitor, resta su quello in cui si trova la finestra dell’app, finché non lo trascini altrove (su Hyprland, Sway e KDE resta sul monitor principale). Per attivarlo o disattivarlo, vai in Impostazioni (Ctrl+virgola, o Command-virgola su Mac) e scegli Mostra il robottino.

Il riquadro del robottino segnala quando la tua Machine si sta riavviando o non risponde per tre tentativi consecutivi. Il messaggio scompare appena la Machine risponde.

Le notifiche dell’app seguono la colonna **Computer** in **Impostazioni**, **Notifiche** nella dashboard. Consulta [Notifiche](notifications.md).
