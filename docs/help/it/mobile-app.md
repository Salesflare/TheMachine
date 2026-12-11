---
title: L’app mobile
area: getting-started
summary: The Machine come app su iPhone e Android: notifiche per le tue attività, condivisione con The Machine da qualsiasi app e registrazione delle note delle riunioni su Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: d864501ca369bd22
---
L’app mobile apre la tua dashboard, con la sessione già aperta come sul web. Scaricala dall’[App Store](https://apps.apple.com/app/id6829875215) per iPhone e iPad o da [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) per Android.

L’attività **Sfrutta al meglio The Machine**, in cima alla sezione Attività, ti suggerisce di scaricarla. Dal browser del telefono, **Scarica** apre lo store. Se il telefono è impostato per mostrare i siti desktop, vedrai i link a entrambi gli store. Da un computer vedrai un codice QR da scansionare con il telefono e i link a entrambi gli store.

Da qualsiasi telefono, [themachine.computer/app](https://themachine.computer/app) apre lo store giusto. In **Impostazioni**, **App** trovi entrambi gli store in cima, oppure solo quello del telefono se stai usando un telefono. Da un computer trovi anche l’app desktop per Windows, Mac e Linux: vedi [L’app desktop](desktop-app.md).

## Collegala

Su una Machine ospitata, accedi all’app con il tuo account. Su una Machine ospitata da te, apri **Impostazioni**, **App** da un computer: sotto gli store, **Non sei nel Network?** mostra un codice. Installa l’app e poi scansionalo con la fotocamera del telefono, oppure digita nell’app l’indirizzo mostrato sotto il codice. L’app ti chiede conferma prima di collegarsi e resta valido l’accesso alla tua Machine.

Su Android, **Esci** in **Impostazioni**, **Account** ti riporta alla schermata di accesso dell’app.

**Accedi con** un servizio in **Connessioni** (Shortcut, Notion, Slack, Zoom e altri) apre la schermata di accesso del telefono. Quando hai finito, torni all’app e la nuova connessione compare da sola in **Connessioni**.

Quando l’app non riesce a raggiungere la tua Machine, te lo dice e riprova automaticamente. Su Mac, quando la finestra riappare vuota dopo la sospensione, l’app ricarica la pagina automaticamente e ripristina anche il messaggio che stavi scrivendo in una chat. Su Mac o iPad con tastiera, Cmd+R ricarica la pagina.

## I link aprono l’app

Su una Machine ospitata, i link alla tua dashboard si aprono nell’app quando li tocchi dal telefono, per esempio **Apri in The Machine** o **Chat** su un’attività in Todoist, Microsoft To Do o Google Tasks. Si apre l’attività o la sua chat.

Gli altri link alla tua dashboard, i link alla Machine di qualcun altro e tutti i link quando l’app non è aperta si aprono nel browser come prima. I link di una Machine ospitata da te continuano ad aprirsi nel browser: un’app può gestire solo gli indirizzi con cui è stata creata.

## Notifiche

La prima volta che si apre, l’app ti chiede di consentire le notifiche. Tocca una notifica per aprire ciò a cui si riferisce: un’attività appare nell’elenco, evidenziata; la notifica del mattino apre oggi nel **Calendario**; il briefing del team apre Attività; una domanda di Fleet apre la relativa attività. Il testo di un’attività non passa mai da Apple, Google o dal servizio di The Machine: questi trasmettono solo una frase fissa, come «Un’attività ha bisogno di te».

Poi l’app chiede alla tua Machine il titolo dell’attività e il prossimo passaggio, per esempio «Rispondi a Sam» con «Invia a Sam: martedì alle 10:00 va bene». La notifica del mattino indica cosa ti aspetta e l’orario della prima riunione; il briefing del team mostra le prime voci; un aggiornamento di Fleet riassume cos’è successo. Se l’app non riesce a raggiungere la tua Machine, resta la frase fissa. Su Android indica quante attività ti aspettano, per esempio «2 attività hanno bisogno di te».

Una notifica include **Posticipa** (fino a domani) e **Segna come completata**, oltre a **Fallo** per un’attività non ancora iniziata. Queste azioni funzionano dopo aver sbloccato il telefono, senza aprire l’app. Per inviare o completare i passaggi finali, l’app si apre sempre. Ogni attività ha una sola notifica: «In preparazione» diventa «Pronta» e la notifica scompare quando l’attività viene completata o posticipata, da qui o da qualsiasi altro dispositivo.

Quando un passaggio che hai confermato viene eseguito, la notifica mostra **Fatto** e cosa è successo, finché non tocchi **Ho capito** in Attività. Su iPhone puoi farlo anche la prossima volta che apri l’app.

Se disattivi **Testo nelle notifiche** in **Impostazioni**, **Sicurezza**, resta visibile la frase fissa. Lo stesso vale se la schermata di blocco nasconde il contenuto delle notifiche. Quando non c’è nulla da mostrare, appare «Tocca per aprire». Se il telefono non riesce a raggiungere la tua Machine quando arriva una notifica, ne mostra i dettagli appena torna online.

Si applicano le stesse regole delle notifiche push sul web: le preferenze scelte per ogni tipo in [Notifiche](notifications.md), il tuo [orario di lavoro](work-hours.md) e l’assenza di notifiche mentre usi una dashboard.

Ogni telefono con l’app compare in **Impostazioni**, **Notifiche** come **Telefono con l’app**. **Rimuovi** interrompe le notifiche su quel telefono. Per le notifiche, una Machine ospitata da te ha bisogno di The Machine Network; l’app funziona anche senza.

## Siri

Su iPhone e iPad, Siri funziona con The Machine senza configurazione. Pronuncia il nome dell’app nella richiesta, per esempio «Aggiungi un’attività in The Machine». Le stesse scorciatoie sono disponibili nell’app Comandi.

- «Aggiungi un’attività», con le parole che preferisci.
- «Cosa è aperto con qualcuno»: le tue attività aperte e le promesse con una persona o un’azienda.
- «Cosa ho promesso»: le promesse aperte, dalla scadenza più vicina.
- «Posticipa un’attività» (fino a domani) oppure «Segna un’attività come completata».
- «Invia una bozza», via email, chat o in un documento: Siri mostra e legge il destinatario, l’oggetto, tutta la bozza e i relativi allegati, poi ti chiede conferma. L’invio parte dopo 10 secondi, così puoi ancora toccare **Annulla** nella chat dell’attività. Se nel frattempo la bozza è cambiata, Siri legge quella nuova e ti chiede di nuovo conferma. Nell’attività compare che l’invio è stato approvato con Siri.

Siri funziona solo con il telefono sbloccato. Serve una Machine aggiornata all’ultima versione.

## Notifiche del telefono (Android)

L’app Android può anche inviare le notifiche del telefono alla tua Machine, così i messaggi di qualsiasi app arrivano nelle tue attività. Prima ti spiega come funziona, poi apre le impostazioni di Android per consentire l’accesso alle notifiche. Vedi [Notifiche Android](android.md).

## Registra le note di una riunione (Android)

Tieni premuta l’icona di The Machine e tocca **Registra riunione**, oppure aggiungi il riquadro **Registra riunione** alle Impostazioni rapide o il widget alla schermata Home. La schermata ti ricorda di avvisare le persone presenti che stai registrando. La registrazione inizia solo quando tocchi **Inizia a registrare**.

La registrazione continua anche a schermo spento o mentre usi un’altra app. La notifica mostra la durata e le opzioni **Metti in pausa**, **Riprendi** e **Ferma**. Una chiamata mette in pausa la registrazione, che riprende al termine della chiamata. Puoi registrare fino a 2 ore di audio.

La tua Machine trasforma la registrazione in note della riunione e attività da svolgere, come per una registrazione dall’[orologio](wear-os.md#record-meeting-notes). Se in quel momento c’è una sola riunione in calendario, le note prendono il nome di quella riunione. Ogni clip di 30 secondi viene eliminata dal telefono appena la tua Machine la riceve.

All’inizio di una riunione in presenza che hai in calendario, con almeno un’altra persona e senza link video, il telefono ti chiede **Registrare <meeting>?**. Toccala per aprire **Registra riunione** con il nome della riunione, poi tocca **Inizia a registrare**. Le note vengono aggiunte a quella riunione. Nella stessa schermata puoi disattivare **Proponi di registrare le riunioni in presenza**.

Se non c’è connessione, la registrazione resta in attesa sul telefono e viene inviata quando torni online. **Registra riunione** la mostra con le opzioni **Invia ora** e **Scarta**. **Scarta** rimuove la registrazione in attesa dal telefono e dall’elenco. Se non riesce a rimuoverla, resta nell’elenco e puoi riprovare.

Se chiudi l’app durante la registrazione, la parte registrata fino a quel momento viene conservata e inviata.

## Orologio Wear OS

L’app Android include un’app complementare per Wear OS 4 e versioni successive, senza bisogno di un accesso separato: [Parla dal vivo](talk-live.md#on-your-watch) completo dal polso, una complicazione, un riquadro e un elenco delle tue attività (**Talk**, **Segna come completata** e **Posticipa**), oltre alla registrazione delle note delle riunioni. Vedi [App per smartwatch Wear OS](wear-os.md).

## Condividi con The Machine

In qualsiasi app, tocca Condividi e scegli The Machine. Si apre **Nuova attività** con il testo, il link o i file che hai condiviso. Controllala, aggiungi una data se vuoi e aggiungila. Finché non lo fai, non viene aggiunto nulla.

Puoi condividere anche solo un file, per esempio una fattura o una lettera. La tua Machine legge il testo di un PDF e completa l’attività: di cosa si tratta, il prossimo passaggio e la data. Il file viene inviato direttamente alla tua Machine e resta lì.

Anche la dashboard installata come app su Android permette di condividere contenuti: selezionala nel menu di condivisione come faresti con qualsiasi altra app.

Nell’app non sono mostrati i piani e la fatturazione. In **Impostazioni** resta **Apri l’account**, per eliminare il tuo account.
