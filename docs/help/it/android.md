---
title: Notifiche Android
area: connections
summary: Le notifiche e le chiamate sul tuo telefono Android, tramite l’app The Machine. Legge soltanto.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: c3462cc43df079d3
---
## Cosa legge

Le notifiche sul tuo telefono Android, tramite l’app The Machine. I codici monouso non vengono inoltrati, così come le notifiche persistenti, per esempio quelle della musica. Non vengono inoltrate nemmeno le notifiche di nuove email e chat da un’app che la tua Machine legge già tramite una propria connessione, come Gmail, Slack o Signal, finché quella connessione funziona. Le chiamate, i promemoria e gli eventi di queste app vengono comunque inoltrati.

Se un’app ha più account, come Gmail o Slack, non vengono inoltrate solo le notifiche dell’account connesso, e solo quando la riga dell’account nella notifica riporta esattamente l’indirizzo o lo spazio di lavoro di quell’account. Se non c’è una connessione o se non funziona, le notifiche vengono inoltrate. Quelle già ricevute restano.

Le notifiche delle altre app vengono sempre inoltrate, incluse quelle di WhatsApp, Teams, LinkedIn, X, Salesflare e Google Calendar, perché le loro connessioni leggono solo una parte di ciò che notificano o non riescono a identificare l’account a cui si riferisce una notifica. Tramite l’app OpenClaw, le notifiche di WhatsApp, Telegram, Signal e Discord non vengono inoltrate.

### Chiamate

L’app The Machine può inoltrare anche le chiamate: in entrata, in uscita, perse e rifiutate, con il numero e il relativo Paese, l’indicazione se chi chiama nasconde il numero, il nome del contatto mostrato dal telefono, l’ora, la durata e l’app di chiamata, se diversa da quella del telefono.

Le chiamate hanno una connessione separata dalle notifiche: nell’app, apri **Connessioni**, poi **Altro**, scegli le chiamate Android e premi **Consenti l’accesso al registro chiamate**. L’app spiega quali dati vengono inviati e poi Android chiede l’accesso al registro chiamate. Se un telefono invia solo le chiamate, le notifiche risultano disattivate e la tua Machine non ti chiede di attivarle.

All’inizio vengono importate le chiamate degli ultimi 30 giorni, poi arrivano quelle nuove in background. Le chiamate vengono mostrate nella cronologia e associate alle persone tramite il numero. Vengono inviate solo alla tua Machine, mai al Network.

Le chiamate compaiono nella scheda del telefono in **Connessioni**, conteggiate separatamente dalle notifiche. La voce Chiamate Android risulta **Connessa** e mostra il nome del telefono mentre questo invia le chiamate. **Apri la scheda** apre quella scheda. Se disattivi l’accesso al registro chiamate, lo stato non risulta più connesso al successivo controllo del telefono.

Per interrompere l’invio, disattiva l’accesso al registro chiamate per l’app The Machine nelle impostazioni di Android oppure rimuovi il telefono. Le chiamate già ricevute restano.

## Cosa può fare

Niente sul telefono. Legge solo le notifiche e, dopo che dai il consenso, le chiamate.

## Connetti il telefono

1. Installa l’app The Machine da Google Play e accedi.
2. Nell’app, apri **Connessioni**, poi **Altro**, scegli Notifiche Android e premi **Consenti l’accesso alle notifiche**.
3. Attiva The Machine nella schermata di Android dedicata all’accesso alle notifiche, poi torna nell’app. La pagina mostrerà **Connessa**.

Le notifiche vengono quindi inoltrate appena arrivano. Se il telefono è offline, l’app le conserva e le invia in seguito. La scheda prende il nome dal modello del telefono e mostra **In attesa del telefono** finché il telefono non invia la prima notifica.

### Oppure tramite l’app OpenClaw

Su una Machine ospitata:

1. Installa OpenClaw da Google Play sul telefono.
2. Nella dashboard, apri **Connessioni**, poi **Altro**, scegli Notifiche Android, premi **Usa invece l’app OpenClaw**, poi **Mostra un codice di configurazione**.
3. Nell’app OpenClaw, aggiungi un Gateway e scansiona il codice. Torna nella dashboard e premi **Approva**.
4. Consenti l’accesso alle notifiche quando te lo chiede l’app. Poi attiva **Inoltra eventi delle notifiche** nelle impostazioni dell’app, così le notifiche arrivano appena vengono ricevute e non solo durante il controllo ogni 10 minuti.

Sul tuo computer, abbina il telefono nell’app OpenClaw, poi esegui `assistant connect android`.

## Rimuovi un telefono

Nella dashboard: apri **Connessioni**, poi Android e premi **Rimuovi** accanto al telefono. Il telefono smette subito di inviare e vengono rimossi anche i dati inviati che non sono ancora stati letti. Quelli già ricevuti restano. Per connetterlo di nuovo, apri **Notifiche Android** sotto **Aggiungine un altro** nell’app The Machine sul telefono. Mentre la pagina mostra **In attesa del telefono**, premi **Riprova** per configurare di nuovo la connessione.

## Telefono non connesso

Apri l’app The Machine sul telefono. Se la scheda indica che l’accesso alle notifiche è disattivato, premi di nuovo **Consenti l’accesso alle notifiche** nell’app.

Se il telefono è stato abbinato tramite l’app OpenClaw, apri l’app OpenClaw sul telefono. Per un telefono nuovo, devi prima abbinarlo:

- Su una Machine ospitata: premi **Mostra un codice di configurazione** e scansiona il codice nell’app OpenClaw, come descritto in Connetti il telefono.
- Sul tuo computer: esegui `openclaw qr` in un terminale, poi scansiona il codice nell’app OpenClaw.

## Rimuovi la connessione

- Nella dashboard: apri **Connessioni**, poi Android e **Dettagli**, quindi premi **Disconnetti**. Tutti i telefoni smettono di inviare.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto al telefono nella pagina di configurazione.

## Rimuovi la connessione dal telefono

Disattiva l’accesso alle notifiche per l’app The Machine nelle impostazioni di Android, oppure per l’app OpenClaw, oppure annulla l’abbinamento del telefono nell’app OpenClaw. Per le chiamate, disattiva l’accesso al registro chiamate per l’app The Machine.
