---
title: L’app mobile
area: getting-started
summary: The Machine come app su iPhone e Android: notifiche per le tue attività e condivisione con The Machine da qualsiasi app.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice
translated: e02b9483d5dca2b5
---
L’app mobile apre la tua dashboard personale, con la sessione già avviata come sul web. Scaricala dall’[App Store](https://apps.apple.com/app/id6829875215) per iPhone e iPad o da [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) per Android.

L’attività **Sfrutta al meglio The Machine** in cima ad Attività ti invita a provarla. Nel browser del telefono, **Scarica** apre lo store. Se il telefono è impostato per mostrare i siti desktop, vedrai i link a entrambi gli store. Sul computer, vedrai un codice QR da scansionare con il telefono e i link a entrambi gli store.

Su qualsiasi telefono, [themachine.computer/app](https://themachine.computer/app) apre lo store giusto. In **Impostazioni**, **App** trovi entrambi gli store in cima, oppure solo quello del telefono se stai usando un telefono. Sul computer trovi anche l’app desktop per Windows, Mac e Linux: vedi [L’app desktop](desktop-app.md).

## Collegala

Su una Machine ospitata, l’app accede con il tuo account. Su una Machine ospitata autonomamente, apri **Impostazioni**, **App** da un computer: sotto gli store, **Non sei nel Network?** mostra un codice. Installa l’app, poi scansiona il codice con la fotocamera del telefono oppure inserisci nell’app l’indirizzo che trovi sotto il codice. L’app ti chiede conferma prima di collegarsi; resta attivo anche l’accesso alla tua Machine.

Se tocchi **Accedi con** un servizio in **Connessioni** (Shortcut, Notion, Slack, Zoom e gli altri), si apre la schermata di accesso del telefono. Una volta fatto, torni all’app e la nuova connessione appare automaticamente in **Connessioni**.

Quando l’app non riesce a raggiungere la tua Machine, te lo dice e riprova automaticamente. Su Mac, quando la finestra torna vuota dopo la sospensione, l’app riapre automaticamente la pagina e ripristina anche il messaggio che stavi scrivendo in una chat. Su Mac o iPad con tastiera, Cmd+R ricarica la pagina.

## I link aprono l’app

Su una Machine ospitata, se apri dal telefono un link alla tua dashboard, si apre nell’app. Per esempio, **Apri in The Machine** o **Chat** su un’attività in Todoist, Microsoft To Do o Google Tasks. Si apre l’attività o la relativa chat.

Gli altri link alla tua dashboard, i link alla Machine di qualcun altro e tutti i link senza l’app si aprono nel browser come prima. I link di una Machine ospitata autonomamente continuano ad aprirsi nel browser: un’app può gestire solo gli indirizzi per cui è stata creata.

## Notifiche

Al primo avvio, l’app ti chiede se vuoi consentire le notifiche. Toccane una per aprire il contenuto: un’attività appare nell’elenco evidenziata, la notifica del mattino apre il **Calendario** di oggi, il riepilogo del team apre Attività e una domanda di Fleet apre la relativa attività. Il testo di un’attività non passa mai da Apple, Google o dal servizio di The Machine: questi trasmettono solo una frase fissa, per esempio «C’è un’attività che ti aspetta».

Poi l’app chiede alla tua Machine il titolo dell’attività e il passaggio successivo, per esempio «Rispondi a Sam» con «Invia a Sam: martedì alle 10:00 va bene». La notifica del mattino include quello che ti aspetta e l’orario della prima riunione; il riepilogo del team, i primi elementi; un aggiornamento di Fleet, quello che è successo. Se non riesce a raggiungere la tua Machine, resta la frase fissa. Su Android, indica quante attività ti aspettano, per esempio «Hai 2 attività in sospeso».

Una notifica include **Posticipa** (fino a domani) e **Segna come fatto**, oltre a **Fallo** per un’attività non ancora iniziata. Puoi usarli dopo aver sbloccato il telefono, senza aprire l’app. L’invio e i passaggi finali aprono sempre l’app. C’è una sola notifica per attività: «In preparazione» diventa «Pronta» e la notifica scompare quando l’attività è completata o posticipata, dall’app o da qualsiasi altro posto.

Quando viene completato un passaggio che hai confermato, la notifica mostra **Fatto** e spiega cos’è successo. Resta visibile finché non tocchi **Ho capito** in Attività. Su iPhone, puoi farlo anche la prossima volta che apri l’app.

Se disattivi **Testo nelle notifiche** in **Impostazioni**, **Sicurezza**, resta visibile la frase fissa. Lo stesso succede se la schermata di blocco nasconde i contenuti delle notifiche. Se non c’è nulla da mostrare, vedrai «Tocca per aprire». Se il telefono non riesce a raggiungere la tua Machine quando arriva una notifica, ne mostra i dettagli appena torna online.

Si applicano le stesse regole delle notifiche push sul web: le preferenze scelte per ogni tipo in [Notifiche](notifications.md), il tuo [orario di lavoro](work-hours.md) e nessuna notifica mentre usi una dashboard.

Ogni telefono con l’app appare in **Impostazioni**, **Notifiche** come **Telefono con l’app**. **Rimuovi** ne interrompe le notifiche. Per riceverle, una Machine ospitata autonomamente ha bisogno di The Machine Network; l’app funziona anche senza.

## Siri

Su iPhone e iPad, Siri funziona con The Machine senza bisogno di configurazione. Includi il nome dell’app nella richiesta, per esempio «Aggiungi un’attività in The Machine». Le stesse scorciatoie sono nell’app Comandi.

- «Aggiungi un’attività», con le tue parole.
- «Cosa è in sospeso con qualcuno»: le tue attività e promesse aperte con una persona o un’azienda.
- «Cosa ho promesso»: le tue promesse aperte, a partire da quella con la scadenza più vicina.
- «Posticipa un’attività» (fino a domani) oppure «Segna un’attività come fatta».
- «Invia una bozza», via email, chat o in un documento: Siri mostra e legge a chi verrà inviata, l’oggetto, l’intera bozza e gli allegati, poi ti chiede conferma. La invia dopo 10 secondi, così puoi ancora **Annulla**re l’operazione nella chat dell’attività. Se nel frattempo la bozza è cambiata, Siri legge quella nuova e ti chiede di nuovo conferma. In Attività viene indicato che l’invio è stato approvato con Siri.

Siri funziona solo con il telefono sbloccato. Serve una Machine aggiornata all’ultima versione.

## Le notifiche del telefono (Android)

L’app Android può anche inoltrare alla tua Machine le notifiche del telefono, così i messaggi di qualsiasi app arrivano alle tue attività. Prima ti spiega come funziona, poi apre le impostazioni di Android per consentire l’accesso alle notifiche. Vedi [Notifiche Android](android.md).

## Condividi con The Machine

In qualsiasi app, tocca Condividi e scegli The Machine. Si apre **Nuova attività** con il testo, il link o i file che hai condiviso. Controlla tutto, aggiungi una data se vuoi e crea l’attività. Non viene aggiunto nulla finché non lo fai.

Basta anche un singolo file, come una fattura o una lettera. La tua Machine legge il testo di un PDF e compila l’attività: di cosa si tratta, il passaggio successivo e la data. Il file va direttamente alla tua Machine e resta lì.

Puoi condividere contenuti anche con la dashboard installata come app su Android: selezionala nel menu di condivisione come faresti con qualsiasi altra app.

Piani e fatturazione non sono visibili nell’app. In **Impostazioni** resta **Apri l’account**, per eliminare il tuo account.
