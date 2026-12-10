---
title: Notifiche Android
area: connections
summary: Le notifiche e le chiamate del tuo telefono Android, tramite l’app The Machine. Legge soltanto.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 8eac8c361d85eb41
---
## Cosa legge

Le notifiche del tuo telefono Android, tramite l’app The Machine. I codici monouso non vengono inoltrati, così come le notifiche persistenti, per esempio quelle della musica. Lo stesso vale per le notifiche di nuove email e chat da un’app che la tua Machine legge già tramite una propria connessione, come Gmail, Slack o Signal, finché la connessione funziona. Le chiamate, i promemoria e gli eventi di queste app vengono comunque inoltrati.

Se un’app ha più account, come Gmail o Slack, le notifiche dell’account collegato non vengono inoltrate solo quando il campo dell’account nella notifica corrisponde esattamente all’indirizzo o all’area di lavoro di quell’account. Se non c’è una connessione o se ha un problema, le notifiche vengono inoltrate. Quelle già ricevute rimangono.

Le notifiche delle altre app vengono sempre inoltrate, incluse quelle di WhatsApp, Teams, LinkedIn, X, Salesflare e Google Calendar, perché le loro connessioni leggono solo una parte dei contenuti di cui inviano notifiche o non riescono a stabilire a quale account si riferisca una notifica. Con l’app OpenClaw, le notifiche di WhatsApp, Telegram, Signal e Discord non vengono inoltrate.

### Chiamate

L’app The Machine può inoltrare anche le chiamate: in entrata, in uscita, perse e rifiutate, con il numero e il relativo prefisso internazionale, l’indicazione che chi chiama ha nascosto il numero, il nome del contatto mostrato dal telefono, l’ora, la durata e l’app usata per chiamare, se diversa da quella Telefono.

Le chiamate usano una connessione separata dalle notifiche: nell’app, apri **Connessioni**, poi **Altro**, seleziona le chiamate Android e tocca **Consenti l’accesso al registro chiamate**. L’app spiega cosa viene inviato e Android chiede l’accesso al registro chiamate. Se un telefono invia solo le chiamate, le notifiche risultano disattivate e la tua Machine non ti chiede di attivarle.

Vengono importati prima gli ultimi 30 giorni, poi le nuove chiamate in background. Le chiamate compaiono nella cronologia e sono associate alle persone tramite il loro numero. Vengono inviate solo alla tua Machine, mai al Network.

Le chiamate compaiono sulla scheda del telefono in **Connessioni**, conteggiate separatamente dalle notifiche. Chiamate Android mostra lo stato Connesso e il nome del telefono mentre questo invia le chiamate. **Apri la scheda** apre quella scheda. Se disattivi l’accesso al registro chiamate, lo stato non sarà più Connesso dopo il successivo controllo del telefono.

Per interrompere l’invio, disattiva l’accesso al registro chiamate per l’app The Machine nelle impostazioni Android oppure rimuovi il telefono. Le chiamate già ricevute rimangono.

## Cosa può fare

Niente sul tuo telefono. Legge solo le notifiche e, quando dai il consenso, le chiamate.

## Collega il telefono

1. Installa l’app The Machine da Google Play e accedi.
2. Nell’app, apri **Connessioni**, poi **Altro**, seleziona le notifiche Android e tocca **Consenti l’accesso alle notifiche**.
3. Nella schermata di Android dedicata all’accesso alle notifiche, attiva The Machine e poi torna all’app. La pagina mostrerà Connesso.

Le notifiche vengono inoltrate man mano che arrivano. Se il telefono è offline, l’app le conserva e le invia in seguito. La scheda riporta il modello del telefono e mostra **In attesa del telefono** finché il telefono non invia i primi dati.

Se hai abbinato un orologio Wear OS allo stesso telefono Android, installa The Machine anche sull’orologio per acquisire la voce, gestire le attività e prendere appunti delle riunioni. Consulta [App per smartwatch Wear OS](wear-os.md).

### Oppure tramite l’app OpenClaw

Su una Machine ospitata:

1. Installa OpenClaw da Google Play sul telefono.
2. Nella dashboard, apri **Connessioni**, poi **Altro**, seleziona le notifiche Android, tocca **Usa invece l’app OpenClaw** e poi **Mostra un codice di configurazione**.
3. Nell’app OpenClaw, aggiungi un Gateway e scansiona il codice. Torna alla dashboard e tocca **Approva**.
4. Consenti l’accesso alle notifiche quando l’app lo richiede. Poi, nelle impostazioni dell’app, attiva Inoltra eventi delle notifiche, così le notifiche arrivano man mano che vengono ricevute e non solo durante il controllo ogni 10 minuti.

Sul tuo computer, abbina il telefono nell’app OpenClaw, poi esegui `assistant connect android`.

## Rimuovi un telefono

Nella dashboard: apri **Connessioni**, seleziona Android e tocca **Rimuovi** accanto al telefono. L’invio si interrompe subito e vengono rimossi anche i dati inviati che non sono ancora stati letti. Quelli già importati rimangono. Per collegare di nuovo il telefono, apri **Notifiche Android** nella sezione **Aggiungine un altro** dell’app The Machine sul telefono. Se la pagina mostra **In attesa del telefono**, tocca **Riprova** per configurarlo da capo.

## Telefono non connesso

Apri l’app The Machine sul telefono. Se la scheda indica che l’accesso alle notifiche è disattivato, tocca di nuovo **Consenti l’accesso alle notifiche** nell’app.

Se hai abbinato il telefono tramite l’app OpenClaw, apri l’app OpenClaw sul telefono. Per collegare un nuovo telefono, devi prima abbinarlo:

- Su una Machine ospitata: tocca **Mostra un codice di configurazione** e scansiona il codice nell’app OpenClaw, come descritto in Collega il telefono.
- Sul tuo computer: esegui `openclaw qr` in un terminale, poi scansiona il codice nell’app OpenClaw.

## Rimuovi la connessione

- Nella dashboard: apri **Connessioni**, seleziona Android, tocca **Dettagli** e poi **Disconnetti**. Tutti i telefoni smetteranno di inviare dati.
- Su una Machine ospitata, puoi anche toccare **Rimuovi** accanto al telefono nella pagina di configurazione.

## Rimuovi la connessione dal telefono

Disattiva l’accesso alle notifiche per l’app The Machine nelle impostazioni Android, oppure per l’app OpenClaw, o rimuovi l’abbinamento del telefono nell’app OpenClaw. Per le chiamate, disattiva l’accesso al registro chiamate per l’app The Machine.
