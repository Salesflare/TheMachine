---
title: L’app desktop
area: getting-started
summary: The Machine su Windows, Mac e Linux: la tua dashboard in una finestra dedicata e un robot in un angolo dello schermo.
code: desktop/README.md, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: f1f496364c90373d
---
L’app desktop apre la tua dashboard in una finestra dedicata. Un piccolo robot compare in un angolo dello schermo: fai clic per aggiungere un’attività, chiedere informazioni sui tuoi messaggi o vedere cosa c’è per te. È un prototipo.

## Scaricala

Ogni link porta sempre alla versione più recente:

- Windows 10 o 11, 64 bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac con macOS 14 o versione successiva: [Mac App Store](https://apps.apple.com/app/id6829875215). Per macOS 13 o se non usi lo store: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bit: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) per Ubuntu e Debian oppure [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) per Arch e Omarchy

Li trovi anche nella tua dashboard. Su un computer, in **Impostazioni** > **App** trovi tutte e tre le versioni. Quella per **Questo computer** è quella giusta per te; su Mac apre il Mac App Store. L’attività **Sfrutta al meglio The Machine** include **Scarica l’app desktop**: scarica la versione per il tuo computer oppure apre le istruzioni per Linux qui sotto. L’attività scompare quando accedi alla tua Machine dall’app. Queste opzioni non sono visibili sul telefono né nell’app desktop.

## Windows

Apri il programma di installazione. Si installa solo per te, senza bisogno di un amministratore, ed è firmato da Salesflare. Se sul computer non è mai stato usato WebView2, serviranno alcuni secondi in più per installarlo. Subito dopo, l’app si avvia. L’app si aggiorna da sola. Vedi la sezione Aggiornamenti qui sotto.

## Mac

Scaricala dal Mac App Store. È compatibile con macOS 14 o versioni successive, su Apple silicon o Intel. Lo store la mantiene aggiornata.

Il file zip contiene la stessa app per macOS 13 o versioni successive. Estraila, sposta The Machine in Applicazioni e aprila da lì. macOS ti chiede una volta se vuoi aprire un’app scaricata da internet: scegli Apri. L’app è firmata e autenticata da Apple e si aggiorna da sola.

## Linux

- Qualsiasi distribuzione: rendi eseguibile l’AppImage con `chmod +x` e avviala. Se compare un messaggio che indica che manca FUSE, installa `fuse3`.
- Ubuntu 22.04, Debian 12 o versioni successive: `sudo apt install ./the-machine-desktop-amd64.deb`. Include WebKitGTK e gtk-layer-shell.
- Arch e Omarchy: metti il PKGBUILD in una cartella vuota ed esegui `makepkg -si` da lì. Scarica quella versione, la verifica con il checksum contenuto nel file e la installa. Su Hyprland, come configurato da Omarchy, il robot resta sopra le altre finestre senza avere una finestra propria.

L’AppImage si aggiorna da sola se si trova in una tua cartella, come ~/Applications. Il pacchetto .deb e quello per Arch si aggiornano con apt e pacman: in Impostazioni trovi una notifica quando è disponibile una versione più recente, con l’opzione Download per il file .deb o PKGBUILD. Un’AppImage estratta in una cartella non si aggiorna da sola: usa direttamente il file AppImage.

## Aggiornamenti

Su Windows, su Mac al di fuori dello store e come AppImage, l’app controlla ogni poche ore se è disponibile una nuova versione e la scarica. La installa quando non interferisce con nulla: quando chiudi l’app, subito dopo l’avvio oppure quando nessuna delle sue finestre è stata aperta per mezz’ora. Non la installa mai mentre è aperta una sua finestra.

Per installarla subito, usa l’icona dell’app accanto all’orologio oppure vai nelle sue Impostazioni. Dopo un aggiornamento, te lo segnala nelle Impostazioni.

## Verifica un download

Ogni file include le attestazioni di build di GitHub, che confermano che è stato creato dal workflow di The Machine a partire dal suo codice. Con [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Accedi

La prima volta, si apre una finestra in cui accedere. Se usi una Machine ospitata o una sulla The Machine Network, si apre il tuo account nel browser e poi si torna all’app. Per una Machine ospitata da te, serve il suo indirizzo, da un computer connesso alla tua rete Tailscale.

Una pagina della tua Machine può portare l’app in primo piano con un link apposito, `computer.themachine.desktop://open`. Il link apre solo l’app oppure una delle tue attività.

Se **Apri in The Machine** o **Chat** su un’attività di Todoist, Microsoft To Do o Google Tasks si apre nel browser su un computer in cui usi l’app desktop, la pagina chiede **Aprire questa attività nell’app desktop?**. Seleziona **Apri** per aprirla nell’app. Puoi continuare a usare anche la pagina nel browser.

Per avere la dashboard come app di Chrome o Edge, consulta [Installa l’app](phone-app.md).

## Il robot

Il robot scompare quando la finestra dell’app è in primo piano e ricompare quando lo è un’altra finestra, oppure quando riduci a icona o chiudi quella dell’app. Se hai più monitor, compare su quello in cui si trova la finestra dell’app, finché non lo trascini altrove. Con Hyprland, Sway e KDE, compare sul monitor principale. Per mostrarlo o nasconderlo, vai in Impostazioni (Ctrl+virgola o Command-virgola su Mac) e seleziona Mostra il robot.

Le notifiche dell’app seguono la colonna **Computer** in **Impostazioni** > **Notifiche** della dashboard. Consulta [Notifiche](notifications.md).
