---
title: L’app mobile
area: getting-started
summary: The Machine come app su iPhone e Android: notifiche per le tue attività e condivisione di contenuti con The Machine da qualsiasi app.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice
translated: 3c7e0bfcc2f0c290
---
L’app mobile apre la tua dashboard, con lo stesso account che usi sul web. Scaricala dall’[App Store](https://apps.apple.com/app/id6829875215) per iPhone e iPad o da [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) per Android.

L’attività **Sfrutta al meglio The Machine**, in cima ad Attività, ti suggerisce di scaricarla. Nel browser del telefono, **Scarica** apre lo store. Se il telefono è impostato per mostrare i siti desktop, compaiono i link a entrambi gli store. Sul computer compare un codice QR da scansionare con il telefono e i link a entrambi gli store.

Da qualsiasi telefono, [themachine.computer/app](https://themachine.computer/app) apre lo store giusto. In **Impostazioni**, **App** trovi entrambi gli store in cima, oppure solo quello del tuo telefono se lo stai usando. Sul computer trovi anche l’app desktop per Windows, Mac e Linux: vedi [L’app desktop](desktop-app.md).

## Connetti l’app

Su una Machine ospitata, l’app accede con il tuo account. Su una Machine ospitata autonomamente, apri **Impostazioni**, **App** da un computer: sotto gli store, **Non sei nel Network?** mostra un codice. Installa l’app, poi scansiona il codice con la fotocamera del telefono oppure inserisci nell’app l’indirizzo che compare sotto. L’app ti chiede conferma prima di connettersi e resta valido l’accesso richiesto dalla tua Machine.

**Accedi con** un servizio in **Connessioni** (Shortcut, Notion, Slack, Zoom e gli altri) apre la schermata di accesso del telefono. Quando hai finito, torni all’app e la nuova connessione compare automaticamente in **Connessioni**.

Se l’app non riesce a raggiungere la tua Machine, te lo dice e riprova automaticamente. Su Mac, l’app ricarica anche la pagina quando la finestra torna vuota dopo la sospensione. Anche il messaggio della chat che stavi scrivendo ricompare. Su Mac o iPad con tastiera, Cmd+R ricarica la pagina.

## Notifiche

La prima volta che si apre, l’app ti chiede se vuoi consentire le notifiche. Tocca una notifica per aprire ciò a cui si riferisce: un’attività compare nell’elenco, evidenziata; la notifica del mattino apre oggi nel **Calendario**; il riepilogo del team apre Attività; una domanda di Fleet apre la relativa attività. Il testo di un’attività non passa mai da Apple, Google o dal servizio di The Machine: trasmettono solo un messaggio predefinito, come «C’è un’attività che richiede la tua attenzione».

Poi l’app chiede alla tua Machine il titolo dell’attività e il prossimo passaggio, ad esempio «Rispondi a Sam» con «Scrivi a Sam: va bene martedì alle 10:00». La notifica del mattino mostra cosa ti aspetta e l’orario della prima riunione; il riepilogo del team, i primi elementi; un aggiornamento di Fleet, cosa è successo. Se non riesce a raggiungere la tua Machine, resta visibile il messaggio predefinito. Su Android indica quante attività ti aspettano, ad esempio «Hai 2 attività che richiedono la tua attenzione».

Una notifica offre **Posticipa** (fino a domani) e **Segna come fatto**, oltre a **Fallo** per un’attività non ancora iniziata. Puoi usarli dopo aver sbloccato il telefono, senza aprire l’app. L’invio e i passaggi finali aprono sempre l’app. C’è una notifica per ogni attività: «In preparazione» diventa «Pronta» e scompare quando l’attività viene completata o posticipata, dall’app o altrove.

Quando un passaggio che hai confermato viene completato, la notifica mostra **Fatto** e cosa è successo. Resta visibile finché non tocchi **Ho capito** in Attività. Su iPhone puoi farlo anche la prossima volta che apri l’app.

Se disattivi **Testo nelle notifiche** in **Impostazioni**, **Sicurezza**, resta visibile il messaggio predefinito. Lo stesso vale se la schermata di blocco nasconde i contenuti delle notifiche. Quando non può mostrare altro, compare «Tocca per aprire». Se il telefono non riesce a raggiungere la tua Machine quando arriva una notifica, ne mostra i dettagli appena torna online.

Le notifiche seguono le stesse regole delle notifiche push sul web: le tue preferenze per ogni tipo in [Notifiche](notifications.md), il tuo [orario di lavoro](work-hours.md) e nessuna notifica mentre usi una dashboard.

Ogni telefono con l’app compare in **Impostazioni**, **Notifiche** come **Telefono con l’app**. **Rimuovi** interrompe le notifiche su quel telefono. Per ricevere notifiche su una Machine ospitata autonomamente serve The Machine Network; l’app funziona anche senza.

## Siri

Su iPhone e iPad, Siri funziona con The Machine senza bisogno di configurazione. Includi il nome dell’app nella richiesta, ad esempio «Aggiungi un’attività in The Machine». Le stesse scorciatoie sono disponibili nell’app Comandi.

- «Aggiungi un’attività», con le parole che preferisci.
- «Cosa ho in sospeso con qualcuno»: le tue attività aperte e le promesse fatte a una persona o a un’azienda.
- «Cosa ho promesso»: le promesse aperte, dalla scadenza più vicina.
- «Posticipa un’attività» (fino a domani) o «Segna un’attività come fatta».
- «Invia una bozza», via email, chat o in un documento: Siri mostra e legge il destinatario, l’oggetto, l’intera bozza e gli allegati, poi ti chiede conferma. La invia dopo 10 secondi, quindi puoi ancora toccare **Annulla** nella chat dell’attività. Se nel frattempo la bozza è cambiata, Siri legge quella nuova e ti chiede di nuovo conferma. Nell’attività compare che hai approvato l’invio con Siri.

Siri funziona solo con il telefono sbloccato. Serve una Machine aggiornata all’ultima versione.

## Condividi con The Machine

In qualsiasi app, tocca Condividi e scegli The Machine. Si apre una **Nuova attività** con il testo, il link o i file che hai condiviso. Controlla il contenuto, aggiungi una data se vuoi e aggiungi l’attività. Non viene aggiunto nulla finché non lo confermi.

Puoi condividere anche solo un file, ad esempio una fattura o una lettera. La tua Machine legge il testo di un PDF e compila l’attività: di cosa si tratta, il prossimo passaggio e la data. Il file arriva direttamente sulla tua Machine e resta lì.

Anche la dashboard installata come app su Android può ricevere contenuti condivisi: basta sceglierla nel menu di condivisione.

I piani e la fatturazione non sono visibili nell’app. In **Impostazioni** resta **Apri l’account**, per eliminare il tuo account.
