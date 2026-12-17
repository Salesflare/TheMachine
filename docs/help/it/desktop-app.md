---
title: L’app desktop
area: getting-started
summary: The Machine su Windows, Mac e Linux: la tua dashboard in una finestra tutta sua e un robot in un angolo dello schermo.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 7e4f0a4921c98af6
---
L’app desktop apre la tua dashboard in una finestra tutta sua. Un piccolo robot resta in un angolo dello schermo: fai clic per aggiungere un’attività, chiedere informazioni sui tuoi messaggi o vedere cosa c’è per te. È un prototipo.

## Scarica

Ogni link porta sempre alla versione più recente:

- Windows 10 o 11, 64 bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac con macOS 14 o versioni successive: [Mac App Store](https://apps.apple.com/app/id6829875215). Per macOS 13 o se non vuoi usare lo store: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bit: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), il file [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) per Ubuntu e Debian oppure il [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) per Arch e Omarchy

Li trovi anche nella tua dashboard. Su un computer, in **Impostazioni**, **App** trovi tutti e tre, con **Questo computer** accanto a quello per il tuo computer. Quello per Mac apre il Mac App Store. L’attività **Sfrutta al meglio The Machine** contiene **Scarica l’app desktop**: scarica quella per il tuo computer oppure apre i passaggi per Linux qui sotto. Scompare quando accedi all’app con la tua Machine. Non compare sul telefono né nell’app desktop.

## Windows

Apri il programma di installazione. Si installa solo per te, senza richiedere i permessi di amministratore, ed è firmato da Salesflare. Se sul computer non è mai stato usato WebView2, ci vorranno alcuni secondi in più per installarlo, poi l’app si avvierà subito. L’app si aggiorna automaticamente (vedi Aggiornamenti qui sotto).

## Mac

Scaricala dal Mac App Store su macOS 14 o versioni successive, con Apple silicon o Intel. Lo store la mantiene aggiornata.

Il file zip contiene la stessa app per macOS 13 o versioni successive. Estrailo, sposta The Machine in Applicazioni e aprila da lì. macOS chiede una volta se vuoi aprire un’app scaricata da internet: scegli Apri. È firmata e autenticata da Apple e si aggiorna automaticamente.

## Linux

- Qualsiasi distribuzione: rendi eseguibile l’AppImage con `chmod +x` e avviala. Se compare un messaggio che indica che manca FUSE, installa `fuse3`.
- Ubuntu 22.04, Debian 12 o versioni successive: `sudo apt install ./the-machine-desktop-amd64.deb`. Include WebKitGTK e gtk-layer-shell.
- Arch e Omarchy: metti il PKGBUILD in una cartella vuota ed esegui `makepkg -si` da lì. Scarica quella versione, la verifica con il checksum contenuto nel file e la installa. Su Hyprland, come in Omarchy, il robot resta sopra le altre finestre senza avere una finestra propria.

L’AppImage si aggiorna automaticamente se si trova in una tua cartella, per esempio ~/Applications. Il file .deb e il pacchetto Arch si aggiornano con apt e pacman: Impostazioni indica quando è disponibile una nuova versione, con **Scarica** per il file .deb o il PKGBUILD. Un’AppImage estratta in una cartella non si aggiorna automaticamente: usa l’AppImage così com’è.

## Aggiornamenti

Su Windows, su Mac al di fuori dello store e con l’AppImage, l’app cerca una nuova versione ogni poche ore e la scarica. La installa quando non interrompe nulla: quando chiudi l’app, subito dopo l’avvio oppure quando nessuna delle sue finestre è rimasta aperta per mezz’ora. Non la installa mai mentre una sua finestra è aperta.

Per installarla subito, usa l’icona dell’app accanto all’orologio oppure le sue Impostazioni. Dopo un aggiornamento, le Impostazioni te lo indicano.

## Verifica un download

Ogni file include le informazioni sulla provenienza della build di GitHub, che mostrano che è stato creato dal workflow di The Machine a partire dal suo codice. Con [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Accedi

Al primo avvio, si apre la finestra di accesso. Se usi una Machine ospitata o una su The Machine Network, si apre il tuo account nel browser e poi si torna all’app. Per una Machine ospitata da te, serve il suo indirizzo, da un computer connesso alla tua rete Tailscale. Sul computer che ospita la tua Machine (Linux o macOS), l’app accede automaticamente, senza Tailscale.

Una pagina della tua Machine può portare l’app in primo piano con un link specifico, `computer.themachine.desktop://open`. Il link apre solo l’app oppure una delle tue attività al suo interno.

Quando **Apri in The Machine** o **Chat** su un’attività in Todoist, Microsoft To Do o Google Tasks si apre nel browser, su un computer in cui usi l’app desktop la pagina chiede **Aprire questa attività nell’app desktop?**. **Apri** la apre nell’app. Puoi continuare a usare anche la pagina del browser.

Anche il link **Apri in The Machine** nel corpo di una copia di TickTick funziona allo stesso modo.

Per usare la dashboard come app di Chrome o Edge, vedi [Installa l’app](phone-app.md).

## Il robot

Il robot scompare mentre la finestra dell’app è in primo piano e ricompare quando lo è un’altra finestra, oppure quando riduci a icona o chiudi quella dell’app. Se hai più monitor, resta su quello in cui si trova la finestra dell’app, finché non lo trascini altrove (su Hyprland, Sway e KDE resta sul monitor principale). Per mostrarlo o nasconderlo: Impostazioni (Ctrl+virgola o Command-virgola su Mac), **Mostra il robot**.

Il riquadro del robot indica quando la tua Machine si sta riavviando o non risponde per tre tentativi di seguito. La notifica scompare appena la Machine risponde.

## Registra una riunione

Su Linux, l’app può registrare una chiamata senza far partecipare un bot: registra il microfono e l’audio riprodotto dal computer su un’unica traccia.

Quando è in corso una riunione di Zoom, Meet o Teams presente nel calendario, il robot chiede se vuoi registrarla. Se il robot non è attivo, lo fa una notifica. La registrazione non parte finché non scegli **Registra**. Non vengono proposte le riunioni i cui appunti arrivano già da Zoom, Meet o Teams; **Registra una riunione** nel menu del robot registra qualsiasi chiamata.

Durante la registrazione, il robot mostra un punto rosso e il tempo trascorso. Fai clic per mettere in pausa o interrompere. La registrazione si interrompe automaticamente quando finisce la chiamata o dopo 2 ore. Avvisa le altre persone della riunione che stai registrando.

La tua Machine riceve l’audio in clip di 30 secondi, conserva solo il testo e crea gli appunti e le attività come per una registrazione dal tuo [orologio](wear-os.md). Se non c’è connessione, le clip restano sul tuo computer, dove solo tu puoi leggerle, e vengono inviate in seguito. La registrazione viene inviata solo alla Machine a cui avevi effettuato l’accesso quando l’hai fatta.

Le notifiche dell’app seguono la colonna **Computer** in **Impostazioni**, **Notifiche** della dashboard. Vedi [Notifiche](notifications.md).
