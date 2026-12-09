---
title: L’app mobile
area: getting-started
summary: The Machine come app su iPhone e Android: notifiche per le tue attività, condivisione con The Machine da qualsiasi app e registrazione di note delle riunioni su Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 0801c5514c029e53
---
L’app mobile apre la tua dashboard, con la stessa sessione che usi sul web. Scaricala dall’[App Store](https://apps.apple.com/app/id6829875215) per iPhone e iPad o da [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) per Android.

L’attività **Sfrutta al meglio The Machine**, in cima alla sezione Attività, ti consiglia di scaricarla. Nel browser del telefono, **Scarica** apre lo store. Se il telefono mostra i siti desktop, vedrai i link a entrambi gli store. Sul computer compare un codice QR da scansionare con il telefono e i link a entrambi gli store.

Da qualsiasi telefono, [themachine.computer/app](https://themachine.computer/app) apre lo store giusto. In **Impostazioni**, **App** trovi entrambi gli store in cima, oppure solo quello del telefono se usi un telefono. Sul computer trovi anche l’app desktop per Windows, Mac e Linux: vedi [L’app desktop](desktop-app.md).

## Collegala

Su una Machine ospitata, l’app accede con il tuo account. Su una Machine self-hosted, apri **Impostazioni**, **App** da un computer: sotto gli store, **Non sei nel Network?** mostra un codice. Installa l’app e scansionalo con la fotocamera del telefono, oppure digita nell’app l’indirizzo mostrato sotto il codice. L’app ti chiede conferma prima di connettersi e resta valido l’accesso alla tua Machine.

Toccando **Accedi con** un servizio in **Connessioni** (Shortcut, Notion, Slack, Zoom e altri), si apre la schermata di accesso del telefono. Quando hai finito, torni all’app e la nuova connessione compare da sola in **Connessioni**.

Quando l’app non riesce a raggiungere la tua Machine, te lo comunica e riprova automaticamente. Su Mac, se la finestra torna vuota dopo la sospensione, l’app riapre automaticamente la pagina e ripristina il messaggio che stavi scrivendo in una chat. Su Mac o iPad con tastiera, Cmd+R ricarica la pagina.

## I link aprono l’app

Su una Machine ospitata, se un link alla tua dashboard viene aperto dal telefono, si apre nell’app. Per esempio, con **Apri in The Machine** o **Chat** su un’attività in Todoist, Microsoft To Do o Google Tasks. Si apre l’attività o la relativa chat.

Gli altri link alla tua dashboard, quelli alla Machine di un’altra persona e tutti i link usati senza l’app si aprono nel browser come prima. I link a una Machine self-hosted continuano ad aprirsi nel browser: un’app può gestire solo gli indirizzi con cui è stata creata.

## Notifiche

La prima volta che si apre, l’app ti chiede di consentire le notifiche. Toccane una per aprire il contenuto: un’attività compare nell’elenco, evidenziata; la notifica del mattino apre la giornata di oggi nel **Calendario**; il riepilogo del team apre Attività; una domanda di Fleet apre la relativa attività. Il testo di un’attività non passa mai da Apple, Google o dal servizio di The Machine: viene trasmesso solo un messaggio fisso, come «C’è un’attività che ti aspetta».

Poi l’app chiede alla tua Machine il titolo e il prossimo passaggio dell’attività, per esempio «Rispondi a Sam» e «Scrivi a Sam: martedì alle 10 va bene». La notifica del mattino mostra cosa ti aspetta e l’ora della prima riunione; il riepilogo del team, i primi elementi; un aggiornamento di Fleet, cosa è successo. Se non riesce a raggiungere la tua Machine, resta visibile il messaggio fisso. Su Android indica quante attività ti aspettano, per esempio «Hai 2 attività in sospeso».

Una notifica include **Posticipa** (fino a domani) e **Segna come fatto**, oltre a **Fallo** per un’attività non ancora iniziata. Puoi usarli dopo aver sbloccato il telefono, senza aprire l’app. Per inviare qualcosa o completare i passaggi finali, l’app si apre sempre. C’è una sola notifica per attività: «In preparazione» diventa «Pronta» e la notifica scompare quando l’attività è completata o posticipata, qui o altrove.

Quando un passaggio che hai confermato viene completato, la notifica mostra **Fatto** e indica cos’è successo. Resta visibile finché non tocchi **Ho capito** in Attività. Su iPhone puoi farlo anche la prossima volta che apri l’app.

Se disattivi **Testo nelle notifiche** in **Impostazioni**, **Sicurezza**, resta visibile il messaggio fisso. Lo stesso vale se la schermata di blocco nasconde i contenuti delle notifiche. Quando non può mostrare altro, compare «Tocca per aprire». Se al momento della notifica il telefono non riesce a raggiungere la tua Machine, i dettagli vengono mostrati quando torna online.

Le notifiche seguono le stesse regole di quelle push sul web: le preferenze per ogni tipo in [Notifiche](notifications.md), il tuo [orario di lavoro](work-hours.md) e nessuna notifica mentre stai usando una dashboard.

Ogni telefono con l’app compare in **Impostazioni**, **Notifiche** come **Telefono con l’app**. **Rimuovi** interrompe le notifiche su quel telefono. Per ricevere notifiche su una Machine self-hosted serve The Machine Network; l’app funziona anche senza.

## Siri

Su iPhone e iPad, Siri funziona con The Machine senza bisogno di configurazioni. Pronuncia il nome dell’app nella richiesta, per esempio «Aggiungi un’attività in The Machine». Le stesse scorciatoie si trovano nell’app Comandi.

- «Aggiungi un’attività», con le parole che preferisci.
- «Cosa è in sospeso con qualcuno»: le tue attività aperte e le promesse con una persona o un’azienda.
- «Cosa ho promesso»: le promesse aperte, in ordine dalla scadenza più vicina.
- «Posticipa un’attività» (fino a domani) o «Segna un’attività come fatta».
- «Invia una bozza», via email, chat o in un documento: Siri mostra e legge il destinatario, l’oggetto, l’intera bozza e gli allegati, poi ti chiede conferma. La bozza viene inviata dopo 10 secondi, quindi puoi ancora **Annulla** nella chat dell’attività. Se nel frattempo la bozza è cambiata, Siri legge quella nuova e ti chiede di nuovo conferma. Nell’attività compare che hai approvato con Siri.

Siri funziona solo con il telefono sbloccato. Serve una Machine aggiornata all’ultima versione.

## Le notifiche del telefono (Android)

L’app per Android può anche inoltrare alla tua Machine le notifiche del telefono, così i messaggi di qualsiasi app arrivano nelle tue attività. Prima ti spiega come funziona, poi apre le impostazioni di Android per consentire l’accesso alle notifiche. Vedi [Notifiche Android](android.md).

## Registra note di riunione (Android)

Tieni premuta l’icona di The Machine e tocca **Registra riunione**. Sullo schermo compare un promemoria: avvisa le persone presenti che stai registrando. La registrazione parte solo quando tocchi **Avvia registrazione**.

La registrazione continua anche a schermo spento o mentre usi un’altra app. La notifica mostra la durata, **Metti in pausa** o **Riprendi** e **Ferma**. Una chiamata mette in pausa la registrazione, che riprende al termine della chiamata. Puoi registrare fino a 2 ore di audio.

La tua Machine trasforma la registrazione in note della riunione e attività di follow-up, come per una registrazione dall’[orologio](wear-os.md#record-meeting-notes). Se in quel momento c’è una sola riunione in calendario, dà alle note il suo titolo. Ogni clip di 30 secondi viene eliminata dal telefono una volta ricevuta dalla tua Machine.

Se non c’è connessione, la registrazione resta sul telefono e viene inviata quando torni online. In **Registra riunione** compare con le opzioni **Invia ora** e **Scarta**. Se chiudi l’app durante la registrazione, la parte già registrata viene salvata e inviata.

## Orologio Wear OS

L’app per Android include un’app complementare per Wear OS 4 e versioni successive, senza bisogno di un accesso separato: [Parla dal vivo](talk-live.md#on-your-watch) direttamente dal polso, una complicazione, un riquadro e un elenco delle tue attività (**Parla**, **Segna come fatto** e **Posticipa**), oltre alla registrazione delle note delle riunioni. Vedi [App per Wear OS](wear-os.md).

## Condividi con The Machine

In qualsiasi app, tocca Condividi e scegli The Machine. Si apre **Nuova attività** con il testo, il link o i file che hai condiviso. Controlla il contenuto, aggiungi una data se vuoi e aggiungi l’attività. Non viene aggiunto nulla finché non lo fai.

Puoi condividere anche un solo file, come una fattura o una lettera. La tua Machine legge il testo di un PDF e compila l’attività: di cosa si tratta, il prossimo passaggio e la relativa data. Il file viene inviato direttamente alla tua Machine e resta lì.

Anche la dashboard installata come app su Android può ricevere contenuti condivisi: scegliendola nel menu di condivisione, come faresti con qualsiasi altra app.

Nell’app non sono visibili i piani e la fatturazione. In **Impostazioni** resta **Apri l’account**, per eliminare il tuo account.
