---
title: L’app desktop
area: getting-started
summary: The Machine su Windows, Mac e Linux: la tua dashboard in una finestra tutta sua e un robot in un angolo dello schermo.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: f4bcddceb220a592
---
L’app desktop apre la tua dashboard in una finestra tutta sua. Un piccolo robot sta in un angolo dello schermo: fai clic per aggiungere un’attività, chiedere informazioni sui messaggi o vedere cosa c’è per te. È un prototipo.

## Scaricala

Ogni link porta sempre alla versione più recente:

- Windows 10 o 11, 64 bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac con macOS 14 o versioni successive: [Mac App Store](https://apps.apple.com/app/id6829875215). Per macOS 13 o se non hai accesso allo store: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bit: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) per Ubuntu e Debian oppure [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) per Arch e Omarchy

Li trovi anche nella tua dashboard. Su un computer, in **Impostazioni**, **App** trovi tutte e tre le versioni; sulla tua vedrai **Questo computer**. Su Mac, il link apre il Mac App Store. L’attività **Sfrutta al meglio The Machine** include **Scarica l’app desktop**: scarica la versione per il tuo computer oppure apre le istruzioni per Linux qui sotto. L’attività scompare quando l’app ha effettuato l’accesso alla tua Machine. Queste opzioni non sono disponibili su telefono né nell’app desktop.

## Windows

Apri il programma di installazione. Si installa solo per te, senza richiedere i permessi di amministratore, ed è firmato da Salesflare. Se sul computer non è mai stato usato WebView2, occorrono alcuni secondi in più per installarlo. Subito dopo, l’app si avvia. L’app si aggiorna automaticamente (vedi Aggiornamenti qui sotto).

## Mac

Scaricala dal Mac App Store. È disponibile su macOS 14 o versioni successive, sia con Apple silicon che con Intel. Lo store la mantiene aggiornata.

Il file zip contiene la stessa app per macOS 13 o versioni successive. Estrailo, sposta The Machine in Applicazioni e aprila da lì. macOS ti chiede una volta se vuoi aprire un’app scaricata da internet: scegli **Apri**. L’app è firmata e autenticata da Apple, e si aggiorna automaticamente.

## Linux

- Qualsiasi distribuzione: rendi eseguibile l’AppImage con `chmod +x` e avviala. Se segnala che manca FUSE, installa `fuse3`.
- Ubuntu 22.04, Debian 12 o versioni successive: `sudo apt install ./the-machine-desktop-amd64.deb`. Include WebKitGTK e gtk-layer-shell.
- Arch e Omarchy: metti il PKGBUILD in una cartella vuota ed esegui `makepkg -si` lì. Scarica quella versione, la verifica con il checksum nel file e la installa. Su Hyprland, come in Omarchy, il robot resta sopra le altre finestre senza avere una finestra propria.

L’AppImage e il .deb sono firmati. L’AppImage si aggiorna automaticamente se si trova in una tua cartella, per esempio ~/Applications. Il .deb e il pacchetto Arch vengono gestiti rispettivamente da apt e pacman: quando esce una nuova versione, nel menu del robot compare **Aggiornamento pronto…**; in Impostazioni trovi **Scarica** per il .deb o il PKGBUILD. Un’AppImage estratta in una cartella non si aggiorna automaticamente: usa l’AppImage così com’è.

## Aggiornamenti

Su Windows, su Mac al di fuori dello store e con AppImage, l’app cerca una nuova versione ogni poche ore e la scarica. La installa quando non interrompe nulla: quando chiudi l’app, subito dopo l’avvio o quando nessuna delle sue finestre è stata aperta per mezz’ora. Non la installa mai mentre una finestra è aperta o mentre registra una riunione. In questi casi, aspetta che la registrazione sia terminata.

Per installarla subito, usa l’icona dell’app accanto all’orologio oppure vai nelle sue Impostazioni. Dopo l’aggiornamento, le Impostazioni te lo segnalano.

## Verifica un download

Ogni file include la provenienza della build di GitHub, che mostra che è stato creato dal workflow di The Machine a partire dal suo codice. Con [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

Anche accanto all’AppImage Linux e al .deb trovi una firma (con lo stesso nome del file e `.sig`), creata con la chiave usata per verificare gli aggiornamenti dell’app. Le istruzioni per verificarla con minisign sono nel [README dell’app desktop](https://github.com/Salesflare/TheMachine/blob/main/desktop/README.md#releases).

## Accedi

Al primo avvio, si apre la finestra di accesso. Per una Machine ospitata o una su The Machine Network, si apre il tuo account nel browser e poi si torna all’app. Per una Machine self-hosted serve il suo indirizzo, da un computer sulla tua rete Tailscale. Sul computer che ospita la tua Machine (Linux o macOS), l’app accede automaticamente, senza Tailscale.

Una pagina della tua Machine può portare l’app in primo piano tramite un link dedicato, `computer.themachine.desktop://open`. Il link apre solo l’app, una delle tue attività o un accesso che stavi configurando.

Se, su un computer dove usi l’app desktop, **Open in The Machine** o **Chat** su un’attività in Todoist, Microsoft To Do o Google Tasks si apre nel browser, la pagina ti chiede **Aprire questa attività nell’app desktop?**. **Apri** la apre nell’app. Puoi continuare a usare anche la pagina del browser.

Anche il link **Open in The Machine** nel testo di una copia di TickTick funziona allo stesso modo.

Per usare la dashboard come app di Chrome o Edge, vedi [Installa l’app](phone-app.md).

## Il robot

Il robot scompare quando la finestra dell’app è in primo piano e ricompare quando è in primo piano un’altra finestra, oppure quando riduci a icona o chiudi l’app. Se hai più monitor, resta su quello in cui si trova la finestra dell’app finché non lo trascini altrove (su Hyprland, Sway e KDE resta sul monitor principale). Per attivarlo o disattivarlo: Impostazioni (Ctrl+virgola o Command-virgola su Mac), **Mostra il robot**.

Nel riquadro del robot compare un messaggio se la tua Machine si sta riavviando o non risponde per tre tentativi consecutivi. Il messaggio scompare appena la Machine risponde.

Quando l’attività che hai richiesto è pronta, il robot può alzare la mano invece di mostrarti una notifica. È una funzione in fase di test: vedi [Notifiche](notifications.md#the-robot-raises-its-hand).

## Screenshot per creare un’attività

Scegli **Screenshot in The Machine** dal menu dell’app: fai clic sull’icona accanto all’orologio su Windows o nella barra dei menu su Mac. Su tutti i sistemi, trovi l’opzione anche nel menu del robot (fai clic destro sul robot). Seleziona un’area o una finestra: si apre **Nuova attività** con l’immagine. Premi Esc per annullare: non viene acquisito nulla. L’attività non viene aggiunta finché non la aggiungi tu.

Oppure premi Ctrl+Shift+9 (Command-Shift-9 su Mac) in qualsiasi programma. Puoi disattivare questi tasti in **Impostazioni**. Su Linux con Wayland sono disattivati per impostazione predefinita: attivali in **Impostazioni** e il desktop ti chiederà prima il permesso. Se un altro programma usa gli stessi tasti, continuerà ad averli assegnati.

Su Mac, macOS ti chiede una volta se The Machine può registrare lo schermo. Se hai negato il permesso, attivalo in Impostazioni di Sistema, Privacy e sicurezza, Registrazione schermo e audio di sistema. Con l’app del Mac App Store puoi selezionare una finestra o uno schermo e macOS non ti chiede il permesso. Windows non lo chiede. Su Linux, il desktop potrebbe chiederti il permesso; alcuni desktop non supportano l’acquisizione e quindi l’opzione non compare nel menu.

## Registra una riunione

L’app può registrare una chiamata senza che un bot vi partecipi: registra insieme il microfono e l’audio riprodotto dal computer, su un’unica traccia. La registrazione è disponibile su Linux e sui computer Windows (64 bit) e Mac in cui è attiva sulla tua Machine.

Per registrare una chiamata, fai clic destro sul robot (oppure apri il suo riquadro e fai clic sui tre puntini), poi scegli **Registra una riunione**. Su Windows, trovi **Registra una riunione** anche nell’icona dell’app accanto all’orologio; su Mac, nell’icona nella barra dei menu.

Quando è in corso una riunione Zoom, Meet o Teams presente nel tuo calendario, il robot ti chiede se vuoi registrarla (se non usi il robot, ricevi una notifica). La registrazione non parte mai finché non scegli **Registra**. Le riunioni di cui Zoom, Meet o Teams forniscono già le note non vengono proposte. Viene invece proposta una riunione Zoom organizzata da un’altra persona, perché Zoom fornisce solo le note delle tue riunioni.

Durante la registrazione, il robot mostra un punto rosso e la durata. Fai clic per mettere in pausa o interrompere la registrazione. Si interrompe automaticamente quando termina la chiamata o dopo 2 ore. Informa le altre persone presenti che stai registrando.

La tua Machine riceve l’audio in clip di 30 secondi, conserva solo il testo e crea note e attività come per una registrazione dal tuo [orologio](wear-os.md). Se non c’è connessione, le clip restano sul tuo computer, dove solo tu puoi leggerle, e vengono inviate in seguito. Una registrazione viene inviata solo alla Machine a cui avevi effettuato l’accesso quando l’hai fatta.

Le notifiche dell’app seguono la colonna **Computer** in **Impostazioni**, **Notifiche** nella dashboard. Vedi [Notifiche](notifications.md).
