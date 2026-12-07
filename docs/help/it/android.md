---
title: Notifiche Android
area: connections
summary: Le notifiche e le chiamate del tuo telefono Android, tramite l’app The Machine. Legge soltanto.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 6bb4a35c4853bc5d
---
## Cosa legge

Le notifiche del tuo telefono Android, tramite l’app The Machine. I codici monouso non vengono inoltrati, così come le notifiche persistenti, per esempio quelle della musica. Lo stesso vale per le notifiche di nuovi messaggi e chat da app che la tua Machine legge già tramite una propria connessione, come Gmail, Slack o Signal, finché la connessione funziona. Le chiamate, i promemoria e gli eventi di quelle app continuano ad arrivare.

Se un’app ha più account, come Gmail o Slack, non vengono inoltrate solo le notifiche dell’account connesso, quando il campo dell’account nella notifica corrisponde esattamente all’indirizzo o allo spazio di lavoro di quell’account. Se non c’è una connessione o se ha un problema, le notifiche arrivano. Quelle già arrivate restano.

Le notifiche delle altre app arrivano sempre, incluse quelle di WhatsApp, Teams, LinkedIn, X, Salesflare e Google Calendar, perché le loro connessioni leggono solo parte delle notifiche oppure non riescono a capire a quale account si riferisce una notifica. Tramite l’app OpenClaw, le notifiche di WhatsApp, Telegram, Signal e Discord non vengono inoltrate.

### Chiamate

L’app The Machine può inoltrare anche le tue chiamate: in entrata, in uscita, perse e rifiutate. Include il numero e il relativo Paese, se chi chiama lo ha nascosto, il nome del contatto mostrato dal telefono, l’ora, la durata e l’app usata per chiamare, se non è quella del telefono.

Le chiamate hanno una connessione separata dalle notifiche: nell’app, apri **Connessioni**, poi **Altro**, seleziona le chiamate Android e tocca **Consenti l’accesso al registro chiamate**. L’app spiega dove verranno inviati i dati, poi Android chiede l’autorizzazione ad accedere al registro chiamate. Se un telefono invia solo le chiamate, le sue notifiche risultano disattivate e la tua Machine non ti chiede di attivarle.

All’inizio vengono importate le chiamate degli ultimi 30 giorni, poi arrivano le nuove chiamate in background. Le chiamate compaiono nella cronologia e sono collegate alle persone tramite il numero. Vengono inviate solo alla tua Machine, mai al Network.

Le chiamate compaiono nella scheda del telefono in **Connessioni**, separate dalle sue notifiche. La voce Chiamate Android mostra **Connesso** e il nome del telefono mentre questo invia le chiamate. **Apri la scheda** apre quella scheda. Se disattivi l’accesso al registro chiamate, lo stato non sarà più **Connesso** dopo il successivo accesso del telefono.

Per interrompere l’invio, disattiva l’accesso al registro chiamate per l’app The Machine nelle impostazioni Android oppure rimuovi il telefono. Le chiamate già arrivate restano.

## Cosa può fare

Niente sul tuo telefono. Legge solo le notifiche e, dopo che dai il consenso, le tue chiamate.

## Connessione

1. Installa l’app The Machine da Google Play e accedi.
2. Nell’app, apri **Connessioni**, poi **Altro**, seleziona le notifiche Android e tocca **Consenti l’accesso alle notifiche**.
3. Attiva The Machine nella schermata di Android per l’accesso alle notifiche, poi torna all’app. La pagina mostrerà **Connesso**.

Le notifiche vengono inoltrate man mano che arrivano. Quando il telefono è offline, l’app le conserva e le invia in seguito. La scheda prende il nome dal modello del telefono e mostra **In attesa del telefono** finché il telefono non invia la prima notifica.

Se hai abbinato uno smartwatch Wear OS allo stesso telefono Android, installa The Machine anche sull’orologio per acquisire la voce, visualizzare le attività principali e prendere appunti delle riunioni. Consulta [App per smartwatch Wear OS](wear-os.md).

### Oppure tramite l’app OpenClaw

Su una Machine ospitata:

1. Installa OpenClaw da Google Play sul telefono.
2. Nella dashboard, apri **Connessioni**, poi **Altro**, seleziona le notifiche Android, tocca **Usa invece l’app OpenClaw**, poi **Mostra un codice di configurazione**.
3. Nell’app OpenClaw, aggiungi un Gateway e scansiona il codice. Torna alla dashboard e tocca **Approva**.
4. Quando l’app lo chiede, consenti l’accesso alle notifiche. Poi attiva **Inoltra eventi di notifica** nelle impostazioni dell’app, così le notifiche arrivano man mano, invece di essere inoltrate solo al controllo ogni 10 minuti.

Sul tuo computer, abbina il telefono nell’app OpenClaw, poi esegui `assistant connect android`.

## Rimuovere un telefono

Nella dashboard: apri **Connessioni**, seleziona Android, poi tocca **Rimuovi** accanto al telefono. L’invio si interrompe subito e vengono rimosse anche le notifiche inviate che non sono ancora state lette. Quelle già importate restano. Per connetterlo di nuovo, apri **Notifiche Android** sotto **Aggiungine un altro** nell’app The Machine sul telefono. Quando la pagina mostra **In attesa del telefono**, tocca **Riprova** per configurarlo da capo.

## Telefono non connesso

Apri l’app The Machine sul telefono. Se la scheda indica che l’accesso alle notifiche è disattivato, tocca di nuovo **Consenti l’accesso alle notifiche** nell’app.

Se il telefono è abbinato tramite l’app OpenClaw, apri l’app OpenClaw. Per abbinare un nuovo telefono:

- Su una Machine ospitata: tocca **Mostra un codice di configurazione** e scansiona il codice nell’app OpenClaw, come descritto in Connessione.
- Sul tuo computer: esegui `openclaw qr` in un terminale, poi scansiona il codice nell’app OpenClaw.

## Disconnetterla

- Nella dashboard: apri **Connessioni**, seleziona Android, poi **Dettagli** e **Disconnetti**. Tutti i telefoni smettono di inviare.
- Su una Machine ospitata, puoi anche toccare **Rimuovi** accanto al telefono nella pagina di configurazione.

## Rimuoverla dal telefono

Disattiva l’accesso alle notifiche per l’app The Machine nelle impostazioni Android, oppure per l’app OpenClaw, oppure rimuovi l’abbinamento del telefono nell’app OpenClaw. Per le chiamate, disattiva l’accesso al registro chiamate per l’app The Machine.
