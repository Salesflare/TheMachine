---
title: L’app per dispositivi mobili
area: getting-started
summary: The Machine come app su iPhone e Android: notifiche per le tue attività e condivisione di contenuti a The Machine da qualsiasi app.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch
translated: 889ad986b1f8da56
---
L’app per dispositivi mobili apre la tua dashboard personale, con lo stesso accesso che usi sul web. Scaricala dall’[App Store](https://apps.apple.com/app/id6829875215) per iPhone e iPad o da [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) per Android.

L’attività **Sfrutta al meglio The Machine** in cima alla sezione Attività ti suggerisce di scaricarla. Nel browser del telefono, **Scarica** apre lo store. Se il telefono è impostato per mostrare i siti desktop, vengono mostrati entrambi i link agli store. Sul computer viene mostrato un codice QR da scansionare con il telefono e i link a entrambi gli store.

Su qualsiasi telefono, [themachine.computer/app](https://themachine.computer/app) apre lo store giusto. In **Impostazioni**, **App** trovi entrambi gli store in cima, oppure solo quello del telefono se usi un telefono. Sul computer trovi anche l’app desktop per Windows, Mac e Linux: vedi [L’app desktop](desktop-app.md).

## Connetti l’app

Su una Machine ospitata, l’app accede con il tuo account. Su una Machine ospitata autonomamente, apri **Impostazioni**, **App** da un computer: sotto gli store, **Non sei nel Network?** mostra un codice. Installa l’app, poi scansionalo con la fotocamera del telefono oppure digita nell’app l’indirizzo che trovi sotto il codice. L’app ti chiede conferma prima di connettersi e resta valida la procedura di accesso della tua Machine.

**Accedi con** un servizio in **Connessioni** (Shortcut, Notion, Slack, Zoom e gli altri) per aprire la schermata di accesso sul telefono. Una volta effettuato l’accesso, torni nell’app e la nuova connessione compare automaticamente in **Connessioni**.

Quando l’app non riesce a raggiungere la tua Machine, te lo dice e riprova automaticamente. Su Mac, l’app riapre automaticamente anche la pagina se la finestra torna vuota dopo la sospensione, insieme al messaggio che stavi scrivendo in una chat. Su Mac o iPad con tastiera, Cmd+R ricarica la pagina.

## I link aprono l’app

Su una Machine ospitata, un link alla tua dashboard apre l’app se lo tocchi dal telefono, per esempio **Apri in The Machine** o **Chat** su un’attività in Todoist, Microsoft To Do o Google Tasks. Si apre l’attività o la relativa chat.

Gli altri link alla tua dashboard, quelli alla Machine di qualcun altro e qualsiasi link senza l’app si aprono nel browser come prima. I link di una Machine ospitata autonomamente continuano ad aprirsi nel browser: un’app può gestire solo gli indirizzi per cui è stata creata.

## Notifiche

Al primo avvio, l’app ti chiede se vuoi consentire le notifiche. Toccane una per aprire il contenuto: un’attività appare nell’elenco, evidenziata; la notifica del mattino apre la giornata in **Calendario**; il briefing del team apre la sezione Attività; una domanda di Fleet apre la relativa attività. Nessun testo di un’attività passa da Apple, Google o dal servizio di The Machine: trasmettono solo una frase fissa, come «C’è un’attività che ti aspetta».

L’app chiede poi alla tua Machine il titolo dell’attività e il prossimo passaggio, per esempio «Rispondi a Sam» con «Scrivi a Sam: martedì alle 10:00 va bene». La notifica del mattino mostra le attività in attesa e l’ora della prima riunione; il briefing del team mostra i primi elementi; un aggiornamento di Fleet mostra cosa è successo. Se non riesce a raggiungere la tua Machine, resta la frase fissa. Su Android indica quante attività sono in attesa, per esempio «Hai 2 attività che ti aspettano».

Una notifica offre **Posticipa** (fino a domani) e **Segna come fatto**, oltre a **Fallo** per un’attività non ancora iniziata. Puoi usarli dopo aver sbloccato il telefono, senza aprire l’app. L’invio e i passaggi finali aprono sempre l’app. C’è una notifica per ogni attività: «In preparazione» diventa «Pronta» e scompare quando l’attività è completata o posticipata, qui o altrove.

Quando un passaggio che hai confermato viene eseguito, la notifica mostra **Fatto** e cosa è successo, finché non tocchi **Ho capito** nella sezione Attività. Su iPhone puoi farlo anche la prossima volta che apri l’app.

Se disattivi **Testo nelle notifiche** in **Impostazioni**, **Sicurezza**, resta visibile la frase fissa. Lo stesso vale per una schermata di blocco che nasconde il contenuto delle notifiche. Quando non può mostrare altro, compare «Tocca per aprire». Se al momento della ricezione il telefono non riesce a raggiungere la tua Machine, i dettagli vengono mostrati quando torna online.

Seguono le stesse regole delle notifiche push sul web: le preferenze che hai scelto per ogni tipo in [Notifiche](notifications.md), il tuo [orario di lavoro](work-hours.md) e nessuna notifica mentre usi una dashboard.

Ogni telefono con l’app compare in **Impostazioni**, **Notifiche** come **Telefono con l’app**. **Rimuovi** ne interrompe le notifiche. Per le notifiche di una Machine ospitata autonomamente serve The Machine Network; l’app funziona anche senza.

## Siri

Su iPhone e iPad, Siri funziona con The Machine senza bisogno di configurazione. Includi il nome dell’app nella richiesta, per esempio «Aggiungi un’attività in The Machine». Le stesse scorciatoie sono disponibili nell’app Comandi.

- «Aggiungi un’attività», con parole tue.
- «Cosa c’è di aperto con qualcuno»: le tue attività aperte e le promesse con una persona o un’azienda.
- «Cosa ho promesso»: le tue promesse aperte, a partire da quella con la scadenza più vicina.
- «Posticipa un’attività» (fino a domani) oppure «Segna un’attività come fatta».
- «Invia una bozza», via email, chat o in un documento: Siri mostra e legge a chi è indirizzata, l’oggetto, l’intera bozza e gli allegati, poi ti chiede conferma. L’invio parte dopo 10 secondi, quindi puoi ancora toccare **Annulla** nella chat dell’attività. Se nel frattempo la bozza è cambiata, Siri legge quella nuova e ti chiede di nuovo conferma. In Attività compare che hai approvato con Siri.

Siri funziona solo se il telefono è sbloccato. Serve una Machine aggiornata all’ultima versione.

## Notifiche del telefono (Android)

L’app per Android può anche inoltrare alla tua Machine le notifiche del telefono, così i messaggi di qualsiasi app arrivano nelle tue attività. Prima ti spiega come funziona, poi apre le impostazioni di Android per consentire l’accesso alle notifiche. Vedi [Notifiche Android](android.md).

## Orologio Wear OS

L’app per Android include un’app complementare per Wear OS 4 e versioni successive, senza bisogno di accedere separatamente: [Parla dal vivo](talk-live.md#on-your-watch) completo dal polso, una complicazione, un riquadro e un elenco delle tue attività (**Talk**, **Segna come fatto** e **Posticipa**), oltre alla registrazione delle note delle riunioni. Vedi [App per smartwatch Wear OS](wear-os.md).

## Condividi con The Machine

In qualsiasi app, tocca Condividi e scegli The Machine. Si apre una **Nuova attività** con il testo, il link o i file che hai condiviso. Controllala, aggiungi una data se vuoi e poi aggiungila. Non viene aggiunto nulla prima che tu lo faccia.

Basta anche un solo file, per esempio una fattura o una lettera. La tua Machine legge il testo di un PDF e compila l’attività: di cosa si tratta, il passaggio successivo e la data. Il file viene inviato direttamente alla tua Machine e resta lì.

Anche la dashboard installata come app su Android può ricevere contenuti condivisi: selezionala nel menu di condivisione come faresti con qualsiasi altra app.

Nell’app non vengono mostrati i piani e la fatturazione. In **Impostazioni** resta **Apri l’account**, da cui puoi eliminare il tuo account.
