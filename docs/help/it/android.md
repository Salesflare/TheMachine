---
title: Notifiche Android
area: connections
summary: Le notifiche e le chiamate del tuo telefono Android, tramite l’app The Machine. L’app legge soltanto.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 33d9fe97e6b7740f
---
## Cosa legge

Le notifiche del tuo telefono Android, tramite l’app The Machine. I codici monouso non vengono inoltrati, così come le notifiche persistenti, per esempio quelle della musica. Lo stesso vale per le nuove email e le notifiche delle chat di un’app che la tua Machine legge già tramite una propria connessione, come Gmail, Slack o Signal, finché la connessione funziona. Le chiamate, i promemoria e gli eventi di quelle app continuano ad arrivare.

Se un’app ha più account, come Gmail o Slack, non vengono inoltrate solo le notifiche dell’account collegato, quando la riga dell’account nella notifica corrisponde esattamente al relativo indirizzo o spazio di lavoro. Se non c’è una connessione, o se ha un problema, le notifiche arrivano. Quelle già arrivate restano.

Le notifiche delle altre app arrivano sempre, comprese quelle di WhatsApp, Teams, LinkedIn, X, Salesflare e Google Calendar, perché le relative connessioni leggono solo una parte delle informazioni che le notifiche contengono o non possono stabilire a quale account si riferisce una notifica. Tramite l’app OpenClaw, le notifiche di WhatsApp, Telegram, Signal e Discord non vengono inoltrate.

### Chiamate

L’app The Machine può ricevere anche le chiamate: in entrata, in uscita, perse e rifiutate. Insieme alla chiamata riceve il numero e il relativo paese, se chi chiama ha nascosto il numero, il nome del contatto mostrato dal telefono, l’ora, la durata e l’app usata per chiamare, se non è quella del telefono.

Le chiamate hanno una connessione separata da quella delle notifiche: nell’app, apri **Connessioni**, poi **Altro**, seleziona le chiamate Android e tocca **Consenti l’accesso al registro chiamate**. L’app spiega dove vengono inviati i dati, poi Android chiede l’autorizzazione ad accedere al registro chiamate. Se il telefono invia solo le chiamate, le notifiche risultano disattivate e la tua Machine non ti chiede di attivarle.

All’inizio vengono importate le chiamate degli ultimi 30 giorni, poi arrivano le nuove chiamate in background. Le chiamate compaiono nella cronologia e vengono associate alle persone tramite il numero. Vengono inviate solo alla tua Machine, mai al Network.

Per interrompere l’invio, disattiva l’accesso al registro chiamate per l’app The Machine nelle impostazioni di Android oppure rimuovi il telefono. Le chiamate già arrivate restano.

## Cosa può fare

Niente sul tuo telefono. L’app legge soltanto le notifiche e, dopo che hai dato l’autorizzazione, le chiamate.

## Connetti il telefono

1. Installa l’app The Machine da Google Play e accedi.
2. Nell’app, apri **Connessioni**, poi **Altro**, seleziona le notifiche Android e tocca **Consenti l’accesso alle notifiche**.
3. Nella schermata di Android dedicata all’accesso alle notifiche, attiva The Machine e poi torna all’app. La pagina indicherà che la connessione è attiva.

Le notifiche arriveranno man mano che vengono ricevute. Se il telefono è offline, l’app le conserva e le invia in seguito. La scheda riporta il modello del telefono e indica che è in attesa del telefono finché questo non invia i primi dati.

### Oppure tramite l’app OpenClaw

Su una Machine ospitata:

1. Installa OpenClaw da Google Play sul telefono.
2. Nella dashboard, apri **Connessioni**, poi **Altro**, seleziona le notifiche Android, tocca **Usa invece l’app OpenClaw**, poi **Mostra un codice di configurazione**.
3. Nell’app OpenClaw, aggiungi un Gateway e scansiona il codice. Torna alla dashboard e tocca **Approva**.
4. Consenti l’accesso alle notifiche quando l’app lo chiede. Poi, nelle impostazioni dell’app, attiva Forward Notification Events, così le notifiche arrivano man mano che vengono ricevute, non solo durante il controllo ogni 10 minuti.

Sul tuo computer, associa il telefono nell’app OpenClaw, poi esegui `assistant connect android`.

## Rimuovi un telefono

Nella dashboard: apri **Connessioni**, seleziona Android, poi tocca **Rimuovi** accanto al telefono. L’invio si interrompe subito e vengono rimossi anche i dati inviati che non sono ancora stati letti. Quelli già importati restano.

## Telefono non connesso

Apri l’app The Machine sul telefono. Se la scheda indica che l’accesso alle notifiche è disattivato, tocca di nuovo **Consenti l’accesso alle notifiche** nell’app.

Se il telefono è associato tramite l’app OpenClaw, apri l’app OpenClaw sul telefono. Per associare un nuovo telefono, segui prima questi passaggi:

- Su una Machine ospitata: tocca **Mostra un codice di configurazione** e scansionalo nell’app OpenClaw, come descritto in Connetti il telefono.
- Sul tuo computer: esegui `openclaw qr` in un terminale, poi scansiona il codice nell’app OpenClaw.

## Scollegala

- Nella dashboard: apri **Connessioni**, seleziona Android, poi **Dettagli** e **Disconnetti**. Tutti i telefoni smetteranno di inviare dati.
- Su una Machine ospitata, puoi anche toccare **Rimuovi** accanto al telefono nella pagina di configurazione.

## Rimuovila dal telefono

Disattiva l’accesso alle notifiche per l’app The Machine nelle impostazioni di Android, oppure per l’app OpenClaw, oppure rimuovi l’associazione del telefono nell’app OpenClaw. Per le chiamate, disattiva l’accesso al registro chiamate per l’app The Machine.
