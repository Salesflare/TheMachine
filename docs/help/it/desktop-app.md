---
title: L’app desktop
area: getting-started
summary: The Machine su Windows, Mac e Linux: la tua dashboard in una finestra tutta sua e un robot in un angolo dello schermo.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: e3cbd7fcb2423cc4
---
L’app desktop apre la tua dashboard in una finestra tutta sua. Un piccolo robot compare in un angolo dello schermo: cliccaci per aggiungere un’attività, chiedere informazioni sui tuoi messaggi o vedere cosa c’è per te. È un prototipo.

## Scarica l’app

Ogni link rimanda sempre alla versione più recente:

- Windows 10 o 11, 64 bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac con macOS 14 o versione successiva: [Mac App Store](https://apps.apple.com/app/id6829875215). Per macOS 13, o se non usi lo store: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bit: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), il [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) per Ubuntu e Debian oppure il [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) per Arch e Omarchy

Li trovi anche nella tua dashboard. Su un computer, in **Impostazioni** > **App** trovi tutti e tre i download. Sul tuo computer compare **Questo computer**; su Mac, il link apre il Mac App Store. Nell’attività **Sfrutta al meglio The Machine** trovi **Scarica l’app desktop**: scarica la versione per il tuo computer o apre le istruzioni per Linux qui sotto. L’attività scompare quando accedi alla tua Machine dall’app. Queste opzioni non compaiono sul telefono né nell’app desktop.

## Windows

Apri il programma di installazione. Si installa solo per te, senza bisogno dei privilegi di amministratore, ed è firmato da Salesflare. Se sul computer non hai mai usato WebView2, la preparazione richiede qualche secondo in più. Al termine, l’app si avvia subito. L’app si aggiorna automaticamente (vedi **Aggiornamenti** qui sotto).

## Mac

Scarica l’app dal Mac App Store. È disponibile su macOS 14 o versione successiva, con Apple silicon o Intel. Lo store la mantiene aggiornata.

Il file zip contiene la stessa app per macOS 13 o versione successiva. Estrailo, sposta The Machine nella cartella Applicazioni e aprila da lì. macOS ti chiede una volta se vuoi aprire un’app scaricata da Internet: scegli Apri. L’app è firmata e autenticata da Apple e si aggiorna automaticamente.

## Linux

- Qualsiasi distribuzione: rendi eseguibile l’AppImage con `chmod +x` e avviala. Se compare un messaggio che segnala l’assenza di FUSE, installa `fuse3`.
- Ubuntu 22.04, Debian 12 o versioni successive: `sudo apt install ./the-machine-desktop-amd64.deb`. Include WebKitGTK e gtk-layer-shell.
- Arch e Omarchy: salva il PKGBUILD in una cartella vuota ed esegui `makepkg -si` al suo interno. Scarica quella versione, la verifica con il checksum contenuto nel file e la installa. Su Hyprland, come in Omarchy, il robot resta sopra le altre finestre senza avere una finestra propria.

L’AppImage e il .deb sono firmati. L’AppImage si aggiorna automaticamente se si trova in una tua cartella, per esempio ~/Applications. Il .deb e il pacchetto Arch vengono gestiti da apt e pacman: quando è disponibile una nuova versione, il menu del robot mostra «Aggiornamento pronto…» e in Impostazioni trovi **Scarica** per il .deb o il PKGBUILD. Un’AppImage estratta in una cartella non si aggiorna automaticamente: usala così com’è.

## Aggiornamenti

Su Windows, su Mac al di fuori dello store e con l’AppImage, l’app controlla ogni poche ore se c’è una nuova versione e la scarica. La installa quando non interrompe nulla: quando chiudi l’app, subito dopo l’avvio oppure quando nessuna delle sue finestre è rimasta aperta per mezz’ora. Non installa mai aggiornamenti mentre una sua finestra è aperta.

Per installarla subito, usa l’icona dell’app accanto all’orologio o vai in Impostazioni. Dopo un aggiornamento, lo trovi indicato nelle Impostazioni.

## Verifica un download

Ogni file include le attestazioni di provenienza della build di GitHub, che mostrano che è stato creato dal workflow di The Machine partendo dal codice di The Machine. Con [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

Anche l’AppImage e il .deb per Linux hanno una firma accanto al file, con lo stesso nome seguito da `.sig`. La firma usa la chiave con cui vengono verificati gli aggiornamenti dell’app. Per sapere come verificarla con minisign, consulta il [README dell’app desktop](https://github.com/Salesflare/TheMachine/blob/main/desktop/README.md#releases).

## Accedi

Al primo avvio, si apre la finestra di accesso. Se usi una Machine ospitata o una Machine su The Machine Network, l’app apre il tuo account nel browser e poi torna all’app. Per una Machine self-hosted, inserisci il suo indirizzo da un computer collegato alla tua rete Tailscale. Sul computer Linux o macOS che ospita la tua Machine, l’app accede automaticamente, senza Tailscale.

Una pagina della tua Machine può portare l’app in primo piano con un link dedicato, `computer.themachine.desktop://open`. Il link apre solo l’app o una delle tue attività al suo interno.

Quando **Apri in The Machine** o **Chat** su un’attività in Todoist, Microsoft To Do o Google Tasks si apre nel browser su un computer dove usi l’app desktop, la pagina chiede **Aprire questa attività nell’app desktop?**. **Apri** la apre nell’app. Puoi continuare a usare anche la pagina del browser.

Il link **Apri in The Machine** nel testo di una copia di TickTick funziona allo stesso modo.

Per usare la dashboard come app di Chrome o Edge, consulta [Installa l’app](phone-app.md).

## Il robot

Il robot scompare quando la finestra dell’app è in primo piano e ricompare quando passi a un’altra finestra, oppure quando riduci a icona o chiudi quella dell’app. Se usi più monitor, compare su quello dove si trova la finestra dell’app, finché non lo trascini altrove. Su Hyprland, Sway e KDE compare sul monitor principale. Per attivarlo o disattivarlo, vai in **Impostazioni** (Ctrl+virgola o Command-virgola su Mac) e scegli **Mostra il robot**.

Nel riquadro del robot compare un messaggio quando la tua Machine si sta riavviando o non risponde per tre tentativi consecutivi. Il messaggio scompare appena la Machine risponde.

## Registra una riunione

Su Linux, l’app può registrare una chiamata senza far partecipare alcun bot: registra insieme il microfono e l’audio riprodotto dal computer, su un’unica traccia.

Quando è in corso una riunione Zoom, Meet o Teams presente nel calendario, il robot chiede se vuoi registrarla. Se il robot non è attivo, te lo chiede una notifica. La registrazione non parte mai finché non scegli Registra. Le riunioni di cui Zoom, Meet o Teams forniscono già gli appunti non vengono proposte. **Registra una riunione** nel menu del robot avvia la registrazione di qualsiasi chiamata.

Durante la registrazione, sul robot compare un punto rosso con la durata. Cliccaci per mettere in pausa o interrompere la registrazione. Si interrompe automaticamente quando finisce la chiamata o dopo 2 ore. Informa le persone presenti alla riunione che stai registrando.

La tua Machine riceve l’audio in clip da 30 secondi, conserva solo il testo e crea appunti e attività come per una registrazione dal tuo [orologio](wear-os.md). Se non c’è connessione, le clip restano sul tuo computer, dove solo tu puoi leggerle, e vengono inviate quando la connessione torna. La registrazione viene inviata solo alla Machine a cui avevi effettuato l’accesso quando l’hai fatta.

Le notifiche dell’app seguono la colonna **Computer** in **Impostazioni** > **Notifiche** nella dashboard. Consulta [Notifiche](notifications.md).
