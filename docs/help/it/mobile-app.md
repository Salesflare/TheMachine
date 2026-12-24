---
title: L’app per dispositivi mobili
area: getting-started
summary: The Machine come app su iPhone e Android: notifiche per le tue attività, condivisione di contenuti con The Machine da qualsiasi app e registrazione di riunioni su Android.
covers: mobile-app
code: machine/notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 2f2b8815afdd6b94
---
L’app per dispositivi mobili apre la tua dashboard personale, con lo stesso accesso che usi sul web. Scaricala dall’[App Store](https://apps.apple.com/app/id6829875215) per iPhone e iPad o da [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) per Android.

L’attività **Sfrutta al meglio The Machine** in cima alla sezione Attività te la consiglia. Nel browser del telefono, **Scarica** apre lo store. Se il telefono è impostato per mostrare i siti desktop, vedrai i link a entrambi gli store. Sul computer compare un codice QR da scansionare con il telefono e i link a entrambi gli store.

Da qualsiasi telefono, [themachine.computer/app](https://themachine.computer/app) apre lo store giusto. In **Impostazioni**, **App** trovi entrambi gli store in cima, oppure solo quello del tuo telefono se stai usando un telefono. Sul computer trovi anche l’app desktop per Windows, Mac e Linux: consulta [L’app desktop](desktop-app.md).

## Collegala

Su una Machine ospitata, l’app accede con il tuo account. Su una Machine installata autonomamente, apri **Impostazioni** e **App** da un computer: sotto gli store, **Non sei nel Network?** mostra un codice. Installa l’app e poi scansionalo con la fotocamera del telefono, oppure inserisci nell’app l’indirizzo che trovi sotto il codice. Prima di collegarsi, l’app ti chiede conferma. Restano valide le credenziali di accesso della tua Machine.

Su Android, **Esci** in **Impostazioni**, **Account** ti riporta alla schermata di accesso dell’app.

Selezionando **Accedi con** un servizio in **Connessioni** (Shortcut, Notion, Slack, Zoom e gli altri), si apre la schermata di accesso del telefono. Una volta terminato, torni all’app e la nuova connessione compare automaticamente in **Connessioni**.

Se l’app non riesce a raggiungere la tua Machine, te lo dice e riprova automaticamente. Su Mac, se dopo la sospensione la finestra dell’app torna vuota, la pagina si riapre da sola e riappare anche il messaggio che stavi scrivendo in una chat. Su Mac o iPad con tastiera, premi Cmd+R per ricaricare la pagina.

## I link si aprono nell’app

Su una Machine ospitata, se apri dal telefono un link alla tua dashboard, questo si apre nell’app, per esempio **Apri in The Machine** o **Chat** su un’attività in Todoist, Microsoft To Do o Google Tasks. Si apre l’attività o la relativa chat.

Anche il link **Apri in The Machine** nel corpo di una copia da TickTick apre l’attività nell’app.

Gli altri link alla tua dashboard, quelli alla Machine di qualcun altro e tutti i link senza l’app si aprono nel browser come prima. I link di una Machine installata autonomamente continuano ad aprirsi nel browser: un’app può gestire solo gli indirizzi con cui è stata creata.

## Notifiche

Quando si apre per la prima volta, l’app ti chiede di consentire le notifiche. Tocca una notifica per aprire il contenuto: un’attività viene mostrata nell’elenco ed evidenziata, la notifica del mattino apre la giornata di oggi in **Calendario**, il briefing del team apre la sezione Attività e una domanda di Fleet apre la relativa attività. Il testo delle attività non passa mai da Apple, Google o dal servizio di The Machine: questi trasmettono solo un messaggio predefinito, come «Un’attività richiede la tua attenzione».

Poi l’app chiede alla tua Machine il titolo dell’attività e il passaggio successivo, per esempio «Rispondi a Sam» con «Invia a Sam: martedì alle 10:00 va bene». La notifica del mattino mostra cosa ti aspetta e l’ora della prima riunione, il briefing del team i primi elementi e un aggiornamento di Fleet cosa è successo. Se non riesce a raggiungere la tua Machine, resta il messaggio predefinito. Su Android viene indicato quante attività ti aspettano, per esempio «Hai 2 attività in sospeso».

Una notifica offre **Posticipa** (fino a domani) e **Segna come fatto**, oltre a **Fallo** per un’attività non ancora iniziata. Puoi usarli dopo aver sbloccato il telefono, senza aprire l’app. L’invio e i passaggi finali aprono sempre l’app. C’è una sola notifica per attività: «In preparazione» diventa «Pronta» e la notifica scompare quando l’attività è completata o posticipata, qui o altrove.

Quando viene completato un passaggio che hai confermato, la notifica mostra **Fatto** e descrive cosa è successo, finché non tocchi **Ho capito** nella sezione Attività. Su iPhone può restare lì fino alla prossima apertura dell’app.

Se disattivi **Testo nelle notifiche** in **Impostazioni**, **Sicurezza**, viene mostrato il messaggio predefinito. Lo stesso vale per una schermata di blocco che nasconde il contenuto delle notifiche. Se non c’è nulla da mostrare, compare «Tocca per aprire». Se il telefono non riesce a raggiungere la tua Machine quando arriva una notifica, i dettagli vengono mostrati quando torna online.

Si applicano le stesse regole delle notifiche push sul web: le preferenze scelte per ogni tipo in [Notifiche](notifications.md), il tuo [orario di lavoro](work-hours.md) e nessuna notifica mentre usi una dashboard.

Ogni telefono con l’app compare in **Impostazioni**, **Notifiche** come **Telefono con l’app**. **Rimuovi** ne disattiva le notifiche. Per riceverle su una Machine installata autonomamente serve The Machine Network; l’app funziona anche senza.

Sul telefono, tocca **Invia una prova** sotto **Questo dispositivo**. Se la prova indica che le notifiche sono disattivate e compare **Attiva**, toccalo per configurare di nuovo questo telefono.

## Siri

Su iPhone e iPad, Siri funziona con The Machine senza bisogno di configurazione. Includi il nome dell’app nella richiesta, per esempio «Aggiungi un’attività in The Machine». Le stesse scorciatoie si trovano nell’app Comandi.

- «Aggiungi un’attività», con le parole che preferisci.
- «Cosa ho in sospeso con qualcuno»: le tue attività e promesse aperte con una persona o un’azienda.
- «Cosa ho promesso»: le tue promesse aperte, a partire da quella con la scadenza più vicina.
- «Posticipa un’attività» (fino a domani) oppure «Segna un’attività come fatta».
- «Invia una bozza», via email, chat o in un documento: Siri mostra e legge il destinatario, l’oggetto, l’intera bozza e i relativi allegati, poi ti chiede conferma. La invia dopo 10 secondi, quindi puoi ancora toccare **Annulla** nella chat dell’attività. Se nel frattempo la bozza è cambiata, Siri legge quella nuova e ti chiede di nuovo conferma. In Attività compare che l’invio è stato approvato con Siri.

Siri funziona solo con il telefono sbloccato. Serve una Machine aggiornata all’ultima versione.

## Notifiche del telefono (Android)

L’app per Android può anche inoltrare le notifiche del telefono alla tua Machine, così i messaggi di qualsiasi app arrivano nelle tue attività. Prima ti spiega come funziona, poi apre le impostazioni di Android per consentire l’accesso alle notifiche. Consulta [Notifiche Android](android.md).

## Registra note di riunione (Android)

Nell’app per Android, tocca **+** in alto e scegli **Registra riunione**. Sullo schermo compare un promemoria per avvisare le persone presenti che stai registrando. La registrazione inizia solo quando tocchi **Avvia registrazione**.

Per aprirla senza entrare nell’app, tieni premuta l’icona di The Machine e tocca **Registra riunione**, oppure aggiungi il riquadro **Registra riunione** alle Impostazioni rapide o alla schermata Home.

La registrazione continua anche a schermo spento o mentre usi un’altra app. La notifica mostra la durata e i comandi **Metti in pausa**, **Riprendi** e **Ferma**. Una chiamata mette in pausa la registrazione, che riprende al termine della chiamata. Puoi registrare fino a 2 ore di audio.

La tua Machine trasforma la registrazione in note di riunione e attività di follow-up, come per una registrazione dall’[orologio](wear-os.md#record-meeting-notes). Se in quel momento c’è una sola riunione in calendario, usa il suo nome per le note. Ogni clip di 30 secondi viene eliminata dal telefono quando la tua Machine la riceve.

All’inizio di una riunione in presenza che hai in calendario, con un’altra persona e senza link video, il telefono chiede **Registrare <meeting>?**. Toccalo per aprire **Registra riunione** con il nome della riunione, poi tocca **Avvia registrazione**. Le note vengono aggiunte alla riunione. Per disattivare la funzione, disattiva **Proponi di registrare le riunioni in presenza** nella stessa schermata.

Se non c’è connessione, la registrazione resta sul telefono e viene inviata quando torni online. In **Registra riunione** compare con le opzioni **Invia ora** e **Scarta**. **Scarta** elimina la registrazione in attesa dal telefono e dall’elenco. Se non è stato possibile eliminarla, resta nell’elenco e puoi riprovare.

Se l’app si chiude durante la registrazione, la parte già registrata viene conservata e inviata.

## Orologio Wear OS

L’app per Android include un’app companion per Wear OS 4 e versioni successive, senza bisogno di un accesso separato. Dal polso puoi usare [Conversazione dal vivo](talk-live.md#on-your-watch) in tutte le sue funzioni, una complicazione, un riquadro e un elenco delle tue attività (**Parla**, **Segna come fatto** e **Posticipa**), oltre alla registrazione delle note di riunione. Consulta [App Wear OS per smartwatch](wear-os.md).

## Condividi con The Machine

In qualsiasi app, tocca Condividi e scegli The Machine. Si apre **Nuova attività** con il testo, il link o i file che hai condiviso. Controlla il contenuto, aggiungi una data se vuoi e aggiungi l’attività. Non viene aggiunto nulla finché non lo confermi.

Su iPhone o iPad, condividi più elementi di seguito e poi apri l’app: li troverai tutti, nell’ordine in cui li hai condivisi. Gli elementi che non entrano in un’unica attività (5 file) vengono aperti alla successiva apertura dell’app.

Puoi condividere anche un singolo file, come una fattura o una lettera. La tua Machine legge il testo di un PDF e completa l’attività con quello che contiene, il passaggio successivo e la relativa data. Il file viene inviato direttamente alla tua Machine e resta lì.

Anche la dashboard installata come app su Android può ricevere contenuti condivisi: scegli la dashboard nel menu di condivisione, come faresti con un’altra app.

Nell’app non vengono mostrati i piani né la fatturazione. In **Impostazioni** resta **Apri l’account**, per eliminare il tuo account.
