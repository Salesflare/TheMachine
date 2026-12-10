---
title: L’app per dispositivi mobili
area: getting-started
summary: The Machine come app su iPhone e Android: notifiche per le tue attività, condivisione con The Machine da qualsiasi app e registrazione delle note delle riunioni su Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: cf4e84522c95ec91
---
L’app per dispositivi mobili apre la tua dashboard personale, con lo stesso account che usi sul web. Scaricala dall’[App Store](https://apps.apple.com/app/id6829875215) per iPhone e iPad o da [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) per Android.

L’attività **Sfrutta al meglio The Machine** in cima alla sezione Attività ti suggerisce di scaricarla. Nel browser del telefono, **Scarica** apre lo store. Se il telefono è impostato per mostrare i siti desktop, vedrai i link a entrambi gli store. Sul computer vedrai un codice QR da scansionare con il telefono e i link a entrambi gli store.

Da qualsiasi telefono, [themachine.computer/app](https://themachine.computer/app) apre lo store giusto. In **Impostazioni**, **App** trovi entrambi gli store in cima, oppure solo quello del telefono se usi un telefono. Sul computer trovi anche l’app desktop per Windows, Mac e Linux: consulta [L’app desktop](desktop-app.md).

## Collega l’app

Su una Machine ospitata, l’app accede con il tuo account. Se la Machine è ospitata autonomamente, apri **Impostazioni**, **App** da un computer: sotto gli store, **Non sei nel Network?** mostra un codice. Installa l’app e scansiona il codice con la fotocamera del telefono oppure inserisci nell’app l’indirizzo che trovi sotto il codice. L’app ti chiede conferma prima di collegarsi e dovrai comunque accedere alla tua Machine.

Selezionando **Accedi con** un servizio in **Connessioni** (Shortcut, Notion, Slack, Zoom e gli altri), si apre la schermata di accesso del telefono. Al termine, torni nell’app e la nuova connessione compare automaticamente in **Connessioni**.

Se l’app non riesce a raggiungere la tua Machine, te lo comunica e riprova automaticamente. Su Mac, l’app riapre anche la pagina quando la finestra torna vuota dopo la sospensione. Riapre anche il messaggio che stavi scrivendo in una chat. Su Mac o su iPad con tastiera, Cmd+R ricarica la pagina.

## I link aprono l’app

Su una Machine ospitata, se apri dal telefono un link alla tua dashboard, questo si apre nell’app. Per esempio, **Apri in The Machine** o **Chat** su un’attività in Todoist, Microsoft To Do o Google Tasks. Si aprono l’attività o la chat corrispondente.

Gli altri link alla tua dashboard, i link alla Machine di un’altra persona e tutti i link senza l’app si aprono nel browser come prima. I link a una Machine ospitata autonomamente continuano ad aprirsi nel browser: un’app può gestire solo gli indirizzi con cui è stata creata.

## Notifiche

Al primo avvio, l’app ti chiede se vuoi consentire le notifiche. Toccane una per aprire ciò a cui si riferisce: un’attività appare nell’elenco evidenziata, la notifica del mattino apre la giornata di oggi in **Calendario**, il riepilogo del team apre Attività e una domanda di Fleet apre la relativa attività. Il testo di un’attività non passa mai attraverso Apple, Google o il servizio di The Machine: questi trasmettono solo un messaggio fisso, come «C’è un’attività che ti aspetta».

Poi l’app chiede alla tua Machine il titolo e il prossimo passo dell’attività, per esempio «Rispondi a Sam» con «Invia a Sam: martedì alle 10:00 va bene». La notifica del mattino mostra cosa ti aspetta e l’orario della prima riunione, il riepilogo del team i primi elementi e un aggiornamento di Fleet cosa è successo. Se non riesce a raggiungere la tua Machine, resta il messaggio fisso. Su Android viene indicato quante attività ti aspettano, per esempio «Hai 2 attività in sospeso».

Una notifica include **Posticipa** (fino a domani) e **Segna come fatto**, oltre a **Fallo** per un’attività non ancora iniziata. Puoi usarli dopo aver sbloccato il telefono, senza aprire l’app. Per inviare o completare i passaggi finali, si apre sempre l’app. C’è una notifica per ogni attività: «In preparazione» diventa «Pronta» e scompare quando l’attività viene completata o posticipata, dall’app o da qualsiasi altro posto.

Quando viene completato un passaggio che hai confermato, la notifica mostra **Fatto** e descrive cosa è successo, finché non tocchi **Ho capito** nella sezione Attività. Su iPhone puoi farlo anche la prossima volta che apri l’app.

Se disattivi **Testo nelle notifiche** in **Impostazioni**, **Sicurezza**, resta il messaggio fisso. Lo stesso vale se la schermata di blocco nasconde il contenuto delle notifiche. Se non può mostrare altro, appare «Tocca per aprire». Se al momento della notifica il telefono non riesce a raggiungere la tua Machine, i dettagli vengono mostrati appena torna online.

Le notifiche seguono le stesse regole delle notifiche push sul web: le preferenze per tipo in [Notifiche](notifications.md), il tuo [orario di lavoro](work-hours.md) e nessuna notifica mentre usi una dashboard.

Ogni telefono con l’app compare in **Impostazioni**, **Notifiche** come **Telefono con l’app**. **Rimuovi** disattiva le notifiche su quel telefono. Per riceverle, una Machine ospitata autonomamente ha bisogno di The Machine Network. L’app funziona anche senza.

## Siri

Su iPhone e iPad, Siri funziona con The Machine senza configurazione. Includi il nome dell’app nella richiesta, per esempio «Aggiungi un’attività in The Machine». Le stesse scorciatoie sono disponibili nell’app Comandi.

- «Aggiungi un’attività», con le parole che preferisci.
- «Cosa è in sospeso con qualcuno»: le tue attività aperte e le promesse fatte a una persona o a un’azienda.
- «Cosa ho promesso»: le tue promesse aperte, dalla scadenza più vicina.
- «Posticipa un’attività» (fino a domani) o «Segna un’attività come fatta».
- «Invia una bozza», via email, chat o in un documento: Siri mostra e legge il destinatario, l’oggetto, l’intera bozza e gli allegati, poi ti chiede conferma. L’invio avviene dopo 10 secondi, quindi puoi ancora toccare **Annulla** nella chat dell’attività. Se nel frattempo la bozza è cambiata, Siri legge quella nuova e ti chiede di nuovo conferma. Nell’attività viene indicato che l’invio è stato approvato con Siri.

Siri funziona solo quando il telefono è sbloccato. Serve una Machine aggiornata all’ultima versione.

## Notifiche del telefono (Android)

L’app Android può anche inoltrare alla tua Machine le notifiche del telefono, così i messaggi di qualsiasi app arrivano nelle tue attività. Prima te lo spiega, poi apre le impostazioni di Android per consentire l’accesso alle notifiche. Consulta [Notifiche Android](android.md).

## Registra le note delle riunioni (Android)

Tieni premuta l’icona di The Machine e tocca **Registra riunione**, oppure aggiungi il riquadro **Registra riunione** alle Impostazioni rapide o il widget alla schermata Home. Un messaggio ti ricorda di informare le persone presenti che stai registrando. La registrazione inizia solo quando tocchi **Avvia registrazione**.

La registrazione continua anche a schermo spento o mentre usi un’altra app. La notifica mostra la durata e i comandi **Metti in pausa**, **Riprendi** e **Ferma**. Una chiamata mette in pausa la registrazione, che riprende al termine della chiamata. Puoi registrare fino a 2 ore di audio.

La tua Machine crea note della riunione e attività di follow-up, proprio come per una registrazione dall’[orologio](wear-os.md#record-meeting-notes). Se nel calendario c’è una sola riunione in quell’orario, usa il titolo della riunione per le note. Ogni clip di 30 secondi viene eliminata dal telefono appena la tua Machine la riceve.

All’inizio di una riunione in presenza nel calendario, con un’altra persona e senza link video, il telefono chiede **Registrare <meeting>?**. Toccalo per aprire **Registra riunione** con il nome della riunione, poi tocca **Avvia registrazione**. Le note vengono associate a quella riunione. Disattiva **Proponi di registrare le riunioni in presenza** nella stessa schermata.

Se non c’è connessione, la registrazione resta sul telefono e viene inviata quando torni online. **Registra riunione** la mostra con le opzioni **Invia ora** e **Scarta**. Se chiudi l’app durante la registrazione, ciò che è stato registrato fino a quel momento viene conservato e inviato.

## Orologio Wear OS

L’app Android include un’app complementare per Wear OS 4 e versioni successive, senza bisogno di accedere separatamente. Dall’orologio puoi usare [Parla dal vivo](talk-live.md#on-your-watch), una complicazione, un riquadro e un elenco delle tue attività (**Talk**, **Segna come fatto** e **Posticipa**), oltre a registrare le note delle riunioni. Consulta [App per smartwatch Wear OS](wear-os.md).

## Condividi con The Machine

In qualsiasi app, tocca Condividi e scegli The Machine. Si apre **Nuova attività** con il testo, il link o i file che hai condiviso. Controlla il contenuto, aggiungi una data se vuoi e aggiungi l’attività. Non viene aggiunto nulla finché non lo fai tu.

Puoi condividere anche solo un file, come una fattura o una lettera. La tua Machine legge il testo di un PDF e compila l’attività: di cosa si tratta, il prossimo passo e la relativa data. Il file viene inviato direttamente alla tua Machine e resta lì.

Anche la dashboard installata come app su Android può ricevere contenuti condivisi: basta selezionarla nel menu di condivisione.

Nell’app non vengono mostrati i piani e la fatturazione. In **Impostazioni** trovi comunque **Apri l’account** per eliminare il tuo account.
