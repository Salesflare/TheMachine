---
title: Notifiche Android
area: connections
summary: Le notifiche e le chiamate del tuo telefono Android, tramite l’app The Machine. Legge soltanto.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: b9149214f3273260
---
## Cosa legge

Le notifiche del tuo telefono Android, tramite l’app The Machine. Le notifiche con codici monouso non vengono inoltrate, così come quelle persistenti, per esempio quelle della musica. Non vengono inoltrate neanche le notifiche di nuove email e chat da un’app che la tua Machine legge già tramite una sua connessione, come Gmail, Slack o Signal, finché quella connessione funziona. Le chiamate, i promemoria e gli eventi di quelle app vengono comunque inoltrati.

Se un’app ha più account, come Gmail o Slack, non vengono inoltrate solo le notifiche dell’account connesso, e solo quando la riga dell’account nella notifica corrisponde esattamente all’indirizzo o all’area di lavoro di quell’account. Se non c’è una connessione, o se ha un problema, le notifiche vengono inoltrate. Quelle già ricevute restano.

I messaggi nella chat con il bot Telegram della tua Machine sono notifiche della tua Machine. Vengono conservati, ma non vengono mai letti per ricavare attività né indicati come origine di un’attività.

Le notifiche delle altre app vengono sempre inoltrate, incluse quelle di WhatsApp, Teams, LinkedIn, X, Salesflare e Google Calendar, perché le relative Connessioni leggono solo una parte delle notifiche oppure non riescono a capire a quale account si riferisce una notifica. Tramite l’app OpenClaw, le notifiche di WhatsApp, Telegram, Signal e Discord non vengono inoltrate.

Le notifiche di nuovi messaggi da LinkedIn, X, Teams e Intercom possono chiedere alla tua Machine di controllare prima l’app connessa. Se riesce ad associare un’anteprima a una chat di LinkedIn, X o Teams, la mostra nella [Posta in arrivo](inbox.md) finché non arriva il messaggio completo.

### Chiamate

L’app The Machine può inoltrare anche le chiamate: in arrivo, in uscita, senza risposta e rifiutate. Include il numero e il Paese, se chi chiama lo ha nascosto, il nome del contatto mostrato dal telefono, l’ora, la durata e l’app usata per la chiamata, se diversa da quella del telefono.

Le chiamate hanno una connessione separata dalle notifiche: nell’app, apri **Connessioni**, poi **Altro**, seleziona le chiamate Android e premi **Consenti l’accesso al registro chiamate**. L’app spiega dove vengono inviati i dati, poi Android chiede l’accesso al registro chiamate. Se un telefono invia solo le chiamate, le notifiche risultano disattivate e la tua Machine non ti chiede di attivarle.

All’inizio vengono importati gli ultimi 30 giorni, poi le nuove chiamate vengono inoltrate in background. Le chiamate compaiono nella cronologia e vengono collegate alle persone tramite il numero. Vengono inviate solo alla tua Machine, mai al Network.

Le chiamate compaiono nella scheda del telefono in **Connessioni**, separate dalle notifiche nel conteggio. Le chiamate Android risultano connesse e mostrano il nome del telefono mentre questo invia le chiamate. **Apri la scheda** apre quella scheda. Se disattivi l’accesso al registro chiamate, il telefono non risulterà più connesso al prossimo collegamento.

Per interrompere l’invio, disattiva l’accesso al registro chiamate dell’app The Machine nelle impostazioni di Android oppure rimuovi il telefono. Le chiamate già ricevute restano.

## Cosa può fare

Niente sul tuo telefono. Legge solo le notifiche e, se dai il consenso, le chiamate.

## Collegare il telefono

1. Installa l’app The Machine da Google Play e accedi.
2. Nell’app, apri **Connessioni**, poi **Altro**, seleziona le notifiche Android e premi **Consenti l’accesso alle notifiche**.
3. Attiva The Machine nella schermata di Android per l’accesso alle notifiche, poi torna all’app. La pagina indicherà che la connessione è attiva.

Le notifiche vengono inoltrate man mano che arrivano. Se il telefono è offline, l’app le conserva e le invia in seguito. La scheda prende il nome dal modello del telefono e mostra **In attesa del telefono** finché il telefono non invia i primi dati.

Se hai un orologio Wear OS abbinato allo stesso telefono Android, installa The Machine anche sull’orologio per registrare la voce, gestire le attività e prendere appunti sulle riunioni. Vedi [App per Wear OS](wear-os.md).

### Oppure tramite l’app OpenClaw

Su una Machine ospitata:

1. Installa OpenClaw da Google Play sul telefono.
2. Nella dashboard, apri **Connessioni**, poi **Altro**, seleziona le notifiche Android, premi **Usa invece l’app OpenClaw**, poi **Mostra un codice di configurazione**.
3. Nell’app OpenClaw, aggiungi un Gateway e scansiona il codice. Torna alla dashboard e premi **Approva**.
4. Quando l’app lo chiede, consenti l’accesso alle notifiche. Poi attiva Inoltra eventi di notifica nelle impostazioni dell’app, così le notifiche vengono inoltrate man mano che arrivano, non solo durante il controllo ogni 10 minuti.

Sul tuo computer, abbina il telefono nell’app OpenClaw, poi esegui `assistant connect android`.

## Rimuovere un telefono

Nella dashboard: apri **Connessioni**, poi Android, quindi premi **Rimuovi** accanto al telefono. L’invio si interrompe subito e vengono eliminati anche i dati inviati ma non ancora letti. Quelli già ricevuti restano. Per collegare di nuovo il telefono, apri **Notifiche Android** in **Aggiungine un altro** nell’app The Machine sul telefono. Quando la pagina mostra **In attesa del telefono**, premi **Riprova** per configurarlo da capo.

## Telefono non connesso

Apri l’app The Machine sul telefono. La scheda mostra **In attesa del telefono** finché non si collega, di solito entro pochi minuti. Se la scheda indica che l’accesso alle notifiche è disattivato, premi di nuovo **Consenti l’accesso alle notifiche** nell’app.

Se il telefono è abbinato tramite l’app OpenClaw, apri l’app OpenClaw sul telefono. Prima di usare un telefono nuovo, devi abbinarlo:

- Su una Machine ospitata: premi **Mostra un codice di configurazione** e scansionalo nell’app OpenClaw, come descritto in Collegare il telefono.
- Sul tuo computer: esegui `openclaw qr` in un terminale, poi scansiona il codice nell’app OpenClaw.

## Rimuovere la connessione

- Nella dashboard: apri **Connessioni**, poi Android, seleziona **Dettagli** e premi **Disconnetti**. Tutti i telefoni smetteranno di inviare dati.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto al telefono nella pagina di configurazione.

## Rimuovere la connessione dal telefono

Disattiva l’accesso alle notifiche dell’app The Machine nelle impostazioni di Android, oppure quello dell’app OpenClaw, oppure scollega il telefono nell’app OpenClaw. Per le chiamate, disattiva l’accesso al registro chiamate dell’app The Machine.
