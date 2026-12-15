---
title: L’app desktop
area: getting-started
summary: The Machine su Windows, Mac e Linux: la tua dashboard in una finestra dedicata e un robot in un angolo dello schermo.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: f50c30793d8fa77c
---
L’app desktop apre la tua dashboard in una finestra dedicata. Un piccolo robot compare in un angolo dello schermo: fai clic per aggiungere un’attività, chiedere informazioni sui tuoi messaggi o vedere cosa c’è per te. È un prototipo.

## Scarica l’app

Ogni link porta sempre alla versione più recente:

- Windows 10 o 11, 64 bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac con macOS 14 o versione successiva: [Mac App Store](https://apps.apple.com/app/id6829875215). Per macOS 13 o se non usi lo store: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bit: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), il pacchetto [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) per Ubuntu e Debian oppure il [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) per Arch e Omarchy

Li trovi anche nella tua dashboard. Su un computer, **Impostazioni** > **App** mostra tutte e tre le opzioni e indica **Questo computer** per quella che stai usando; su Mac, il link apre il Mac App Store. L’attività **Sfrutta al meglio The Machine** include **Scarica l’app desktop**, che scarica la versione adatta al tuo computer o apre le istruzioni per Linux qui sotto. Scompare quando accedi all’app con la tua Machine. Non compare sul telefono né nell’app desktop.

## Windows

Apri il programma di installazione. Si installa solo per te, senza bisogno dei privilegi di amministratore, ed è firmato da Salesflare. Se il computer non ha mai usato WebView2, la sua installazione richiede qualche secondo in più; poi l’app si avvia subito. L’app si aggiorna automaticamente (vedi Aggiornamenti qui sotto).

## Mac

Scaricala dal Mac App Store, se hai macOS 14 o versione successiva e un Mac con chip Apple o Intel. Lo store la mantiene aggiornata.

Il file zip contiene la stessa app per macOS 13 o versione successiva. Estrailo, sposta The Machine in Applicazioni e aprila da lì. macOS ti chiede una volta se vuoi aprire un’app scaricata da Internet: scegli **Apri**. L’app è firmata e autenticata da Apple, e si aggiorna automaticamente.

## Linux

- Qualsiasi distribuzione: rendi eseguibile l’AppImage con `chmod +x` e avviala. Se compare un messaggio che indica che manca FUSE, installa `fuse3`.
- Ubuntu 22.04, Debian 12 o versioni successive: `sudo apt install ./the-machine-desktop-amd64.deb`. Include WebKitGTK e gtk-layer-shell.
- Arch e Omarchy: metti il PKGBUILD in una cartella vuota ed esegui `makepkg -si` da lì. Scarica quella versione, la verifica con il checksum nel file e la installa. Su Hyprland, come configurato in Omarchy, il robot rimane sopra le altre finestre senza avere una finestra propria.

L’AppImage si aggiorna automaticamente se si trova in una tua cartella, come ~/Applications. Il pacchetto .deb e quello per Arch si aggiornano con apt e pacman: in Impostazioni, l’app ti avvisa quando è disponibile una versione più recente e mostra **Scarica** per il relativo .deb o PKGBUILD. Un’AppImage estratta in una cartella non si aggiorna automaticamente: usa l’AppImage così com’è.

## Aggiornamenti

Su Windows, su Mac al di fuori dello store e come AppImage, l’app controlla la disponibilità di nuove versioni ogni poche ore e le scarica. Le installa quando non interrompe nulla: quando esci dall’app, subito dopo l’avvio oppure quando nessuna delle sue finestre è stata aperta per mezz’ora. Non installa mai aggiornamenti mentre una sua finestra è aperta.

Per installare un aggiornamento subito, usa l’icona dell’app accanto all’orologio oppure vai nelle sue Impostazioni. Dopo un aggiornamento, l’app te lo segnala nelle Impostazioni.

## Verifica un download

Ogni file include le informazioni sulla provenienza della build di GitHub, che mostrano che è stato creato dal flusso di lavoro di The Machine a partire dal codice di The Machine. Con [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Accedi

Al primo avvio, si apre la finestra di accesso. Per una Machine ospitata o una sulla The Machine Network, si apre il tuo account nel browser e poi l’app si riapre. Per una Machine self-hosted, inserisci il suo indirizzo da un computer sulla tua rete Tailscale. Sul computer su cui è in esecuzione la tua Machine (Linux o macOS), l’app accede automaticamente, senza Tailscale.

Una pagina della tua Machine può portare l’app in primo piano con un link dedicato, `computer.themachine.desktop://open`. Il link apre solo l’app oppure una delle tue attività al suo interno.

Quando **Apri in The Machine** o **Chat** su un’attività in Todoist, Microsoft To Do o Google Tasks si apre nel browser, su un computer dove usi l’app desktop la pagina ti chiede **Aprire questa attività nell’app desktop?**. **Apri** la apre nell’app. Puoi continuare a usare anche la pagina nel browser.

Per usare la dashboard come app di Chrome o Edge, consulta [Installa l’app](phone-app.md).

## Il robot

Il robot scompare quando la finestra dell’app è in primo piano e ricompare quando è in primo piano un’altra finestra, oppure quando riduci a icona o chiudi quella dell’app. Se usi più monitor, resta su quello in cui si trova la finestra dell’app finché non lo trascini altrove (su Hyprland, Sway e KDE, resta sul monitor principale). Per attivarlo o disattivarlo, vai in Impostazioni (Ctrl+virgola o Comando+virgola su Mac) e scegli **Mostra il robot**.

Il riquadro del robot segnala se la tua Machine si sta riavviando o non risponde per tre tentativi consecutivi. L’avviso scompare appena la tua Machine risponde.

## Registra una riunione

Su Linux, l’app può registrare una chiamata senza che vi partecipi un bot: registra il microfono e l’audio riprodotto dal computer su un’unica traccia.

Quando è in corso una riunione Zoom, Meet o Teams presente nel calendario, il robot ti chiede se vuoi registrarla (se il robot è disattivato, ricevi una notifica). La registrazione non inizia mai finché non scegli **Registra**. Le riunioni per cui Zoom, Meet o Teams forniscono già le note non vengono proposte; **Registra una riunione** nel menu del robot avvia la registrazione di qualsiasi chiamata.

Durante la registrazione, il robot mostra un punto rosso e il tempo trascorso. Fai clic per mettere in pausa o interrompere la registrazione. Si interrompe automaticamente al termine della chiamata o dopo 2 ore. Avvisa le altre persone della riunione che stai registrando.

La tua Machine riceve l’audio in clip di 30 secondi, conserva solo il testo e crea note e attività come per una registrazione dal tuo [orologio](wear-os.md). Se non c’è connessione, le clip restano sul tuo computer, dove solo tu puoi leggerle, e vengono inviate in seguito. Una registrazione viene inviata solo alla Machine a cui avevi effettuato l’accesso quando l’hai fatta.

Le notifiche dell’app seguono la colonna **Computer** in **Impostazioni** > **Notifiche** della dashboard. Consulta [Notifiche](notifications.md).
