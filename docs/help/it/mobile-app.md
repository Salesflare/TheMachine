---
title: L’app mobile
area: getting-started
summary: The Machine come app su iPhone e Android: notifiche per le tue attività, condivisione con The Machine da qualsiasi app e registrazione di note delle riunioni su Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 69c90d27198cba58
---
L’app mobile apre la tua dashboard, con lo stesso accesso che usi sul web. Scaricala dall’[App Store](https://apps.apple.com/app/id6829875215) per iPhone e iPad oppure da [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) per Android.

L’attività **Sfrutta al meglio The Machine** in cima alla sezione Attività te la consiglia. Nel browser del telefono, **Scarica** apre lo store. Se il telefono è impostato per mostrare i siti desktop, vengono mostrati entrambi i link agli store. Sul computer compare un codice QR da scansionare con il telefono e i link a entrambi gli store.

Da qualsiasi telefono, [themachine.computer/app](https://themachine.computer/app) apre lo store giusto. In **Impostazioni**, **App** trovi entrambi gli store in cima, oppure solo quello del telefono se usi un telefono. Sul computer trovi anche l’app desktop per Windows, Mac e Linux: vedi [L’app desktop](desktop-app.md).

## Connetti l’app

Su una Machine ospitata, l’app accede con il tuo account. Su una Machine ospitata da te, apri **Impostazioni**, **App** da un computer: sotto gli store, **Non sei nel Network?** mostra un codice. Installa l’app e scansionalo con la fotocamera del telefono, oppure inserisci nell’app l’indirizzo mostrato sotto il codice. L’app ti chiede conferma prima di connettersi e resta valido l’accesso alla tua Machine.

Su Android, **Esci** in **Impostazioni**, **Account** ti riporta alla schermata di accesso dell’app.

Selezionando **Accedi con** un servizio in **Connessioni** (Shortcut, Notion, Slack, Zoom e altri), si apre la schermata di accesso del telefono. Quando hai finito, torni all’app e la nuova connessione compare da sola in **Connessioni**.

Se l’app non riesce a raggiungere la tua Machine, te lo comunica e riprova da sola. Su Mac, quando la finestra torna vuota dopo lo stato di stop, l’app ricarica la pagina da sola e recupera anche il messaggio che stavi scrivendo in una chat. Su Mac o iPad con tastiera, Cmd+R ricarica la pagina.

## I link aprono l’app

Su una Machine ospitata, un link alla tua dashboard si apre nell’app se lo tocchi dal telefono, per esempio **Apri in The Machine** o **Chat** su un’attività in Todoist, Microsoft To Do o Google Tasks. Si apre l’attività o la relativa chat.

Gli altri link alla tua dashboard, i link alla Machine di qualcun altro e qualsiasi link senza l’app si aprono nel browser come prima. I link a una Machine ospitata da te continuano ad aprirsi nel browser: un’app può gestire solo gli indirizzi con cui è stata creata.

## Notifiche

Al primo avvio, l’app ti chiede di consentire le notifiche. Tocca una notifica per aprire il contenuto: un’attività compare nell’elenco evidenziata, il riepilogo del mattino apre **Calendario** sul giorno corrente, il riepilogo del team apre Attività e una domanda di Fleet apre la relativa attività. Il testo di un’attività non passa mai da Apple, Google o dal servizio di The Machine: trasmettono solo una frase fissa, come «Un’attività ha bisogno di te».

Poi l’app chiede alla tua Machine il titolo dell’attività e il prossimo passaggio, per esempio «Rispondi a Sam» con «Invia a Sam: martedì alle 10:00 va bene». Il riepilogo del mattino mostra cosa ti aspetta e l’orario della prima riunione; quello del team, le prime voci; un aggiornamento di Fleet, cosa è successo. Se non riesce a raggiungere la tua Machine, resta la frase fissa. Su Android, indica quante attività ti aspettano, per esempio «Hai 2 attività in sospeso».

Una notifica offre **Posticipa** (fino a domani) e **Segna come fatto**, oltre a **Fallo** per un’attività non ancora iniziata. Puoi usarle dopo aver sbloccato il telefono, senza aprire l’app. L’invio e i passaggi finali aprono sempre l’app. C’è una sola notifica per attività: «In preparazione» diventa «Pronta» e la notifica scompare quando l’attività è completata o posticipata, da qui o da qualsiasi altro posto.

Quando un passaggio che hai confermato viene completato, la notifica mostra **Fatto** e cosa è successo, finché non tocchi **Ho capito** in Attività. Su iPhone, puoi farlo anche la prossima volta che apri l’app.

Se disattivi **Testo nelle notifiche** in **Impostazioni**, **Sicurezza**, resta visibile la frase fissa. Lo stesso vale se la schermata di blocco nasconde il contenuto delle notifiche. Quando non può mostrare altro, compare «Tocca per aprire». Se il telefono non riesce a raggiungere la tua Machine quando arriva una notifica, ne mostra i dettagli appena torna online.

Seguono le stesse regole delle notifiche push sul web: le tue scelte per ogni tipo in [Notifiche](notifications.md), il tuo [orario di lavoro](work-hours.md) e nessuna notifica mentre stai usando una dashboard.

Ogni telefono con l’app compare in **Impostazioni**, **Notifiche** come **Telefono con l’app**. **Rimuovi** ne interrompe le notifiche. Per riceverle su una Machine ospitata da te serve The Machine Network; l’app funziona anche senza.

## Siri

Su iPhone e iPad, Siri funziona con The Machine senza configurazione. Includi il nome dell’app nella richiesta, per esempio «Aggiungi un’attività in The Machine». Le stesse scorciatoie sono nell’app Comandi.

- «Aggiungi un’attività», con parole tue.
- «Cosa è in sospeso con qualcuno»: le tue attività e promesse aperte con una persona o un’azienda.
- «Cosa ho promesso»: le tue promesse aperte, dalla scadenza più vicina.
- «Posticipa un’attività» (fino a domani) oppure «Segna un’attività come fatta».
- «Invia una bozza», via email, chat o in un documento: Siri mostra e legge il destinatario, l’oggetto, l’intera bozza e gli allegati, poi ti chiede conferma. L’invio parte dopo 10 secondi, quindi puoi ancora toccare **Annulla** nella chat dell’attività. Se nel frattempo la bozza è cambiata, Siri legge quella nuova e ti chiede di nuovo conferma. In Attività compare che l’invio è stato approvato con Siri.

Siri funziona solo con il telefono sbloccato. Serve una Machine aggiornata all’ultima versione.

## Notifiche del telefono (Android)

L’app Android può anche inoltrare alla tua Machine le notifiche del telefono, così i messaggi di qualsiasi app arrivano nelle tue attività. Prima ti spiega come funziona, poi apre le impostazioni di Android per consentire l’accesso alle notifiche. Vedi [Notifiche Android](android.md).

## Registra le note di una riunione (Android)

Nell’app Android, tocca **+** in alto e scegli **Registra riunione**. Una schermata ti ricorda di avvisare le persone presenti che stai registrando. La registrazione parte solo quando tocchi **Avvia registrazione**.

Per aprirla senza entrare nell’app, tieni premuta l’icona di The Machine e tocca **Registra riunione**, oppure aggiungi il riquadro **Registra riunione** alle Impostazioni rapide o il widget alla schermata Home.

La registrazione continua anche a schermo spento o mentre usi un’altra app. La notifica mostra la durata, **Metti in pausa** o **Riprendi** e **Ferma**. Durante una chiamata si mette in pausa e riprende al termine. Puoi registrare fino a 2 ore di audio.

La tua Machine trasforma la registrazione in note della riunione e attività da svolgere, proprio come una registrazione dall’[orologio](wear-os.md#record-meeting-notes). Se in quel momento c’è una sola riunione in calendario, dà alle note il suo nome. Ogni clip di 30 secondi viene eliminata dal telefono quando la tua Machine la riceve.

All’inizio di una riunione in presenza nel calendario, con un’altra persona e senza link video, il telefono ti chiede **Registrare <meeting>?**. Toccalo per aprire **Registra riunione** con il nome della riunione, poi tocca **Avvia registrazione**. Le note vengono aggiunte a quella riunione. Puoi disattivare **Proponi di registrare le riunioni in presenza** nella stessa schermata.

Se non c’è connessione, la registrazione resta sul telefono e viene inviata quando torni online. **Registra riunione** la mostra con le opzioni **Invia ora** e **Scarta**. **Scarta** elimina dal telefono e dall’elenco la registrazione in attesa. Se non riesce a eliminarla, resta nell’elenco e puoi riprovare.

Se chiudi l’app durante la registrazione, la parte registrata fino a quel momento viene conservata e inviata.

## Orologio Wear OS

L’app Android include un’app complementare per Wear OS 4 e versioni successive, senza bisogno di un accesso separato: [Parla dal vivo](talk-live.md#on-your-watch) completo dal polso, una complicazione, un riquadro e un elenco delle tue attività (**Talk**, **Segna come fatto** e **Posticipa**) e la registrazione delle note delle riunioni. Vedi [App per smartwatch Wear OS](wear-os.md).

## Condividi con The Machine

In qualsiasi app, tocca Condividi e scegli The Machine. Si apre **Nuova attività** con il testo, il link o i file che hai condiviso. Controlla il contenuto, aggiungi una data se vuoi e aggiungi l’attività. Non viene aggiunto nulla finché non lo fai.

Basta anche un file, per esempio una fattura o una lettera. La tua Machine legge il testo di un PDF e compila l’attività: di cosa si tratta, il prossimo passaggio e la data. Il file viene inviato direttamente alla tua Machine e resta lì.

Anche la dashboard installata come app su Android può ricevere contenuti condivisi: selezionala nel menu di condivisione come faresti con qualsiasi altra app.

Nell’app non vengono mostrati i piani e la fatturazione. In **Impostazioni** resta **Apri l’account**, per eliminare il tuo account.
