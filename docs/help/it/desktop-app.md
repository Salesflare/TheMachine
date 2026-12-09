---
title: L’app desktop
area: getting-started
summary: The Machine su Windows, Mac e Linux: la tua dashboard in una finestra dedicata e un robot in un angolo dello schermo.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 3ee2f50cee6b5d7c
---
L’app desktop apre la tua dashboard in una finestra dedicata. In un angolo dello schermo c’è un piccolo robot: cliccaci per aggiungere un’attività, fare domande sui tuoi messaggi o vedere cosa c’è per te. È un prototipo.

## Scaricala

Ogni link porta sempre alla versione più recente:

- Windows 10 o 11, 64 bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac con macOS 14 o versioni successive: il [Mac App Store](https://apps.apple.com/app/id6829875215). Per macOS 13 o se non usi lo store: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bit: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), il [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) per Ubuntu e Debian oppure il [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) per Arch e Omarchy

Li trovi anche nella tua dashboard. Su un computer, in **Impostazioni** > **App** trovi tutti e tre i download. Sul tuo computer appare **Questo computer**; su Mac, il link apre il Mac App Store. Nell’attività **Sfrutta al meglio The Machine** trovi **Scarica l’app desktop**: scarica la versione per il tuo computer o apre le istruzioni per Linux qui sotto. L’attività scompare dopo aver effettuato l’accesso all’app con la tua Machine. Queste opzioni non sono disponibili su un telefono o nell’app desktop.

## Windows

Apri il programma di installazione. Si installa solo per te, senza bisogno di un amministratore, ed è firmato da Salesflare. Se sul computer non è mai stato usato WebView2, l’installazione richiede qualche secondo in più. Al termine, l’app si avvia subito. L’app si aggiorna da sola (vedi Aggiornamenti qui sotto).

## Mac

Scaricala dal Mac App Store su macOS 14 o versioni successive, con Apple silicon o Intel. Lo store la mantiene aggiornata.

Il file zip contiene la stessa app per macOS 13 o versioni successive. Estrai i file, sposta The Machine in Applicazioni e aprila da lì. macOS chiede una volta se vuoi aprire un’app scaricata da internet: scegli Apri. L’app è firmata e autenticata da Apple e si aggiorna da sola.

## Linux

- Qualsiasi distribuzione: rendi eseguibile AppImage con `chmod +x` e avviala. Se compare un messaggio che segnala l’assenza di FUSE, installa `fuse3`.
- Ubuntu 22.04, Debian 12 o versioni successive: `sudo apt install ./the-machine-desktop-amd64.deb`. Include WebKitGTK e gtk-layer-shell.
- Arch e Omarchy: metti il PKGBUILD in una cartella vuota ed esegui `makepkg -si` da lì. Scarica quella versione, la verifica con il checksum nel file e la installa. Su Hyprland, come configurato in Omarchy, il robot resta sopra le altre finestre senza avere una finestra propria.

AppImage si aggiorna da sola se si trova in una tua cartella, per esempio ~/Applications. Il pacchetto .deb e quello per Arch si aggiornano con apt e pacman: in Impostazioni trovi un avviso quando è disponibile una nuova versione, con l’opzione Download per il file .deb o PKGBUILD. Un file AppImage estratto in una cartella non si aggiorna da solo: usa AppImage così com’è.

## Aggiornamenti

Su Windows, su Mac se l’app non viene dal Mac App Store e con AppImage, l’app controlla ogni poche ore se è disponibile una nuova versione e la scarica. La installa quando non interrompe nulla: quando chiudi l’app, subito dopo l’avvio oppure dopo che nessuna delle sue finestre è stata aperta per mezz’ora. Non installa mai aggiornamenti mentre una sua finestra è aperta.

Per installare subito un aggiornamento, usa l’icona dell’app accanto all’orologio oppure apri le sue Impostazioni. Dopo un aggiornamento, le Impostazioni ti informano.

## Verifica un download

Ogni file include la provenienza della build di GitHub, che mostra che è stato creato dal workflow di The Machine a partire dal suo codice. Con [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Accedi

Al primo avvio, si apre la finestra di accesso. Per una Machine ospitata o una sulla The Machine Network, si apre il tuo account nel browser e poi si torna all’app. Per una Machine ospitata autonomamente serve il suo indirizzo, da un computer connesso alla tua rete Tailscale.

Una pagina della tua Machine può portare l’app in primo piano con un link dedicato, `computer.themachine.desktop://open`. Il link apre solo l’app oppure una delle tue attività.

Quando **Apri in The Machine** o **Chat** su un’attività in Todoist, Microsoft To Do o Google Tasks si apre nel browser, su un computer in cui usi l’app desktop, la pagina chiede **Aprire questa attività nell’app desktop?**. **Apri** la apre nell’app. Puoi continuare a usare anche la pagina del browser.

Per usare la dashboard come app di Chrome o Edge, vedi [Installa l’app](phone-app.md).

## Il robot

Il robot scompare quando la finestra dell’app è in primo piano e riappare quando lo è un’altra finestra o quando riduci a icona o chiudi l’app. Se hai più monitor, resta su quello in cui si trova la finestra dell’app, finché non lo trascini altrove. Su Hyprland, Sway e KDE resta sul monitor principale. Per attivarlo o disattivarlo: Impostazioni (Ctrl+virgola o Comando-virgola su Mac), Mostra il robot.

Il riquadro indica quando la tua Machine si sta riavviando o non risponde per tre tentativi di seguito. Il messaggio scompare appena riceve una risposta.

## Registra una riunione

Su Linux, l’app può registrare una chiamata senza far partecipare un bot: registra insieme il microfono e l’audio riprodotto dal computer, su un’unica traccia.

Quando è in corso una riunione Zoom, Meet o Teams presente nel tuo calendario, il robot ti chiede se vuoi registrarla. Se il robot non è attivo, lo fa una notifica. La registrazione non parte mai finché non scegli Registra. Le riunioni per cui Zoom, Meet o Teams forniscono già le note non vengono proposte. Dal menu del robot, Registra una riunione avvia la registrazione di qualsiasi chiamata.

Durante la registrazione, il robot mostra un punto rosso e il tempo trascorso. Cliccaci per mettere in pausa o fermarla. La registrazione si interrompe da sola quando termina la chiamata o dopo 2 ore. Avvisa le altre persone della riunione che stai registrando.

La tua Machine riceve l’audio in clip di 30 secondi, conserva solo il testo e crea note e attività come per una registrazione dal tuo [orologio](wear-os.md). Se non c’è connessione, le clip restano sul tuo computer, leggibili solo da te, e vengono inviate più tardi. La registrazione viene inviata solo alla Machine a cui avevi effettuato l’accesso quando l’hai fatta.

Le notifiche dell’app seguono la colonna **Computer** in **Impostazioni** > **Notifiche** della dashboard. Vedi [Notifiche](notifications.md).
