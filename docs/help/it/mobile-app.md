---
title: L’app per dispositivi mobili
area: getting-started
summary: The Machine come app su iPhone e Android: notifiche per le tue attività e condivisione a The Machine da qualsiasi app.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice
translated: aaa455a08eb6dd9d
---
L’app per dispositivi mobili apre la tua dashboard personale, con l’accesso effettuato come sul web. Scaricala dall’[App Store](https://apps.apple.com/app/id6829875215) per iPhone e iPad oppure da [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) per Android.

L’attività **Sfrutta al meglio The Machine**, in cima ad Attività, la consiglia. Dal browser del telefono, **Scarica** apre lo store. Se il telefono è impostato per mostrare i siti desktop, mostra i link a entrambi gli store. Sul computer mostra un codice QR da scansionare con il telefono e i link a entrambi gli store.

Da qualsiasi telefono, [themachine.computer/app](https://themachine.computer/app) apre lo store giusto. In **Impostazioni**, **App** trovi entrambi gli store in cima, oppure solo quello del tuo telefono se stai usando un telefono. Sul computer trovi anche l’app desktop per Windows, Mac e Linux: vedi [L’app desktop](desktop-app.md).

## Collegala

Su una Machine ospitata, l’app accede con il tuo account. Su una Machine ospitata in autonomia, apri **Impostazioni**, **App** da un computer: sotto gli store, **Non sei nel Network?** mostra un codice. Installa l’app, poi scansiona il codice con la fotocamera del telefono oppure inserisci nell’app l’indirizzo mostrato sotto. Prima di collegarsi, l’app ti chiede conferma. L’accesso alla tua Machine resta comunque necessario.

Selezionando **Accedi con** un servizio in **Connessioni** (Shortcut, Notion, Slack, Zoom e gli altri), si apre la schermata di accesso del telefono. Al termine, torni all’app e la nuova connessione compare automaticamente in **Connessioni**.

Se l’app non riesce a raggiungere la tua Machine, te lo comunica e riprova automaticamente. Su Mac, l’app riapre anche la pagina automaticamente se la finestra torna vuota dopo la sospensione, insieme al messaggio che stavi scrivendo in una chat. Su Mac o iPad con tastiera, Cmd+R ricarica la pagina.

## Notifiche

La prima volta che si apre, l’app chiede di consentire le notifiche. Toccane una per aprire ciò a cui si riferisce: un’attività appare nell’elenco, evidenziata; la notifica del mattino apre oggi nel **Calendario**; il riepilogo del team apre Attività; una domanda di Fleet apre la relativa attività. Il testo di un’attività non passa mai da Apple, Google o dal servizio di The Machine. Questi trasmettono solo una frase fissa, come «Un’attività ha bisogno di te».

Poi l’app chiede alla tua Machine il titolo dell’attività e il prossimo passaggio, per esempio «Rispondi a Sam» con «Invia a Sam: martedì alle 10:00 va bene». La notifica del mattino mostra cosa ti aspetta e l’orario della prima riunione, il riepilogo del team i primi elementi e un aggiornamento di Fleet cosa è successo. Se non riesce a raggiungere la tua Machine, resta visibile la frase fissa. Su Android indica quante attività ti aspettano, per esempio «2 attività hanno bisogno di te».

Una notifica include **Posticipa** (fino a domani) e **Segna come fatto**, oltre a **Fallo** per un’attività non ancora iniziata. Queste opzioni funzionano dopo aver sbloccato il telefono, senza aprire l’app. L’invio e i passaggi finali aprono sempre l’app. C’è una sola notifica per attività: «In preparazione» diventa «Pronta» e la notifica scompare quando l’attività viene completata o posticipata, qui o altrove.

Quando viene eseguito un passaggio che hai confermato, la notifica mostra **Fatto** e descrive cosa è successo, finché non tocchi **Ho capito** in Attività. Su iPhone puoi farlo anche la prossima volta che apri l’app.

Se disattivi **Testo nelle notifiche** in **Impostazioni**, **Sicurezza**, resta visibile la frase fissa. Lo stesso vale per una schermata di blocco che nasconde il contenuto delle notifiche. Se non c’è nulla che possa mostrare, compare «Tocca per aprire». Se quando arriva una notifica il telefono non riesce a raggiungere la tua Machine, i dettagli vengono mostrati appena torna online.

Le notifiche seguono le stesse regole delle notifiche push sul web: le preferenze per ogni tipo in [Notifiche](notifications.md), il tuo [orario di lavoro](work-hours.md) e nessuna notifica mentre usi una dashboard.

Ogni telefono con l’app compare in **Impostazioni**, **Notifiche**, alla voce **Telefono con l’app**. **Rimuovi** disattiva le notifiche per quel telefono. Per ricevere notifiche su una Machine ospitata in autonomia serve The Machine Network. L’app funziona anche senza.

## Siri

Su iPhone e iPad, Siri funziona con The Machine senza bisogno di configurazione. Includi il nome dell’app nella richiesta, per esempio «Aggiungi un’attività in The Machine». Le stesse scorciatoie sono disponibili nell’app Comandi.

- «Aggiungi un’attività», con parole tue.
- «Cosa è in sospeso con qualcuno»: le tue attività aperte e le promesse fatte a una persona o a un’azienda.
- «Cosa ho promesso»: le tue promesse aperte, dalla scadenza più vicina.
- «Posticipa un’attività» (fino a domani) oppure «Segna un’attività come fatta».
- «Invia una bozza» via email, chat o in un documento: Siri mostra e legge a chi è destinata, l’oggetto, l’intera bozza e i relativi allegati, poi ti chiede di confermare. L’invio parte dopo 10 secondi, quindi puoi ancora **Annulla** nella chat dell’attività. Se nel frattempo la bozza è cambiata, Siri legge quella nuova e ti chiede di nuovo conferma. In Attività compare che hai approvato con Siri.

Siri funziona solo se il telefono è sbloccato. Serve una Machine aggiornata all’ultima versione.

## Notifiche del telefono (Android)

L’app Android può anche inoltrare alla tua Machine le notifiche del telefono, così i messaggi di qualsiasi app arrivano nelle tue attività. Prima te lo spiega, poi apre le impostazioni di Android per consentire l’accesso alle notifiche. Vedi [Notifiche Android](android.md).

## Condividi con The Machine

In qualsiasi app, tocca Condividi e seleziona The Machine. Si apre una **Nuova attività** con il testo, il link o i file che hai condiviso. Controllala, aggiungi una data se vuoi e aggiungila. Non viene aggiunto nulla finché non lo confermi.

Puoi condividere anche solo un file, come una fattura o una lettera. La tua Machine legge il testo di un PDF e compila l’attività: di cosa si tratta, il prossimo passaggio e la data. Il file viene inviato direttamente alla tua Machine e resta lì.

Puoi condividere anche con la dashboard installata come app su Android: selezionala allo stesso modo nel menu di condivisione.

Nell’app non sono visibili i piani e la fatturazione. In **Impostazioni** resta disponibile **Apri l’account**, per eliminare il tuo account.
