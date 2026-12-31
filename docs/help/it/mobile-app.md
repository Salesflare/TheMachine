---
title: L’app mobile
area: getting-started
summary: The Machine come app per iPhone e Android: notifiche per le tue attività, condivisione con The Machine da qualsiasi app e registrazione di note delle riunioni su Android.
covers: mobile-app
code: machine/notify.py, assistant.py, machine/file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: f7c8309c19f10b44
---
L’app mobile apre la tua dashboard, con lo stesso account che usi sul web. Scaricala dall’[App Store](https://apps.apple.com/app/id6829875215) per iPhone e iPad oppure da [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) per Android.

L’attività **Sfrutta al meglio The Machine**, in cima alla sezione Attività, ti suggerisce di scaricarla. Dal browser del telefono, **Scarica** apre lo store. Se il telefono è impostato per mostrare i siti desktop, vedrai i link a entrambi gli store. Dal computer vedrai un codice QR da scansionare con il telefono e i link a entrambi gli store.

Da qualsiasi telefono, [themachine.computer/app](https://themachine.computer/app) apre lo store giusto. In **Impostazioni**, **App** trovi entrambi gli store in cima oppure solo quello del telefono, se usi un telefono. Dal computer trovi anche l’app desktop per Windows, Mac e Linux: vedi [L’app desktop](desktop-app.md).

## Connetti l’app

Su una Machine ospitata, accedi all’app con il tuo account. Su una Machine ospitata autonomamente, da un computer apri **Impostazioni**, **App**: sotto gli store, **Non sei nel Network?** mostra un codice. Installa l’app, poi scansiona il codice con la fotocamera del telefono oppure inserisci nell’app l’indirizzo che trovi sotto il codice. L’app ti chiede conferma prima di connettersi e dovrai comunque accedere alla tua Machine.

Su Android, **Esci** in **Impostazioni**, **Account** ti riporta alla schermata di accesso dell’app.

Selezionando **Accedi con** un servizio in **Connessioni** (Shortcut, Notion, Slack, Zoom e gli altri), si apre la schermata di accesso del telefono. Una volta fatto, torni all’app e la nuova connessione appare automaticamente in **Connessioni**.

Quando l’app non riesce a raggiungere la tua Machine, te lo segnala e riprova automaticamente. Su Mac, inoltre, quando la finestra torna vuota dopo la sospensione, l’app ricarica automaticamente la pagina e ripristina anche il messaggio che stavi scrivendo in una chat. Su Mac o iPad con tastiera, premi Cmd+R per ricaricare la pagina.

## I link si aprono nell’app

Su una Machine ospitata, se apri dal telefono un link alla tua dashboard, questo si apre nell’app. Per esempio, **Open in The Machine** o **Chat** su un’attività in Todoist, Microsoft To Do o Google Tasks. Si apre l’attività o la relativa chat.

Anche il link **Open in The Machine** nel testo di una copia di TickTick apre l’attività nell’app.

Gli altri link alla tua dashboard, quelli alla Machine di un’altra persona e qualsiasi link aperto senza l’app continuano ad aprirsi nel browser. I link di una Machine ospitata autonomamente continuano ad aprirsi nel browser: un’app può gestire solo gli indirizzi con cui è stata creata.

## Notifiche

Al primo avvio, l’app ti chiede se vuoi consentire le notifiche. Tocca una notifica per aprire il contenuto: un’attività appare nell’elenco evidenziata, la notifica del mattino apre la giornata di oggi nel **Calendario**, il riepilogo del team apre la sezione Attività e una domanda di Fleet apre la relativa attività. Il testo di un’attività non passa mai da Apple, Google o dal servizio di The Machine: questi trasmettono solo una frase generica, come «C’è un’attività che ha bisogno di te».

Poi l’app chiede alla tua Machine il titolo e il prossimo passaggio dell’attività, per esempio «Rispondi a Sam» e «Invia a Sam: martedì alle 10:00 va bene». La notifica del mattino riporta gli impegni in attesa e l’orario della prima riunione, il riepilogo del team i primi elementi e un aggiornamento di Fleet cosa è successo. Se l’app non riesce a raggiungere la tua Machine, resta la frase generica. Su Android viene indicato il numero di attività in attesa, per esempio «Hai 2 attività che hanno bisogno di te».

Una notifica include **Posticipa** (per 2 ore o, per un promemoria, fino a domani) e **Segna come fatto**, oltre a **Fallo** per un’attività non ancora iniziata. Puoi usarli dopo aver sbloccato il telefono, senza aprire l’app. L’invio e i passaggi finali aprono sempre l’app. Per ogni attività c’è una sola notifica: «In preparazione» diventa «Pronta» e scompare quando l’attività è completata o posticipata, qui o altrove.

Quando un passaggio che hai confermato viene eseguito, la notifica mostra **Fatto** e il risultato, finché non tocchi **Ho capito** nella sezione Attività. Su iPhone puoi farlo anche la prossima volta che apri l’app.

Se disattivi **Testo nelle notifiche** in **Impostazioni**, **Sicurezza**, resta visibile la frase generica. Lo stesso vale per una schermata di blocco che nasconde il contenuto delle notifiche. Se non può mostrare altro, la notifica dice «Tocca per aprire». Se al suo arrivo il telefono non riesce a raggiungere la tua Machine, i dettagli appaiono quando torna online.

Le notifiche seguono le stesse regole delle notifiche push sul web: le preferenze impostate per ogni tipo in [Notifiche](notifications.md), il tuo [orario di lavoro](work-hours.md) e nessuna notifica mentre usi una dashboard.

Ogni telefono con l’app appare in **Impostazioni**, **Notifiche** come **Telefono con l’app**. **Rimuovi** interrompe le notifiche su quel telefono. Per riceverle su una Machine ospitata autonomamente serve The Machine Network; l’app funziona anche senza.

Sul telefono, tocca **Invia una prova** sotto **Questo dispositivo**. Se il messaggio della prova dice che le notifiche sono disattivate e appare **Attiva**, toccalo per configurare di nuovo il telefono.

## Siri

Su iPhone e iPad, Siri funziona con The Machine senza bisogno di configurazione. Includi il nome dell’app nella richiesta, per esempio «Aggiungi un’attività in The Machine». Le stesse scorciatoie sono disponibili nell’app Comandi.

- «Aggiungi un’attività», con parole tue.
- «Cosa c’è in sospeso con qualcuno»: le tue attività aperte e le promesse con una persona o un’azienda.
- «Cosa ho promesso»: le promesse ancora aperte, dalla scadenza più vicina.
- «Posticipa un’attività» (fino a domani) o «Segna un’attività come fatta».
- «Invia una bozza», via email, chat o in un documento: Siri mostra e legge il destinatario, l’oggetto, tutta la bozza e i relativi allegati, poi ti chiede di confermare. La bozza viene inviata dopo 10 secondi, quindi puoi ancora toccare **Annulla** nella chat dell’attività. Se nel frattempo la bozza è cambiata, Siri legge quella nuova e ti chiede di nuovo conferma. In Attività vedrai che l’invio è stato approvato con Siri.

Siri funziona solo con il telefono sbloccato. Serve una Machine aggiornata all’ultima versione.

## Notifiche del telefono (Android)

L’app Android può anche inoltrare alla tua Machine le notifiche del telefono, così i messaggi di qualsiasi app arrivano tra le tue attività. Prima te lo spiega, poi apre le impostazioni di Android per consentire l’accesso alle notifiche. Vedi [Notifiche Android](android.md).

## Parla da qualsiasi app (Android)

Su Android 10 e versioni successive, The Machine può essere l’app assistente digitale del telefono. Il gesto che usi per richiamare l’assistente apre [Parla](talk-live.md), da qualsiasi app.

1. Nell’app, apri **Impostazioni**, **Generale**, **Questo dispositivo** e tocca **Scegli** accanto a **Parla da qualsiasi app**. Si aprono le impostazioni di Android.
2. Tocca «App assistente digitale» o «App assistente digitale predefinita» e scegli The Machine. Android ti avvisa che un’assistente può leggere ciò che appare sullo schermo. Lo dice per tutte le app assistente, ma The Machine non può farlo.

Poi scorri verso l’interno da uno degli angoli inferiori dello schermo oppure tieni premuto il tasto di accensione. Il gesto che funziona dipende dal telefono: per usare il tasto di accensione, potrebbe essere necessario selezionare «Assistente digitale» nelle impostazioni del telefono. Se in basso ci sono tre pulsanti, tieni premuto quello centrale.

- Se il telefono è bloccato, sbloccalo prima. Poi si avvia Parla.
- Il comando «Indietro» chiude Parla e ti riporta all’app che stavi usando.
- Se la tua Machine non è pronta per Parla, si apre **Nuova attività** e l’app resta in ascolto.
- Se non hai effettuato l’accesso, si apre la schermata di accesso dell’app.

Per quel gesto, sostituisce l’assistente che usavi prima, per esempio Gemini. Per tornare a quello precedente, selezionalo di nuovo nello stesso elenco.

Senza usare il gesto, tieni premuta l’icona di The Machine e tocca **Parla**.

## Registra note delle riunioni (Android)

Nell’app Android, tocca **+** in alto e scegli **Registra riunione**. La schermata ti ricorda di avvisare le persone presenti che stai registrando. La registrazione parte solo quando tocchi **Avvia registrazione**.

Per aprirla senza passare dall’app, tieni premuta l’icona di The Machine e tocca **Registra riunione**, oppure aggiungi il riquadro **Registra riunione** alle Impostazioni rapide o il widget alla schermata Home.

La registrazione continua anche con lo schermo spento o mentre usi un’altra app. La notifica mostra la durata, **Metti in pausa** o **Riprendi** e **Ferma**. Una chiamata la mette in pausa e riprende al termine della chiamata. Puoi registrare fino a 2 ore di audio.

La tua Machine trasforma la registrazione in note della riunione e attività da svolgere, come per una registrazione dall’[orologio](wear-os.md#record-meeting-notes). Se in quel momento c’è una sola riunione in calendario, dà alle note il nome della riunione. Ogni clip di 30 secondi viene eliminata dal telefono quando la tua Machine la riceve.

All’inizio di una riunione in presenza segnata in calendario, se c’è un’altra persona e non è presente un link video, il telefono ti chiede **Registrare <meeting>?**. Tocca la richiesta per aprire **Registra riunione** con il nome della riunione, poi tocca **Avvia registrazione**. Le note vengono associate a quella riunione. Nella stessa schermata puoi disattivare **Proponi di registrare le riunioni in presenza**.

Se non c’è connessione, la registrazione resta sul telefono e viene inviata quando torni online. In **Registra riunione** la trovi con le opzioni **Invia ora** e **Scarta**. **Scarta** elimina dal telefono e dall’elenco la registrazione in attesa. Se non è possibile eliminarla, resta nell’elenco e puoi riprovare.

Se chiudi l’app mentre registra, la parte registrata fino a quel momento viene conservata e inviata.

## Orologio Wear OS

L’app Android include un’app complementare per Wear OS 4 e versioni successive, senza bisogno di accedere di nuovo: [Parla dal vivo](talk-live.md#on-your-watch) dal polso, una complicazione, un riquadro e un elenco delle tue attività (**Parla**, **Segna come fatto** e **Posticipa**), oltre alla registrazione di note delle riunioni. Vedi [App per smartwatch Wear OS](wear-os.md).

## Condividi con The Machine

In qualsiasi app, tocca Condividi e scegli The Machine. Si apre una **Nuova attività** con il testo, il link o i file che hai condiviso. Controllala, aggiungi una data se vuoi e aggiungila. Non viene aggiunto nulla finché non lo confermi.

Su iPhone o iPad, condividi più elementi di seguito e poi apri l’app: li troverai tutti, nell’ordine in cui li hai condivisi. Se un elemento non può essere inserito in un’unica attività (5 file), si apre la prossima volta che avvii l’app.

Puoi condividere anche solo un file, per esempio una fattura o una lettera. La tua Machine legge il testo di un PDF e compila l’attività: di cosa si tratta, il prossimo passaggio e la relativa data. Il file viene inviato direttamente alla tua Machine e resta lì.

Anche la dashboard installata come app su Android può ricevere contenuti condivisi: selezionala nel menu di condivisione.

Piani e fatturazione non sono visibili nell’app. In **Impostazioni** resta disponibile **Apri l’account** per eliminare il tuo account.
