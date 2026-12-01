---
title: Notifiche Android
area: connections
summary: Notifiche e chiamate del tuo telefono Android, tramite l’app The Machine. L’app legge soltanto.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 55399c81b63599d0
---
## Cosa legge

Le notifiche del tuo telefono Android, tramite l’app The Machine. I codici monouso vengono esclusi, così come quelli continuativi, per esempio quelli della musica. Vengono escluse anche le notifiche di nuovi messaggi email e chat provenienti da un’app che la tua Machine legge già tramite una propria connessione, come Gmail, Slack o Signal, finché quella connessione funziona. Le chiamate, i promemoria e gli eventi di quelle app arrivano comunque.

Se un’app ha più account, come Gmail o Slack, vengono escluse solo le notifiche dell’account connesso, quando la riga dell’account nella notifica corrisponde esattamente all’indirizzo o all’area di lavoro di quell’account. Se non c’è una connessione o se non funziona, arrivano. Le notifiche già ricevute restano.

Le notifiche delle altre app arrivano sempre, comprese quelle di WhatsApp, Teams, LinkedIn, X, Salesflare e Google Calendar, perché le loro connessioni leggono solo una parte delle notifiche o non riescono a capire a quale account si riferisce una notifica. Tramite l’app OpenClaw, le notifiche di WhatsApp, Telegram, Signal e Discord vengono escluse.

### Chiamate

L’app The Machine può ricevere anche le tue chiamate: in entrata, in uscita, perse e rifiutate. Include il numero e il relativo paese, l’eventuale numero nascosto, il nome del contatto mostrato dal telefono, l’ora, la durata e l’app usata per chiamare, se diversa da quella predefinita del telefono. Dopo aver autorizzato l’accesso alle notifiche, te lo chiede una volta, poi Android ti chiede l’autorizzazione per accedere al registro chiamate.

All’inizio vengono importate le chiamate degli ultimi 30 giorni, poi quelle nuove in background. Le chiamate compaiono nella cronologia e vengono collegate alle persone tramite il loro numero. Arrivano solo alla tua Machine, mai al Network.

Per interrompere l’invio, disattiva l’accesso al registro chiamate per l’app The Machine nelle impostazioni di Android oppure rimuovi il telefono. Le chiamate già importate restano.

## Cosa può fare

Niente sul tuo telefono. Legge soltanto le notifiche e, se dai il consenso, le chiamate.

## Connetti

1. Installa l’app The Machine da Google Play e accedi.
2. Nell’app, apri **Connessioni**, poi **Altro**, seleziona Notifiche Android e tocca **Consenti l’accesso alle notifiche**.
3. Attiva The Machine nella schermata di Android per l’accesso alle notifiche, poi torna all’app.

Le notifiche vengono quindi ricevute man mano che arrivano. Se il telefono è offline, l’app le conserva e le invia in seguito.

### Oppure tramite l’app OpenClaw

Su una Machine ospitata:

1. Installa OpenClaw da Google Play sul telefono.
2. Nella dashboard, apri **Connessioni**, poi **Altro**, seleziona Notifiche Android, tocca **Usa invece l’app OpenClaw**, poi **Mostra un codice di configurazione**.
3. Nell’app OpenClaw, aggiungi un Gateway e scansiona il codice. Torna alla dashboard e tocca **Approva**.
4. Consenti l’accesso alle notifiche quando te lo chiede l’app. Poi attiva Forward Notification Events nelle impostazioni dell’app, così le notifiche arrivano man mano che vengono ricevute e non solo durante il controllo ogni 10 minuti.

Sul tuo computer, associa il telefono nell’app OpenClaw, poi esegui `assistant connect android`.

## Rimuovi un telefono

Nella dashboard: apri **Connessioni**, poi Android e tocca **Rimuovi** accanto al telefono. L’invio si interrompe subito e vengono rimossi anche i contenuti inviati che non sono ancora stati letti. Quelli già importati restano.

## Telefono non connesso

Apri l’app The Machine sul telefono. Se la scheda indica che l’accesso alle notifiche è disattivato, tocca di nuovo **Consenti l’accesso alle notifiche** nell’app.

Se hai associato il telefono tramite l’app OpenClaw, apri l’app sul telefono. Per associare un nuovo telefono, prima:

- Su una Machine ospitata: tocca **Mostra un codice di configurazione** e scansiona il codice nell’app OpenClaw, come descritto in Connetti.
- Sul tuo computer: esegui `openclaw qr` in un terminale, poi scansiona il codice nell’app OpenClaw.

## Rimuovi la connessione

- Nella dashboard: apri **Connessioni**, poi Android, **Dettagli** e infine **Disconnetti**. L’invio si interrompe su tutti i telefoni.
- Se usi una Machine ospitata, puoi anche toccare **Rimuovi** accanto al telefono nella pagina di configurazione.

## Rimuovi l’accesso dal telefono

Disattiva l’accesso alle notifiche per l’app The Machine nelle impostazioni di Android, oppure per l’app OpenClaw, oppure annulla l’associazione del telefono nell’app OpenClaw. Per le chiamate, disattiva l’accesso al registro chiamate per l’app The Machine.
