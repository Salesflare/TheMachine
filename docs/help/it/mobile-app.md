---
title: L’app mobile
area: getting-started
summary: The Machine come app su iPhone e Android: notifiche per le tue attività, condivisione con The Machine da qualsiasi app e registrazione di note delle riunioni su Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: fc1cf68e0edde42b
---
L’app mobile apre la tua dashboard, con lo stesso accesso che usi sul web. Scaricala dall’[App Store](https://apps.apple.com/app/id6829875215) per iPhone e iPad o da [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) per Android.

L’attività **Sfrutta al meglio The Machine**, in cima ad Attività, ti consiglia di scaricarla. Dal browser del telefono, **Scarica** apre lo store. Se il telefono è impostato per mostrare i siti desktop, vedrai i link a entrambi gli store. Da un computer, vedrai un codice QR da scansionare con il telefono e i link a entrambi gli store.

Da qualsiasi telefono, [themachine.computer/app](https://themachine.computer/app) apre lo store giusto. In **Impostazioni**, **App** trovi entrambi gli store in cima, oppure solo quello del tuo telefono se stai usando un telefono. Da un computer trovi anche l’app desktop per Windows, Mac e Linux: vedi [L’app desktop](desktop-app.md).

## Collegala

Su una Machine ospitata, l’app accede con il tuo account. Su una Machine ospitata da te, apri **Impostazioni**, **App** da un computer: sotto gli store, **Non sei nel Network?** mostra un codice. Installa l’app, poi scansionalo con la fotocamera del telefono oppure inserisci nell’app l’indirizzo mostrato sotto il codice. L’app ti chiede conferma prima di collegarsi e si applica comunque l’accesso richiesto dalla tua Machine.

Selezionando **Accedi con** un servizio in **Connessioni** (Shortcut, Notion, Slack, Zoom e altri), si apre la schermata di accesso del telefono. Quando hai finito, torni all’app e la nuova connessione appare automaticamente in **Connessioni**.

Se l’app non riesce a raggiungere la tua Machine, te lo segnala e riprova automaticamente. Su Mac, l’app riapre anche automaticamente la pagina se la finestra torna vuota dopo la sospensione. Torna anche il messaggio che stavi scrivendo in una chat. Su Mac o iPad con tastiera, Cmd+R ricarica la pagina.

## I link aprono l’app

Su una Machine ospitata, un link alla tua dashboard apre l’app se lo tocchi dal telefono, ad esempio **Apri in The Machine** o **Chat** su un’attività in Todoist, Microsoft To Do o Google Tasks. Si apre l’attività o la relativa chat.

Gli altri link alla tua dashboard, i link alla Machine di qualcun altro e tutti i link usati senza l’app aperta continuano ad aprirsi nel browser. I link di una Machine ospitata da te continuano ad aprirsi nel browser: un’app può gestire solo gli indirizzi con cui è stata realizzata.

## Notifiche

La prima volta che si apre, l’app ti chiede se vuoi consentire le notifiche. Toccane una per aprire il contenuto: un’attività appare nella tua lista, evidenziata; la notifica del mattino apre la giornata di oggi nel **Calendario**; il riepilogo del team apre Attività; una domanda di Fleet apre la relativa attività. Il testo di un’attività non passa mai per Apple, Google o il servizio di The Machine: trasmettono solo una frase fissa, come «Un’attività ha bisogno di te».

Poi l’app chiede alla tua Machine il titolo e il prossimo passo dell’attività, ad esempio «Rispondi a Sam» e «Scrivi a Sam: martedì alle 10:00 va bene». La notifica del mattino mostra cosa ti aspetta e l’orario della prima riunione; il riepilogo del team mostra i primi elementi; un aggiornamento di Fleet mostra cos’è successo. Se non riesce a raggiungere la tua Machine, resta la frase fissa. Su Android indica quante attività sono in attesa, ad esempio «2 attività hanno bisogno di te».

Una notifica include **Posticipa** (fino a domani) e **Segna come fatto**, oltre a **Fallo** per un’attività non ancora iniziata. Puoi usarli dopo aver sbloccato il telefono, senza aprire l’app. Per inviare contenuti e completare i passaggi finali, l’app si apre sempre. C’è una sola notifica per attività: «In preparazione» diventa «Pronta» e scompare quando l’attività è completata o posticipata, nell’app o altrove.

Quando viene completato un passaggio che hai confermato, la notifica mostra **Fatto** e descrive cos’è successo. Resta visibile finché non tocchi **Ho capito** in Attività. Su iPhone puoi farlo anche la prossima volta che apri l’app.

Se disattivi **Testo nelle notifiche** in **Impostazioni**, **Sicurezza**, resta visibile la frase fissa. Lo stesso vale se la schermata di blocco nasconde il contenuto delle notifiche. Se non c’è nulla da mostrare, vedrai «Tocca per aprire». Se il telefono non riesce a raggiungere la tua Machine quando arriva una notifica, i dettagli vengono mostrati quando torni online.

Seguono le stesse regole delle notifiche push sul web: le tue scelte per ogni tipo in [Notifiche](notifications.md), il tuo [orario di lavoro](work-hours.md) e nessuna notifica mentre usi una dashboard.

Ogni telefono con l’app appare in **Impostazioni**, **Notifiche** come **Telefono con l’app**. **Rimuovi** disattiva le notifiche per quel telefono. Per riceverle su una Machine ospitata da te serve The Machine Network. L’app funziona anche senza.

## Siri

Su iPhone e iPad, Siri funziona con The Machine senza configurazione. Pronuncia il nome dell’app nella richiesta, ad esempio «Aggiungi un’attività in The Machine». Le stesse scorciatoie sono disponibili nell’app Comandi.

- «Aggiungi un’attività», con parole tue.
- «Cosa c’è in sospeso con qualcuno»: le tue attività e promesse aperte con una persona o un’azienda.
- «Cosa ho promesso»: le tue promesse aperte, a partire da quelle con la scadenza più vicina.
- «Posticipa un’attività» (fino a domani) oppure «Segna un’attività come fatta».
- «Invia una bozza», via email, chat o in un documento: Siri mostra e legge il destinatario, l’oggetto, l’intera bozza e gli allegati, poi ti chiede conferma. L’invio parte dopo 10 secondi, quindi puoi ancora **Annulla** nella chat dell’attività. Se nel frattempo la bozza è cambiata, Siri legge quella nuova e ti chiede di nuovo conferma. La sezione Attività indica che l’invio è stato approvato con Siri.

Siri funziona solo con il telefono sbloccato. Serve una Machine aggiornata all’ultima versione.

## Notifiche del telefono (Android)

L’app per Android può anche inoltrare alla tua Machine le notifiche del telefono, così i messaggi di qualsiasi app arrivano alle tue attività. Prima ti spiega come funziona, poi apre le impostazioni di Android per consentire l’accesso alle notifiche. Vedi [Notifiche Android](android.md).

## Registra note delle riunioni (Android)

Tieni premuta l’icona di The Machine e tocca **Registra riunione**, oppure aggiungi il riquadro **Registra riunione** alle Impostazioni rapide o il widget alla schermata Home. Una schermata ti ricorda di avvisare le persone presenti che stai registrando. La registrazione parte solo quando tocchi **Avvia registrazione**.

La registrazione continua anche a schermo spento o mentre usi un’altra app. La notifica mostra la durata, **Metti in pausa** o **Riprendi** e **Ferma**. Una chiamata mette la registrazione in pausa, che riprende al termine della chiamata. Puoi registrare fino a 2 ore di audio.

La tua Machine trasforma la registrazione in note della riunione e attività da svolgere dopo, come per una registrazione dall’[orologio](wear-os.md#record-meeting-notes). Se a quell’ora c’è una sola riunione in calendario, usa il nome di quella riunione per le note. Una volta ricevuta dalla tua Machine, ogni clip di 30 secondi viene eliminata dal telefono.

Senza connessione, la registrazione resta sul telefono e viene inviata quando torni online. In **Registra riunione** appare con le opzioni **Invia ora** e **Scarta**. Se chiudi l’app durante la registrazione, quanto registrato fino a quel momento viene conservato e inviato.

## Orologio Wear OS

L’app per Android include un’app complementare per Wear OS 4 e versioni successive, senza bisogno di un accesso separato: [Parla dal vivo](talk-live.md#on-your-watch) completo dal polso, una complicazione, un riquadro e una lista delle tue attività (**Parla**, **Segna come fatto** e **Posticipa**), oltre alla registrazione di note delle riunioni. Vedi [App per Wear OS](wear-os.md).

## Condividi con The Machine

In qualsiasi app, tocca Condividi e scegli The Machine. Si apre **Nuova attività** con il testo, il link o i file che hai condiviso. Controlla il contenuto, aggiungi una data se vuoi e poi aggiungi l’attività. Non viene aggiunto nulla finché non lo fai.

Puoi condividere anche solo un file, come una fattura o una lettera. La tua Machine legge il testo di un PDF e compila l’attività: di cosa si tratta, qual è il prossimo passo e la relativa data. Il file viene inviato direttamente alla tua Machine e resta lì.

Anche la dashboard installata come app su Android può ricevere contenuti condivisi: selezionala nel menu di condivisione, come faresti con qualsiasi altra app.

Nell’app non vengono mostrati i piani né i dettagli di fatturazione. In **Impostazioni** resta **Apri l’account**, per eliminare il tuo account.
