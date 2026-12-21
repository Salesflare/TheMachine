---
title: Notifiche Android
area: connections
summary: Le notifiche e le chiamate del tuo telefono Android, tramite l’app The Machine. Legge soltanto.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 760428889144c288
---
## Cosa legge

Le notifiche del tuo telefono Android, tramite l’app The Machine. I codici monouso non vengono inoltrati, così come le notifiche persistenti, per esempio quelle della musica. Non vengono inoltrate nemmeno le notifiche di nuove email e chat da un’app che la tua Machine legge già tramite una propria connessione, come Gmail, Slack o Signal, finché la connessione funziona. Le chiamate, i promemoria e gli eventi di queste app continuano ad arrivare.

Se un’app ha più account, come Gmail o Slack, non vengono inoltrate solo le notifiche dell’account connesso, quando il campo dell’account nella notifica corrisponde esattamente all’indirizzo o all’area di lavoro di quell’account. Se non c’è una connessione o se ha un problema, le notifiche arrivano. Quelle già arrivate restano.

Le notifiche delle altre app arrivano sempre, incluse quelle di WhatsApp, Teams, LinkedIn, X, Salesflare e Google Calendar, perché le rispettive connessioni leggono solo una parte di ciò che notificano oppure non riescono a stabilire a quale account si riferisce una notifica. Tramite l’app OpenClaw, le notifiche di WhatsApp, Telegram, Signal e Discord non vengono inoltrate.

Le notifiche di nuovi messaggi da LinkedIn, X, Teams e Intercom possono chiedere alla tua Machine di controllare prima l’app connessa. Quando riesce ad abbinare un’anteprima a una chat di LinkedIn, X o Teams, la mostra nella [Posta in arrivo](inbox.md) finché non arriva il messaggio completo.

### Chiamate

L’app The Machine può inoltrare anche le tue chiamate: in entrata, in uscita, perse e rifiutate. Inoltra il numero e il relativo Paese, se chi chiama ha nascosto il numero, il nome del contatto mostrato dal telefono, l’ora, la durata e l’app usata per chiamare, se non è quella del telefono.

Le chiamate hanno una connessione separata dalle notifiche: nell’app, apri **Connessioni**, poi **Altro**, seleziona le chiamate Android e premi **Consenti l’accesso al registro chiamate**. L’app spiega dove vengono inviati i dati, poi Android chiede l’autorizzazione ad accedere al registro chiamate. Se un telefono invia solo le chiamate, le notifiche risultano disattivate e la tua Machine non ti chiede di attivarle.

All’inizio vengono importate le chiamate degli ultimi 30 giorni, poi arrivano quelle nuove in background. Le chiamate appaiono nella cronologia e vengono associate alle persone tramite il numero. Vengono inviate solo alla tua Machine, mai al Network.

Le chiamate appaiono nella scheda del telefono in **Connessioni**, separate dalle notifiche. La voce Chiamate Android indica «Connesso» e mostra il nome del telefono finché quest’ultimo invia le chiamate. **Apri la scheda** apre la scheda del telefono. Se disattivi l’accesso al registro chiamate, lo stato «Connesso» scompare al successivo controllo del telefono.

Per interrompere l’invio, disattiva l’accesso al registro chiamate per l’app The Machine nelle impostazioni Android oppure rimuovi il telefono. Le chiamate già arrivate restano.

## Cosa può fare

Niente sul tuo telefono. Legge soltanto le notifiche e, quando acconsenti, le chiamate.

## Connetti

1. Installa l’app The Machine da Google Play e accedi.
2. Nell’app, apri **Connessioni**, poi **Altro**, seleziona Notifiche Android e premi **Consenti l’accesso alle notifiche**.
3. Attiva The Machine nella schermata di Android dedicata all’accesso alle notifiche, poi torna nell’app. La pagina indicherà «Connesso».

Le notifiche arrivano man mano che vengono ricevute. Se il telefono è offline, l’app le conserva e le invia in seguito. La scheda riporta il modello del telefono e indica **In attesa del telefono** finché il telefono non invia i primi dati.

Se hai abbinato uno smartwatch Wear OS allo stesso telefono Android, installa The Machine anche sull’orologio per acquisire la voce, gestire le tue attività e prendere appunti delle riunioni. Consulta [App per Wear OS](wear-os.md).

### Oppure tramite l’app OpenClaw

Su una Machine ospitata:

1. Installa OpenClaw da Google Play sul telefono.
2. Nella dashboard, apri **Connessioni**, poi **Altro**, seleziona Notifiche Android, premi **Usa invece l’app OpenClaw**, poi **Mostra un codice di configurazione**.
3. Nell’app OpenClaw, aggiungi un Gateway e scansiona il codice. Torna alla dashboard e premi **Approva**.
4. Consenti l’accesso alle notifiche quando l’app lo richiede. Poi attiva Inoltra eventi di notifica nelle impostazioni dell’app, così le notifiche arrivano man mano che vengono ricevute e non solo durante il controllo ogni 10 minuti.

Sul tuo computer, abbina il telefono nell’app OpenClaw, poi esegui `assistant connect android`.

## Rimuovi un telefono

Nella dashboard: apri **Connessioni**, poi Android e premi **Rimuovi** accanto al telefono. L’invio si interrompe subito e vengono rimossi anche i dati inviati ma non ancora letti. Quelli già arrivati restano. Per connettere di nuovo il telefono, nell’app The Machine sul telefono apri **Notifiche Android** sotto **Aggiungine un altro**. Se la pagina indica **In attesa del telefono**, premi **Riprova** per configurarlo da capo.

## Telefono non connesso

Apri l’app The Machine sul telefono. Se la scheda indica che l’accesso alle notifiche è disattivato, premi di nuovo **Consenti l’accesso alle notifiche** nell’app.

Se il telefono è abbinato tramite l’app OpenClaw, apri l’app OpenClaw sul telefono. Un telefono nuovo deve prima essere abbinato:

- Su una Machine ospitata: premi **Mostra un codice di configurazione** e scansiona il codice nell’app OpenClaw, come descritto in Connetti.
- Sul tuo computer: esegui `openclaw qr` in un terminale, poi scansiona il codice nell’app OpenClaw.

## Rimuovi la connessione

- Nella dashboard: apri **Connessioni**, poi Android, **Dettagli** e infine **Disconnetti**. Tutti i telefoni smettono di inviare dati.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto al telefono nella pagina di configurazione.

## Rimuovi la connessione dal telefono

Disattiva l’accesso alle notifiche per l’app The Machine nelle impostazioni Android, oppure per l’app OpenClaw, oppure annulla l’abbinamento del telefono nell’app OpenClaw. Per le chiamate, disattiva l’accesso al registro chiamate per l’app The Machine.
