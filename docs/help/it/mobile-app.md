---
title: L’app mobile
area: getting-started
summary: The Machine come app su iPhone e Android: notifiche per le tue attività, condivisione con The Machine da qualsiasi app e registrazione delle note delle riunioni su Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 14334420eeb12fd6
---
L’app mobile apre la tua dashboard, con lo stesso accesso che usi sul web. Scaricala dall’[App Store](https://apps.apple.com/app/id6829875215) per iPhone e iPad oppure da [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) per Android.

L’attività **Sfrutta al meglio The Machine**, in cima alla sezione Attività, ti suggerisce di scaricarla. Nel browser del telefono, **Scarica** apre lo store. Se il telefono è impostato per mostrare i siti desktop, vengono mostrati i link a entrambi gli store. Sul computer appare un codice QR da scansionare con il telefono e i link a entrambi gli store.

Da qualsiasi telefono, [themachine.computer/app](https://themachine.computer/app) apre lo store giusto. In **Impostazioni**, **App** trovi entrambi gli store in cima oppure, sul telefono, solo lo store corrispondente. Sul computer trovi anche l’app desktop per Windows, Mac e Linux: vedi [L’app desktop](desktop-app.md).

## Connettila

Su una Machine ospitata, l’app accede con il tuo account. Su una Machine ospitata in autonomia, apri **Impostazioni**, **App** da un computer: sotto gli store, **Non sei nel Network?** mostra un codice. Installa l’app, poi scansionalo con la fotocamera del telefono oppure digita nell’app l’indirizzo mostrato sotto il codice. L’app chiede conferma prima di connettersi e resta necessario accedere alla tua Machine.

Su Android, **Esci** in **Impostazioni**, **Account** ti riporta alla schermata di accesso dell’app.

Selezionando **Accedi con** un servizio in **Connessioni** (Shortcut, Notion, Slack, Zoom e gli altri), si apre la schermata di accesso del telefono. Una volta terminato, torni all’app e la nuova connessione appare automaticamente in **Connessioni**.

Quando l’app non riesce a raggiungere la tua Machine, te lo dice e riprova automaticamente. Su Mac, quando la finestra si riapre vuota dopo la sospensione, l’app ricarica automaticamente la pagina e ripristina anche il messaggio che stavi scrivendo in chat. Su Mac o iPad con tastiera, premi Cmd+R per ricaricare la pagina.

## I link aprono l’app

Su una Machine ospitata, un link alla tua dashboard si apre nell’app se lo tocchi dal telefono, per esempio **Apri in The Machine** o **Chat** su un’attività in Todoist, Microsoft To Do o Google Tasks. Si apre l’attività o la relativa chat.

Anche il link **Apri in The Machine** nel testo di una copia di TickTick apre l’attività nell’app.

Gli altri link alla tua dashboard, quelli alla Machine di qualcun altro e tutti i link che non hanno l’app si aprono nel browser come prima. I link di una Machine ospitata in autonomia continuano ad aprirsi nel browser: un’app può gestire solo gli indirizzi per cui è stata creata.

## Notifiche

La prima volta che si apre, l’app chiede l’autorizzazione a inviare notifiche. Tocca una notifica per aprire ciò a cui si riferisce: un’attività viene mostrata nell’elenco ed evidenziata, la notifica del mattino apre la giornata di oggi nel **Calendario**, il riepilogo del team apre Attività e una domanda di Fleet apre la relativa attività. Il testo delle attività non passa mai da Apple, Google o dal servizio di The Machine: questi trasmettono solo un messaggio fisso, come «C’è un’attività che richiede il tuo intervento».

Poi l’app chiede alla tua Machine il titolo e il prossimo passo dell’attività, per esempio «Rispondi a Sam» con «Invia a Sam: martedì alle 10:00 va bene». La notifica del mattino riporta ciò che ti aspetta e l’orario della prima riunione, il riepilogo del team i primi elementi e un aggiornamento di Fleet ciò che è successo. Se non riesce a raggiungere la tua Machine, resta il messaggio fisso. Su Android indica quante attività ti aspettano, per esempio «Ci sono 2 attività che richiedono il tuo intervento».

Una notifica include **Posticipa** (fino a domani) e **Segna come fatto**, oltre a **Fallo** per un’attività non ancora iniziata. Puoi usarli dopo aver sbloccato il telefono, senza aprire l’app. Per inviare o completare i passaggi finali si apre sempre l’app. C’è una notifica per ogni attività: «In preparazione» diventa «Pronta» e la notifica scompare quando l’attività viene completata o posticipata, dall’app o da qualsiasi altro posto.

Quando viene completato un passaggio che hai confermato, la notifica mostra **Fatto** e indica cos’è successo, finché non tocchi **Ho capito** in Attività. Su iPhone puoi farlo anche la prossima volta che apri l’app.

Se disattivi **Testo nelle notifiche** in **Impostazioni**, **Sicurezza**, viene mostrato il messaggio fisso. Lo stesso vale per una schermata di blocco che nasconde il contenuto delle notifiche. Quando non può mostrare altro, compare il messaggio «Tocca per aprire». Se il telefono non riesce a raggiungere la tua Machine quando arriva una notifica, ne mostra i dettagli appena torna online.

Si applicano le stesse regole delle notifiche push sul web: le preferenze scelte per ogni tipo in [Notifiche](notifications.md), il tuo [orario di lavoro](work-hours.md) e nessuna notifica mentre stai usando una dashboard.

Ogni telefono con l’app compare in **Impostazioni**, **Notifiche** come **Telefono con l’app**. **Rimuovi** interrompe l’invio delle notifiche a quel telefono. Per riceverle su una Machine ospitata in autonomia serve The Machine Network; l’app funziona anche senza.

Sul telefono, tocca **Invia una prova** sotto **Questo dispositivo**. Se la prova indica che le notifiche sono disattivate e compare **Attiva**, toccalo per configurare di nuovo il telefono.

## Siri

Su iPhone e iPad, Siri funziona con The Machine senza bisogno di configurazione. Includi il nome dell’app nella richiesta, per esempio «Aggiungi un’attività in The Machine». Le stesse scorciatoie sono disponibili nell’app Comandi.

- «Aggiungi un’attività», a modo tuo.
- «Cosa è in sospeso con qualcuno»: le tue attività aperte e le promesse fatte a una persona o a un’azienda.
- «Cosa ho promesso»: le tue promesse aperte, dalla scadenza più vicina.
- «Posticipa un’attività» (fino a domani) oppure «Segna un’attività come fatta».
- «Invia una bozza», via email, chat o in un documento: Siri mostra e legge a chi è destinata, l’oggetto, tutta la bozza e gli allegati, poi ti chiede conferma. L’invio avviene dopo 10 secondi, così puoi ancora toccare **Annulla** nella chat dell’attività. Se nel frattempo la bozza è cambiata, Siri legge quella nuova e ti chiede di nuovo conferma. Nell’attività viene indicato che l’invio è stato approvato con Siri.

Siri funziona solo quando il telefono è sbloccato. Serve una Machine aggiornata all’ultima versione.

## Le notifiche del telefono (Android)

L’app Android può anche inoltrare alla tua Machine le notifiche del telefono, così i messaggi di qualsiasi app arrivano tra le tue attività. Prima ti spiega come funziona, poi apre le impostazioni di Android per consentire l’accesso alle notifiche. Vedi [Notifiche Android](android.md).

## Registra le note di una riunione (Android)

Nell’app Android, tocca **+** in alto e scegli **Registra riunione**. Una schermata ti ricorda di avvisare le persone presenti che stai registrando. La registrazione inizia solo quando tocchi **Avvia registrazione**.

Per aprirla senza passare dall’app, tieni premuta l’icona di The Machine e tocca **Registra riunione**, oppure aggiungi il riquadro **Registra riunione** alle Impostazioni rapide o il widget alla schermata Home.

La registrazione continua anche a schermo spento o mentre usi un’altra app. La notifica mostra la durata e i comandi **Metti in pausa**, **Riprendi** e **Ferma**. Una chiamata mette in pausa la registrazione, che riprende al termine della chiamata. Puoi registrare fino a 2 ore di audio.

La tua Machine trasforma la registrazione in note della riunione e attività di follow-up, come per una registrazione dall’[orologio](wear-os.md#record-meeting-notes). Se in quel momento c’è esattamente una riunione in calendario, le note prendono il nome di quella riunione. Ogni clip di 30 secondi viene eliminata dal telefono quando la tua Machine la riceve.

All’inizio di una riunione in presenza nel calendario, se c’è un’altra persona e non è presente un link video, il telefono chiede **Registrare <meeting>?**. Toccalo per aprire **Registra riunione** con il nome della riunione, poi tocca **Avvia registrazione**. Le note vengono aggiunte alla riunione. Disattiva **Proponi di registrare le riunioni in presenza** nella stessa schermata.

Se non c’è connessione, la registrazione resta sul telefono e viene inviata quando torni online. In **Registra riunione** compare con le opzioni **Invia ora** e **Scarta**. **Scarta** rimuove la registrazione in attesa dal telefono e dall’elenco. Se non è stato possibile rimuoverla, resta nell’elenco e puoi riprovare.

Se chiudi l’app durante la registrazione, la parte registrata fino a quel momento viene conservata e inviata.

## Orologio Wear OS

L’app Android include un’app complementare per Wear OS 4 e versioni successive, senza bisogno di accedere separatamente: [Parla dal vivo](talk-live.md#on-your-watch) dal polso, una complicazione, un riquadro e un elenco delle tue attività (**Parla**, **Segna come fatto** e **Posticipa**), oltre alla registrazione delle note delle riunioni. Vedi [App per smartwatch Wear OS](wear-os.md).

## Condividi con The Machine

In qualsiasi app, tocca Condividi e scegli The Machine. Si apre **Nuova attività** con il testo, il link o i file che hai condiviso. Controlla i contenuti, aggiungi una data se vuoi, poi aggiungi l’attività. Non viene aggiunto nulla finché non lo confermi.

Puoi condividere anche solo un file, come una fattura o una lettera. La tua Machine legge il testo di un PDF e compila l’attività: di cosa si tratta, qual è il prossimo passo e la relativa data. Il file viene inviato direttamente alla tua Machine e resta lì.

Anche la dashboard installata come app su Android può ricevere contenuti condivisi: selezionala nel menu di condivisione allo stesso modo.

Nell’app non vengono mostrati piani e pagamenti. In **Impostazioni** resta disponibile **Apri l’account**, per eliminare il tuo account.
