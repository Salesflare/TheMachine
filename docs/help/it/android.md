---
title: Notifiche Android
area: connections
summary: Le notifiche e le chiamate del tuo telefono Android, tramite l’app The Machine. L’app legge soltanto.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 0f4453c2579c9e1d
---
## Cosa legge

Le notifiche del tuo telefono Android, tramite l’app The Machine. I codici monouso restano esclusi, così come le notifiche persistenti, per esempio quelle della musica. Restano escluse anche le notifiche di nuove email e chat di un’app che la tua Machine già legge tramite una propria connessione, come Gmail, Slack o Signal, finché la connessione funziona. Le chiamate, i promemoria e gli eventi di quelle app continuano ad arrivare.

Se un’app ha più account, come Gmail o Slack, restano escluse solo le notifiche dell’account connesso, quando il campo dell’account nella notifica corrisponde esattamente all’indirizzo o all’area di lavoro di quell’account. Se non c’è una connessione, o se ha un problema, arrivano. Le notifiche già arrivate restano.

Le notifiche delle altre app arrivano sempre, incluse quelle di WhatsApp, Teams, LinkedIn, X, Salesflare e Google Calendar, perché le relative connessioni leggono solo una parte delle informazioni notificate o non riescono a capire a quale account si riferisce una notifica. Tramite l’app OpenClaw, le notifiche di WhatsApp, Telegram, Signal e Discord restano escluse.

Le notifiche di nuovi messaggi da LinkedIn, X, Teams e Intercom possono chiedere alla tua Machine di controllare prima l’app connessa. Se riesce ad associare un’anteprima a una chat di LinkedIn, X o Teams, la mostra nella [Posta in arrivo](inbox.md) finché non arriva il messaggio completo.

### Chiamate

L’app The Machine può ricevere anche le tue chiamate: in entrata, in uscita, perse e rifiutate, con il numero e il prefisso internazionale, l’indicazione che il chiamante l’ha nascosto, il nome del contatto mostrato dal telefono, l’ora, la durata e l’app di chiamata, se diversa da quella del telefono.

Le chiamate hanno una connessione separata dalle notifiche: nell’app, apri **Connessioni**, poi **Altro**, seleziona Android calls e premi **Consenti l’accesso al registro chiamate**. L’app spiega dove vanno i dati, poi Android chiede l’accesso al registro chiamate. Se un telefono invia solo le chiamate, le notifiche risultano disattivate e la tua Machine non ti chiede di attivarle.

Vengono importate prima le chiamate degli ultimi 30 giorni, poi quelle nuove in background. Le chiamate compaiono nella cronologia e vengono collegate alle persone tramite il numero. Vanno solo alla tua Machine, mai a The Machine Network.

Le chiamate compaiono nella scheda del telefono in **Connessioni**, conteggiate separatamente dalle notifiche. Android calls indica **Connessa** e mostra il nome del telefono mentre quel telefono invia le chiamate. **Apri la scheda** apre la scheda. Se disattivi l’accesso al registro chiamate, lo stato **Connessa** scompare al successivo collegamento del telefono.

Per interrompere l’invio, disattiva l’accesso al registro chiamate per l’app The Machine nelle impostazioni di Android, oppure rimuovi il telefono. Le chiamate già arrivate restano.

## Cosa può fare

Niente sul tuo telefono. Legge soltanto le notifiche e, se dai il consenso, le tue chiamate.

## Collega il telefono

1. Installa l’app The Machine da Google Play e accedi.
2. Nell’app, apri **Connessioni**, poi **Altro**, seleziona Android notifications e premi **Consenti l’accesso alle notifiche**.
3. Attiva The Machine nella schermata di Android per l’accesso alle notifiche, poi torna all’app. La pagina indicherà **Connessa**.

Le notifiche arrivano man mano che vengono ricevute. Se il telefono è offline, l’app le conserva e le invia in seguito. La scheda prende il nome dal modello del telefono e indica **In attesa del telefono** finché il telefono non invia i primi dati.

Se hai un orologio Wear OS abbinato allo stesso telefono Android, installa The Machine anche sull’orologio per acquisire la voce, gestire le tue attività e prendere appunti durante le riunioni. Consulta [App per smartwatch Wear OS](wear-os.md).

### Oppure tramite l’app OpenClaw

Su una Machine ospitata:

1. Installa OpenClaw da Google Play sul telefono.
2. Nella dashboard, apri **Connessioni**, poi **Altro**, seleziona Android notifications, premi **Usa invece l’app OpenClaw**, poi **Mostra un codice di configurazione**.
3. Nell’app OpenClaw, aggiungi un Gateway e scansiona il codice. Torna alla dashboard e premi **Approva**.
4. Quando l’app lo chiede, consenti l’accesso alle notifiche. Poi attiva Forward Notification Events nelle impostazioni dell’app, così le notifiche arrivano man mano che vengono ricevute e non solo durante il controllo ogni 10 minuti.

Sul tuo computer, abbina il telefono nell’app OpenClaw, poi esegui `assistant connect android`.

## Rimuovi un telefono

Nella dashboard: apri **Connessioni**, seleziona Android, poi premi **Rimuovi** accanto al telefono. Il telefono smette subito di inviare dati e vengono eliminati anche quelli inviati ma non ancora letti. Quelli già importati restano. Per collegarlo di nuovo, apri **Notifiche Android** in **Aggiungine un altro** nell’app The Machine sul telefono. Quando la pagina indica **In attesa del telefono**, premi **Riprova** per configurarlo da capo.

## Telefono non connesso

Apri l’app The Machine sul telefono. Se la scheda indica che l’accesso alle notifiche è disattivato, premi di nuovo **Consenti l’accesso alle notifiche** nell’app.

Se il telefono è abbinato tramite l’app OpenClaw, apri l’app OpenClaw sul telefono. Per abbinare un nuovo telefono:

- Su una Machine ospitata: premi **Mostra un codice di configurazione** e scansionalo nell’app OpenClaw, come descritto in Collega il telefono.
- Sul tuo computer: esegui `openclaw qr` in un terminale, poi scansiona il codice nell’app OpenClaw.

## Rimuovi la connessione

- Nella dashboard: apri **Connessioni**, seleziona Android, poi **Dettagli** e **Disconnetti**. Tutti i telefoni smettono di inviare dati.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto al telefono nella pagina di configurazione.

## Rimuovi la connessione dal telefono

Disattiva l’accesso alle notifiche per l’app The Machine nelle impostazioni di Android, oppure per l’app OpenClaw, o rimuovi l’abbinamento del telefono nell’app OpenClaw. Per le chiamate, disattiva l’accesso al registro chiamate per l’app The Machine.
