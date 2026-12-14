---
title: L’app mobile
area: getting-started
summary: The Machine come app su iPhone e Android: notifiche per le tue attività, condivisione da qualsiasi app a The Machine e registrazione delle riunioni su Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 1586c461a2262791
---
L’app mobile apre la tua dashboard personale, con lo stesso account che usi sul web. Scaricala dall’[App Store](https://apps.apple.com/app/id6829875215) per iPhone e iPad o da [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) per Android.

L’attività **Sfrutta al meglio The Machine**, in cima ad Attività, ti suggerisce di scaricarla. Se usi il browser del telefono, **Scarica** apre lo store. Se il telefono è impostato per mostrare i siti desktop, vedrai i link a entrambi gli store. Sul computer, vedrai un codice QR da scansionare con il telefono e i link a entrambi gli store.

Da qualsiasi telefono, [themachine.computer/app](https://themachine.computer/app) apre lo store giusto. In **Impostazioni**, **App** trovi entrambi gli store in cima, oppure solo quello del telefono se usi un telefono. Sul computer trovi anche l’app desktop per Windows, Mac e Linux: vedi [L’app desktop](desktop-app.md).

## Connettila

Su una Machine ospitata, l’app accede con il tuo account. Su una Machine ospitata in autonomia, apri **Impostazioni**, **App** da un computer: sotto gli store, **Non sei nel Network?** mostra un codice. Installa l’app e poi scansiona il codice con la fotocamera del telefono, oppure digita nell’app l’indirizzo che vedi sotto. L’app ti chiede conferma prima di connettersi e resta valido l’accesso alla tua Machine.

Su Android, **Esci** in **Impostazioni**, **Account** ti riporta alla schermata di accesso dell’app.

Selezionando **Accedi con** un servizio in **Connessioni** (Shortcut, Notion, Slack, Zoom e gli altri), si apre la schermata di accesso del telefono. Una volta terminato, torni all’app e la nuova connessione compare automaticamente in **Connessioni**.

Quando l’app non riesce a raggiungere la tua Machine, te lo comunica e riprova da sola. Su Mac, l’app riapre anche la pagina automaticamente se la finestra torna vuota dopo la sospensione; con la pagina torna anche il messaggio che stavi scrivendo in una chat. Su Mac o iPad con tastiera, Cmd+R ricarica la pagina.

## I link aprono l’app

Su una Machine ospitata, se apri dal telefono un link alla tua dashboard, il link si apre nell’app. Per esempio, **Apri in The Machine** o **Chat** su un’attività in Todoist, Microsoft To Do o Google Tasks. Si apre l’attività o la relativa chat.

Gli altri link alla tua dashboard, i link alla Machine di qualcun altro e tutti i link senza l’app si aprono nel browser come prima. I link a una Machine ospitata in autonomia continuano ad aprirsi nel browser: un’app può gestire solo gli indirizzi per cui è stata creata.

## Notifiche

Quando si apre per la prima volta, l’app chiede il permesso di inviare notifiche. Tocca una notifica per aprire ciò a cui si riferisce: un’attività appare nell’elenco, evidenziata; il riepilogo del mattino apre la giornata di oggi in **Calendario**; il briefing del team apre Attività; una domanda di Fleet apre la relativa attività. Apple, Google e il servizio di The Machine non ricevono il testo delle attività: trasmettono solo un messaggio standard, come «Un’attività ha bisogno di te».

L’app chiede poi alla tua Machine il titolo e il prossimo passaggio dell’attività, per esempio «Rispondi a Sam» con «Invia a Sam: martedì alle 10:00 va bene». Il riepilogo del mattino indica gli impegni in programma e l’orario della prima riunione; il briefing del team mostra le prime voci; un aggiornamento di Fleet spiega cos’è successo. Se l’app non riesce a raggiungere la tua Machine, resta il messaggio standard. Su Android, indica quante attività ti aspettano, per esempio «2 attività hanno bisogno di te».

Una notifica include **Posticipa** (fino a domani) e **Segna come fatto**, oltre a **Fallo** per un’attività non ancora iniziata. Puoi usarli dopo aver sbloccato il telefono, senza aprire l’app. L’invio e i passaggi finali aprono sempre l’app. C’è una sola notifica per attività: «In preparazione» diventa «Pronta» e la notifica scompare quando l’attività è completata o posticipata, dall’app o da un altro dispositivo.

Quando un passaggio che hai confermato viene completato, la notifica mostra **Fatto** e indica cos’è successo, finché non tocchi **Ho capito** in Attività. Su iPhone puoi farlo anche la prossima volta che apri l’app.

Se disattivi **Testo nelle notifiche** in **Impostazioni**, **Sicurezza**, resta visibile solo il messaggio standard. Lo stesso vale per una schermata di blocco che nasconde il contenuto delle notifiche. Se non c’è nulla da mostrare, appare il messaggio «Tocca per aprire». Se il telefono non riesce a raggiungere la tua Machine quando arriva una notifica, ne mostra i dettagli appena torna online.

Le notifiche seguono le stesse regole delle notifiche push sul web: le tue preferenze per tipo in [Notifiche](notifications.md), il tuo [orario di lavoro](work-hours.md) e nessuna notifica mentre usi una dashboard.

Ogni telefono con l’app compare in **Impostazioni**, **Notifiche** come **Telefono con l’app**. **Rimuovi** ne disattiva le notifiche. Per riceverle su una Machine ospitata in autonomia serve The Machine Network; l’app funziona anche senza.

Sul telefono, tocca **Invia una prova** sotto **Questo dispositivo**. Se il messaggio di prova indica che le notifiche sono disattivate e compare **Attiva**, toccalo per configurare di nuovo questo telefono.

## Siri

Su iPhone e iPad, Siri funziona con The Machine senza bisogno di configurazione. Pronuncia il nome dell’app nella richiesta, per esempio «Aggiungi un’attività in The Machine». Le stesse scorciatoie sono disponibili nell’app Comandi rapidi.

- «Aggiungi un’attività», con le parole che preferisci.
- «Cosa ho in sospeso con qualcuno»: le tue attività aperte e le promesse fatte a una persona o a un’azienda.
- «Cosa ho promesso»: le promesse ancora aperte, dalla scadenza più vicina.
- «Posticipa un’attività» (fino a domani) o «Segna un’attività come fatta».
- «Invia una bozza» via email, chat o in un documento: Siri mostra e legge il destinatario, l’oggetto, la bozza completa e gli allegati, poi ti chiede conferma. L’invio avviene dopo 10 secondi, quindi puoi ancora toccare **Annulla** nella chat dell’attività. Se nel frattempo la bozza è cambiata, Siri legge la nuova versione e ti chiede di nuovo conferma. In Attività è indicato che hai approvato con Siri.

Siri funziona solo con il telefono sbloccato. Serve una Machine aggiornata all’ultima versione.

## Notifiche del telefono (Android)

L’app Android può anche inoltrare alla tua Machine le notifiche del telefono, così i messaggi di qualsiasi app arrivano tra le tue attività. Prima ti spiega come funziona, poi apre le impostazioni di Android per consentire l’accesso alle notifiche. Vedi [Notifiche Android](android.md).

## Registra le note della riunione (Android)

Nell’app Android, tocca **+** in alto e scegli **Registra riunione**. Una schermata ti ricorda di avvisare le persone presenti che stai registrando. La registrazione inizia solo quando tocchi **Avvia registrazione**.

Per aprire la funzione senza entrare nell’app, tieni premuta l’icona di The Machine e tocca **Registra riunione**, oppure aggiungi il riquadro **Registra riunione** alle Impostazioni rapide o il widget alla schermata Home.

La registrazione continua anche a schermo spento o mentre usi un’altra app. La notifica mostra la durata, **Metti in pausa** o **Riprendi**, e **Ferma**. Una chiamata mette la registrazione in pausa; riprende al termine della chiamata. Puoi registrare fino a 2 ore di audio.

La tua Machine trasforma la registrazione in note della riunione e attività di follow-up, come per una registrazione dall’[orologio](wear-os.md#record-meeting-notes). Se nell’orario della riunione c’è esattamente una riunione in calendario, usa il suo nome per le note. Ogni clip di 30 secondi viene eliminata dal telefono dopo che la tua Machine l’ha ricevuta.

All’inizio di una riunione in presenza segnata in calendario, con un’altra persona e senza link video, il telefono chiede **Registrare <meeting>?**. Toccalo per aprire **Registra riunione** con il nome della riunione, poi tocca **Avvia registrazione**. Le note vengono associate a quella riunione. Nella stessa schermata, disattiva **Proponi di registrare le riunioni in presenza**.

Se non c’è connessione, la registrazione resta sul telefono e viene inviata quando torni online. **Registra riunione** la mostra con le opzioni **Invia ora** e **Scarta**. **Scarta** elimina la registrazione in attesa dal telefono e dall’elenco. Se non è stato possibile eliminarla, resta nell’elenco per consentirti di riprovare.

Se chiudi l’app durante la registrazione, la parte già registrata viene salvata e inviata.

## Orologio Wear OS

L’app Android include un’app complementare per Wear OS 4 e versioni successive, senza bisogno di un accesso separato: [Parla dal vivo](talk-live.md#on-your-watch) completo dal polso, una complicazione, un riquadro e un elenco delle tue attività (**Talk**, **Segna come fatto** e **Posticipa**), oltre alla registrazione delle note delle riunioni. Vedi [App per smartwatch Wear OS](wear-os.md).

## Condividi con The Machine

In qualsiasi app, tocca Condividi e scegli The Machine. Si apre **Nuova attività** con il testo, il link o i file che hai condiviso. Controlla l’attività, aggiungi una data se vuoi e poi aggiungila. Non viene aggiunto nulla finché non lo fai.

Puoi condividere anche un singolo file, per esempio una fattura o una lettera. La tua Machine legge il testo di un PDF e compila l’attività: di cosa si tratta, il prossimo passaggio e la relativa data. Il file viene inviato direttamente alla tua Machine e resta lì.

Anche la dashboard installata come app su Android può ricevere contenuti condivisi: selezionala nella schermata di condivisione come faresti con qualsiasi altra app.

Piani e fatturazione non sono visibili nell’app. In **Impostazioni** resta **Apri l’account**, che ti permette di eliminare l’account.
