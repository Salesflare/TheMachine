---
title: L’app desktop
area: getting-started
summary: The Machine su Windows, Mac e Linux: la tua dashboard in una finestra tutta sua e un robot in un angolo dello schermo.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 6489e4a1534c66fc
---
L’app desktop apre la tua dashboard in una finestra tutta sua. In un angolo dello schermo c’è un piccolo robot: cliccaci per aggiungere un’attività, chiedere informazioni sui tuoi messaggi o vedere cosa c’è per te. È un prototipo.

## Scarica l’app

Ogni link porta sempre alla versione più recente:

- Windows 10 o 11, 64 bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac con macOS 14 o versioni successive: [Mac App Store](https://apps.apple.com/app/id6829875215). Per macOS 13 o se non hai accesso allo store: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bit: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), il file [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) per Ubuntu e Debian oppure il [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) per Arch e Omarchy

Trovi i link anche nella tua dashboard. Su un computer, in **Impostazioni**, **App** sono elencate tutte e tre le versioni; quella del computer che stai usando è contrassegnata da **Questo computer**. Su Mac, il link apre il Mac App Store. Nell’attività **Sfrutta al meglio The Machine** trovi **Scarica l’app desktop**: scarica la versione per il tuo computer oppure apre le istruzioni per Linux qui sotto. L’attività scompare quando accedi alla tua Machine dall’app. Queste opzioni non sono visibili sul telefono né nell’app desktop.

## Windows

Apri il programma di installazione. Si installa solo per te, senza bisogno di privilegi di amministratore, ed è firmato da Salesflare. Se sul computer non è mai stato usato WebView2, la sua installazione richiede qualche secondo in più. L’app si avvia subito dopo. Si aggiorna automaticamente (vedi Aggiornamenti qui sotto).

## Mac

Scarica l’app dal Mac App Store, su macOS 14 o versioni successive, con Apple silicon o Intel. Lo store mantiene l’app aggiornata.

Il file zip contiene la stessa app per macOS 13 o versioni successive. Estrai i file, sposta The Machine in Applicazioni e aprila da lì. macOS ti chiede una volta se vuoi aprire un’app scaricata da internet: scegli **Apri**. L’app è firmata e autenticata da Apple e si aggiorna automaticamente.

## Linux

- Qualsiasi distribuzione: rendi eseguibile l’AppImage con `chmod +x` e avviala. Se segnala che manca FUSE, installa `fuse3`.
- Ubuntu 22.04, Debian 12 o versioni successive: `sudo apt install ./the-machine-desktop-amd64.deb`. Include WebKitGTK e gtk-layer-shell.
- Arch e Omarchy: metti il PKGBUILD in una cartella vuota ed esegui `makepkg -si` da lì. Scarica quella versione, la verifica con il checksum nel file e la installa. Su Hyprland, come configurato da Omarchy, il robot resta sopra le altre finestre senza avere una finestra propria.

L’AppImage e il file .deb sono firmati. L’AppImage si aggiorna automaticamente se si trova in una tua cartella, per esempio ~/Applications. Il file .deb e il pacchetto Arch si aggiornano con apt e pacman: nel menu del robot compare **Aggiornamento pronto…** quando è disponibile una nuova versione; in **Impostazioni** trovi **Scarica** per il file .deb o il PKGBUILD. Un’AppImage estratta in una cartella non si aggiorna automaticamente: usala così com’è.

## Aggiornamenti

Su Windows, su Mac al di fuori dello store e con AppImage, l’app controlla ogni poche ore se è disponibile una nuova versione e la scarica. La installa quando non interrompe nulla: quando chiudi l’app, subito dopo l’avvio oppure quando nessuna delle sue finestre è stata aperta per mezz’ora. Non installa mai aggiornamenti mentre una sua finestra è aperta.

Per installarla subito, usa l’icona dell’app accanto all’orologio oppure apri **Impostazioni**. Dopo un aggiornamento, l’app te lo segnala nelle **Impostazioni**.

## Verifica un download

Ogni file include la provenienza della build di GitHub, che mostra che è stato creato dal workflow di The Machine a partire dal suo codice. Con [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

Anche l’AppImage e il file .deb per Linux hanno una firma accanto al file, con lo stesso nome e `.sig`. La firma usa la chiave con cui vengono verificati gli aggiornamenti dell’app. Nella [README dell’app desktop](https://github.com/Salesflare/TheMachine/blob/main/desktop/README.md#releases) trovi le istruzioni per verificarla con minisign.

## Accedi

Al primo avvio, si apre la finestra di accesso. Se usi una Machine ospitata o una Machine su The Machine Network, si apre il tuo account nel browser e poi l’app ti riporta indietro. Per una Machine self-hosted serve il suo indirizzo, da un computer collegato alla tua rete Tailscale. Sul computer che ospita la tua Machine (Linux o macOS), l’app accede automaticamente, senza Tailscale.

Una pagina della tua Machine può portare l’app in primo piano con un link dedicato, `computer.themachine.desktop://open`. Il link apre solo l’app oppure una delle tue attività al suo interno.

Se **Apri in The Machine** o **Chat** su un’attività in Todoist, Microsoft To Do o Google Tasks si apre nel browser su un computer in cui usi l’app desktop, la pagina ti chiede **Aprire questa attività nell’app desktop?**. **Apri** la apre nell’app. Puoi continuare a usare anche la pagina del browser.

Il link **Apri in The Machine** nel testo di una copia da TickTick funziona allo stesso modo.

Per usare la dashboard come app di Chrome o Edge, consulta [Installa l’app](phone-app.md).

## Il robot

Il robot scompare quando la finestra dell’app è in primo piano e ricompare quando lo è un’altra finestra, oppure quando riduci a icona o chiudi l’app. Se hai più monitor, si posiziona su quello in cui si trova la finestra dell’app, finché non lo trascini altrove (su Hyprland, Sway e KDE, si posiziona sul monitor principale). Per attivarlo o disattivarlo: **Impostazioni** (Ctrl+virgola o Command-virgola su Mac), **Mostra il robot**.

Nel riquadro del robot compare un messaggio se la tua Machine si sta riavviando o non risponde per tre tentativi di seguito. Il messaggio scompare appena risponde.

## Registra una riunione

L’app può registrare una chiamata senza far partecipare alcun bot: registra insieme il microfono e l’audio riprodotto dal computer, su un’unica traccia. Puoi farlo su Linux e su Windows (64 bit) e Mac, se la tua Machine ha attivato questa funzione.

Per registrare una chiamata, fai clic destro sul robot (oppure apri il suo riquadro e fai clic sui tre puntini), poi scegli **Registra una riunione**. Su Windows trovi **Registra una riunione** anche nell’icona dell’app accanto all’orologio; su Mac, nell’icona nella barra dei menu.

Quando è in corso una riunione di Zoom, Meet o Teams presente nel tuo calendario, il robot ti chiede se vuoi registrarla (se il robot è disattivato, ricevi una notifica). La registrazione non inizia mai senza che tu scelga **Registra**. Non vengono proposte le riunioni per cui Zoom, Meet o Teams forniscono già le note. Viene invece proposta una riunione Zoom ospitata da un’altra persona, perché Zoom ti fornisce le note solo delle riunioni che organizzi tu.

Durante la registrazione, il robot mostra un punto rosso e la durata. Fai clic per mettere in pausa o interrompere la registrazione. Si interrompe automaticamente quando termina la chiamata o dopo 2 ore. Avvisa le altre persone della riunione che stai registrando.

La tua Machine riceve l’audio in clip di 30 secondi, conserva solo il testo e crea note e attività come per una registrazione dal tuo [orologio](wear-os.md). Se non c’è connessione, le clip restano sul tuo computer, dove solo tu puoi leggerle, e vengono inviate più tardi. La registrazione viene inviata solo alla Machine a cui avevi effettuato l’accesso quando l’hai fatta.

Le notifiche dell’app seguono la colonna **Computer** in **Impostazioni**, **Notifiche** nella dashboard. Vedi [Notifiche](notifications.md).
