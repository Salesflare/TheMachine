---
title: L’app per dispositivi mobili
area: getting-started
summary: The Machine come app su iPhone e Android: notifiche per le tue attività, condivisione con The Machine da qualsiasi app e registrazione delle note delle riunioni su Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 92210b217f0e295b
---
L’app per dispositivi mobili apre la tua dashboard personale, con lo stesso accesso che usi sul web. Scaricala dall’[App Store](https://apps.apple.com/app/id6829875215) per iPhone e iPad o da [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) per Android.

L’attività **Sfrutta al meglio The Machine** in cima alla sezione Attività ti suggerisce di scaricarla. Nel browser del telefono, **Scarica** apre lo store. Se il telefono è impostato per mostrare i siti desktop, compaiono i link a entrambi gli store. Sul computer compare un codice QR da scansionare con il telefono e i link a entrambi gli store.

Da qualsiasi telefono, [themachine.computer/app](https://themachine.computer/app) apre lo store giusto. In **Impostazioni**, **App** trovi entrambi gli store in cima, oppure solo quello del telefono se stai usando un telefono. Sul computer trovi anche l’app desktop per Windows, Mac e Linux: vedi [L’app desktop](desktop-app.md).

## Connetti l’app

Su una Machine ospitata, l’app accede con il tuo account. Su una Machine installata autonomamente, apri **Impostazioni**, **App** da un computer: sotto gli store, **Non sei nel Network?** mostra un codice. Installa l’app e poi scansionalo con la fotocamera del telefono, oppure inserisci nell’app l’indirizzo che trovi sotto il codice. L’app ti chiede conferma prima di connettersi e resta attivo l’accesso della tua Machine.

Su Android, **Esci** in **Impostazioni**, **Account** ti riporta alla schermata di accesso dell’app.

Selezionando **Accedi con** un servizio in **Connessioni** (Shortcut, Notion, Slack, Zoom e altri), si apre la schermata di accesso del telefono. Una volta terminato, torni all’app e la nuova connessione compare automaticamente in **Connessioni**.

Quando l’app non riesce a raggiungere la tua Machine, te lo dice e riprova automaticamente. Su Mac, l’app riapre anche la pagina automaticamente se la finestra torna vuota dopo la sospensione; torna anche il messaggio che stavi scrivendo in una chat. Su Mac o su iPad con tastiera, Cmd+R ricarica la pagina.

## I link aprono l’app

Su una Machine ospitata, se apri dal telefono un link alla tua dashboard, si apre nell’app. Per esempio, **Apri in The Machine** o **Chat** su un’attività in Todoist, Microsoft To Do o Google Tasks. Si apre l’attività o la relativa chat.

Anche il link **Apri in The Machine** nel testo copiato da TickTick apre l’attività nell’app.

Gli altri link alla tua dashboard, i link alla Machine di qualcun altro e tutti i link aperti senza l’app continuano ad aprirsi nel browser. I link di una Machine installata autonomamente continuano ad aprirsi nel browser: un’app può gestire solo gli indirizzi per cui è stata creata.

## Notifiche

La prima volta che si apre, l’app ti chiede di consentire le notifiche. Tocca una notifica per aprire il contenuto: un’attività compare nell’elenco, evidenziata; il riepilogo del mattino apre oggi nel **Calendario**; il riepilogo del team apre Attività; una domanda di Fleet apre la relativa attività. Il testo delle attività non passa mai da Apple, Google o dal servizio di The Machine: viene trasmessa solo una frase fissa, come «Hai un’attività da completare».

Poi l’app chiede alla tua Machine il titolo dell’attività e il prossimo passaggio, per esempio «Rispondi a Sam» con «Invia a Sam: martedì alle 10:00 va bene». Il riepilogo del mattino include le cose in sospeso e l’orario della prima riunione, quello del team le prime attività e un aggiornamento di Fleet ciò che è successo. Se non riesce a raggiungere la tua Machine, resta visibile la frase fissa. Su Android, la notifica indica quante attività sono in sospeso, per esempio «Hai 2 attività da completare».

Una notifica include **Posticipa** (fino a domani) e **Segna come fatto**, oltre a **Fallo** per un’attività non ancora iniziata. Puoi usarli dopo aver sbloccato il telefono, senza aprire l’app. L’invio e i passaggi finali aprono sempre l’app. C’è una sola notifica per attività: «In preparazione» diventa «Pronta» e scompare quando l’attività è completata o posticipata, qui o altrove.

Quando viene completato un passaggio che hai confermato, la notifica mostra **Fatto** e il risultato, finché non tocchi **Ho capito** nella sezione Attività. Su iPhone, puoi farlo anche la prossima volta che apri l’app.

Se disattivi **Testo nelle notifiche** in **Impostazioni**, **Sicurezza**, resta visibile la frase fissa. Lo stesso vale per una schermata di blocco che nasconde il contenuto delle notifiche. Se non c’è nulla da mostrare, compare «Tocca per aprire». Se il telefono non riesce a raggiungere la tua Machine quando arriva una notifica, i dettagli compaiono appena torna online.

Le notifiche seguono le stesse regole delle notifiche push sul web: le preferenze che hai scelto per ogni tipo in [Notifiche](notifications.md), il tuo [orario di lavoro](work-hours.md) e nessuna notifica mentre usi una dashboard.

Ogni telefono con l’app compare in **Impostazioni**, **Notifiche** come **Telefono con l’app**. **Rimuovi** ne interrompe le notifiche. Per riceverle su una Machine installata autonomamente serve The Machine Network; l’app funziona anche senza.

Sul telefono, tocca **Invia una prova** sotto **Questo dispositivo**. Se la prova indica che le notifiche sono disattivate e compare **Attiva**, toccalo per configurare di nuovo questo telefono.

## Siri

Su iPhone e iPad, Siri funziona con The Machine senza bisogno di configurazione. Includi il nome dell’app nella richiesta, per esempio «Aggiungi un’attività in The Machine». Le stesse scorciatoie sono disponibili nell’app Comandi.

- «Aggiungi un’attività», a modo tuo.
- «Cosa c’è di aperto con qualcuno»: le tue attività e promesse in sospeso con una persona o un’azienda.
- «Cosa ho promesso»: le tue promesse in sospeso, a partire dalla scadenza più vicina.
- «Posticipa un’attività» (fino a domani) oppure «Segna un’attività come fatta».
- «Invia una bozza» via email, chat o in un documento: Siri mostra e legge il destinatario, l’oggetto, tutta la bozza e i relativi allegati, poi ti chiede di confermare. La bozza viene inviata dopo 10 secondi, quindi puoi ancora toccare **Annulla** nella chat dell’attività. Se nel frattempo la bozza è cambiata, Siri legge la nuova versione e ti chiede di nuovo conferma. Nella cronologia compare che è stata approvata con Siri.

Siri funziona solo quando il telefono è sbloccato e richiede una Machine aggiornata all’ultima versione.

## Notifiche del telefono (Android)

L’app Android può anche inviare le notifiche del telefono alla tua Machine, così i messaggi di qualsiasi app arrivano nelle tue attività. Prima ti spiega come funziona, poi apre le impostazioni di Android per consentire l’accesso alle notifiche. Vedi [Notifiche Android](android.md).

## Registra le note delle riunioni (Android)

Nell’app Android, tocca **+** in alto e scegli **Registra riunione**. La schermata ti ricorda di avvisare le persone presenti che stai registrando. La registrazione inizia solo quando tocchi **Avvia registrazione**.

Per aprire questa funzione senza avviare l’app, tieni premuta l’icona di The Machine e tocca **Registra riunione**, oppure aggiungi il riquadro **Registra riunione** alle Impostazioni rapide o il widget alla schermata Home.

La registrazione continua anche a schermo spento o mentre usi un’altra app. La notifica mostra la durata, **Metti in pausa** o **Riprendi** e **Ferma**. Una chiamata la mette in pausa e riprende al termine della chiamata. Puoi registrare fino a 2 ore di audio.

La tua Machine trasforma la registrazione in note della riunione e attività di follow-up, come per una registrazione dall’[orologio](wear-os.md#record-meeting-notes). Se in quel momento c’è una sola riunione in calendario, le note prendono il suo nome. Ogni clip di 30 secondi viene eliminata dal telefono una volta ricevuta dalla tua Machine.

All’inizio di una riunione in presenza nel calendario, con un’altra persona e senza link video, il telefono chiede **Registrare <meeting>?**. Toccalo per aprire **Registra riunione** con il nome della riunione, poi tocca **Avvia registrazione**. Le note vengono aggiunte alla riunione. Puoi disattivare **Proponi di registrare le riunioni in presenza** nella stessa schermata.

Se non c’è connessione, la registrazione resta sul telefono e viene inviata quando torni online. **Registra riunione** la mostra con le opzioni **Invia ora** e **Scarta**. **Scarta** rimuove la registrazione in attesa dal telefono e dall’elenco. Se non riesce a rimuoverla, resta nell’elenco e puoi riprovare.

Se chiudi l’app durante la registrazione, la parte registrata fino a quel momento viene conservata e inviata.

## Orologio Wear OS

L’app Android include un’app complementare per Wear OS 4 e versioni successive, senza bisogno di un accesso separato: [Conversazione dal vivo](talk-live.md#on-your-watch) dal polso, una complicazione, un riquadro e un elenco delle tue attività (**Parla**, **Segna come fatto** e **Posticipa**), oltre alla registrazione delle note delle riunioni. Vedi [App Wear OS per smartwatch](wear-os.md).

## Condividi con The Machine

In qualsiasi app, tocca Condividi e scegli The Machine. Si apre una **Nuova attività** con il testo, il link o i file che hai condiviso. Controlla il contenuto, aggiungi una data se vuoi e aggiungi l’attività. Non viene aggiunto nulla finché non lo fai.

Su iPhone o iPad, se condividi più cose di seguito e poi apri l’app, le trovi tutte nell’ordine in cui le hai condivise. Se non ci stanno in una sola attività (5 file), compariranno la prossima volta che apri l’app.

Puoi condividere anche solo un file, per esempio una fattura o una lettera. La tua Machine legge il testo di un PDF e compila l’attività: di cosa si tratta, il prossimo passaggio e la relativa data. Il file viene inviato direttamente alla tua Machine e resta lì.

Anche la dashboard installata come app su Android può ricevere contenuti condivisi: selezionala nel menu di condivisione come faresti con un’altra app.

Piani e fatturazione non sono disponibili nell’app. In **Impostazioni** resta **Apri l’account**, per eliminare il tuo account.
