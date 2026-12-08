---
title: L’app mobile
area: getting-started
summary: The Machine come app su iPhone e Android: notifiche per le tue attività e condivisione a The Machine da qualsiasi app.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch
translated: c372d7b1e218a420
---
L’app mobile apre la tua dashboard personale, con lo stesso account che usi sul web. Scaricala dall’[App Store](https://apps.apple.com/app/id6829875215) per iPhone e iPad o da [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) per Android.

L’attività **Sfrutta al meglio The Machine**, in cima ad Attività, te la consiglia. Dal browser del telefono, **Scarica** apre lo store. Se il telefono è impostato per mostrare i siti desktop, vengono mostrati i link a entrambi gli store. Da un computer, appare un codice QR da scansionare con il telefono e i link a entrambi gli store.

Da qualsiasi telefono, [themachine.computer/app](https://themachine.computer/app) apre lo store giusto. In **Impostazioni**, **App** trovi entrambi gli store in cima, oppure solo quello del tuo telefono se lo stai usando. Da un computer trovi anche l’app desktop per Windows, Mac e Linux: vedi [L’app desktop](desktop-app.md).

## Connetti l’app

Su una Machine ospitata, l’app accede con il tuo account. Su una Machine ospitata in autonomia, apri **Impostazioni**, **App** da un computer: sotto gli store, **Non sei nel Network?** mostra un codice. Installa l’app, poi scansiona il codice con la fotocamera del telefono oppure digita nell’app l’indirizzo che vedi sotto. L’app ti chiede conferma prima di connettersi e resta valida la modalità di accesso della tua Machine.

Toccando **Accedi con** un servizio in **Connessioni** (Shortcut, Notion, Slack, Zoom e altri), si apre la schermata di accesso del telefono. Una volta fatto, torni all’app e la nuova connessione appare automaticamente in **Connessioni**.

Quando l’app non riesce a raggiungere la tua Machine, te lo dice e riprova automaticamente. Su Mac, se dopo la sospensione la finestra torna vuota, l’app riapre automaticamente la pagina e ripristina anche il messaggio che stavi scrivendo in una chat. Su Mac o iPad con tastiera, Cmd+R ricarica la pagina.

## I link aprono l’app

Su una Machine ospitata, un link alla tua dashboard apre l’app se la usi sul telefono, per esempio **Apri in The Machine** o **Chat** su un’attività in Todoist, Microsoft To Do o Google Tasks. Si apre l’attività o la relativa chat.

Gli altri link alla tua dashboard, i link alla Machine di qualcun altro e tutti i link senza app si aprono nel browser come prima. I link a una Machine ospitata in autonomia continuano ad aprirsi nel browser: un’app può gestire solo gli indirizzi per cui è stata creata.

## Notifiche

Quando si apre per la prima volta, l’app ti chiede se vuoi consentire le notifiche. Tocca una notifica per aprire il contenuto: un’attività appare nell’elenco, evidenziata; il riepilogo del mattino apre il **Calendario**; il briefing del team apre Attività; una domanda in Fleet apre la relativa attività. Il testo di un’attività non passa mai da Apple, Google o dal servizio di The Machine: questi trasmettono solo una frase fissa, come «C’è un’attività che richiede la tua attenzione».

Poi l’app chiede alla tua Machine il titolo dell’attività e il prossimo passaggio, per esempio «Rispondi a Sam» con «Invia a Sam: martedì alle 10:00 va bene». Il riepilogo del mattino mostra cosa ti aspetta e l’orario della prima riunione; il briefing del team mostra i primi elementi; un aggiornamento di Fleet mostra cosa è successo. Se l’app non riesce a raggiungere la tua Machine, resta visibile la frase fissa. Su Android, indica quante attività ti aspettano, per esempio «2 attività richiedono la tua attenzione».

Una notifica include **Posticipa** (a domani) e **Segna come fatto**, oltre a **Fallo** per un’attività non ancora iniziata. Le azioni funzionano dopo aver sbloccato il telefono, senza aprire l’app. L’invio e i passaggi finali aprono sempre l’app. C’è una notifica per ogni attività: «In preparazione» diventa «Pronta» e scompare quando l’attività è completata o posticipata, dall’app o da qualsiasi altro posto.

Quando viene completato un passaggio che hai confermato, la notifica mostra **Fatto** e il risultato, finché non tocchi **Ho capito** in Attività. Su iPhone puoi farlo anche la prossima volta che apri l’app.

Se disattivi **Testo nelle notifiche** in **Impostazioni**, **Sicurezza**, resta visibile la frase fissa. Lo stesso vale se la schermata di blocco nasconde i contenuti delle notifiche. Se non può mostrare altro, la notifica dice «Tocca per aprire». Se al suo arrivo il telefono non riesce a raggiungere la tua Machine, i dettagli appaiono quando torna online.

Le notifiche seguono le stesse regole delle notifiche push sul web: le preferenze scelte per ogni tipo in [Notifiche](notifications.md), il tuo [orario di lavoro](work-hours.md) e nessuna notifica mentre stai usando una dashboard.

Ogni telefono con l’app appare in **Impostazioni**, **Notifiche** come **Telefono con l’app**. **Rimuovi** disattiva le notifiche per quel telefono. Per riceverle su una Machine ospitata in autonomia serve The Machine Network; l’app funziona anche senza.

## Siri

Su iPhone e iPad, Siri funziona con The Machine senza bisogno di configurazione. Includi il nome dell’app nella richiesta, per esempio «Aggiungi un’attività in The Machine». Le stesse scorciatoie sono disponibili nell’app Comandi Rapidi.

- «Aggiungi un’attività», a parole tue.
- «Cosa ho in sospeso con qualcuno»: le tue attività e promesse aperte con una persona o un’azienda.
- «Cosa ho promesso»: le tue promesse aperte, a partire da quelle con la scadenza più vicina.
- «Posticipa un’attività» (a domani) o «Segna un’attività come fatta».
- «Invia una bozza», via email, chat o in un documento: Siri mostra e legge a chi è destinata, l’oggetto, l’intera bozza e gli allegati, poi ti chiede conferma. La invia dopo 10 secondi, quindi puoi ancora **Annulla**re l’azione nella chat dell’attività. Se nel frattempo la bozza è cambiata, Siri legge quella nuova e ti chiede di nuovo conferma. In Attività risulta che l’invio è stato approvato con Siri.

Siri funziona solo con il telefono sbloccato. Serve una Machine aggiornata all’ultima versione.

## Notifiche del telefono (Android)

L’app Android può anche inoltrare alla tua Machine le notifiche del telefono, così i messaggi di qualsiasi app arrivano alle tue attività. Prima ti spiega come funziona, poi apre le impostazioni di Android per consentire l’accesso alle notifiche. Vedi [Notifiche Android](android.md).

## Orologio Wear OS

L’app Android include un’app complementare per Wear OS 4 e versioni successive, senza bisogno di un accesso separato: [Parla dal vivo](talk-live.md#on-your-watch) dal polso, una complicazione e un riquadro per le tue attività principali (**Parla**, **Segna come fatto** e **Posticipa**) e la registrazione delle note delle riunioni. Vedi [App Wear OS per smartwatch](wear-os.md).

## Condividi con The Machine

In qualsiasi app, tocca Condividi e scegli The Machine. Si apre **Nuova attività** con il testo, il link o i file che hai condiviso. Controlla il contenuto, aggiungi una data se vuoi e crea l’attività. Non viene aggiunto nulla finché non lo confermi.

Basta anche un solo file, per esempio una fattura o una lettera. La tua Machine legge il testo di un PDF e compila l’attività con le informazioni necessarie: di cosa si tratta, il prossimo passaggio e la data. Il file viene inviato direttamente alla tua Machine e resta lì.

Anche la dashboard installata come app su Android può ricevere contenuti condivisi: selezionala nel menu di condivisione come faresti con qualsiasi altra app.

Nell’app non sono visibili i piani e la fatturazione. In **Impostazioni** resta **Apri l’account**, per eliminare il tuo account.
