---
title: Notifiche Android
area: connections
summary: Le notifiche e le chiamate del tuo telefono Android, tramite l’app The Machine. Legge soltanto.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: e266ad36d7db15d7
---
## Cosa legge

Le notifiche del tuo telefono Android, tramite l’app The Machine. I codici monouso restano fuori, così come le notifiche persistenti, per esempio quelle della musica. Restano fuori anche le notifiche di nuove email e chat di un’app che la tua Machine legge già tramite una propria connessione, come Gmail, Slack o Signal, finché la connessione funziona. Le chiamate, i promemoria e gli eventi di quelle app continuano ad arrivare.

Se un’app ha più account, come Gmail o Slack, restano fuori solo le notifiche dell’account connesso, quando la riga dell’account nella notifica corrisponde esattamente all’indirizzo o all’area di lavoro di quell’account. Senza una connessione, o se si verifica un problema, arrivano. Le notifiche già arrivate restano.

I messaggi nella chat con il bot Telegram della tua Machine sono notifiche della Machine. Vengono conservati, ma non vengono mai letti come attività e non vengono mai indicati come origine di un’attività.

Le notifiche delle altre app arrivano sempre, incluse quelle di WhatsApp, Teams, LinkedIn, X, Salesflare e Google Calendar, perché le loro connessioni leggono solo una parte dei contenuti notificati oppure non possono stabilire a quale account si riferisce una notifica. Tramite l’app OpenClaw, le notifiche di WhatsApp, Telegram, Signal e Discord restano fuori.

Le notifiche dei nuovi messaggi di LinkedIn, X, Teams e Intercom possono chiedere alla tua Machine di controllare prima l’app connessa. Se riesce ad associare un’anteprima a una chat di LinkedIn, X o Teams, la mostra nella [Posta in arrivo](inbox.md) finché non arriva il messaggio completo.

### Chiamate

L’app The Machine può ricevere anche le tue chiamate: in entrata, in uscita, perse e rifiutate. Può ricevere il numero e il relativo Paese, sapere se chi chiama lo ha nascosto, il nome del contatto mostrato dal telefono, l’ora, la durata e l’app usata per chiamare, se non è quella del telefono.

Le chiamate hanno una connessione separata dalle notifiche: nell’app, apri **Connessioni**, poi **Altro**, scegli le chiamate Android e premi **Consenti l’accesso al registro chiamate**. L’app spiega cosa viene condiviso, poi Android chiede l’accesso al registro chiamate. Se un telefono invia solo le chiamate, le notifiche risultano disattivate e la tua Machine non ti chiede di attivarle.

Prima vengono importati gli ultimi 30 giorni, poi arrivano le nuove chiamate in background. Le chiamate compaiono nella cronologia e sono collegate alle persone tramite il numero. Vengono inviate solo alla tua Machine, mai al Network.

Le chiamate compaiono nella scheda del telefono in **Connessioni**, separate dalle sue notifiche. Le chiamate Android risultano Connesso, con il nome del telefono, finché il telefono invia le chiamate. **Apri la scheda** apre quella scheda. Se disattivi l’accesso al registro chiamate, lo stato Connesso scompare al successivo collegamento del telefono.

Per interrompere l’invio, disattiva l’accesso al registro chiamate per l’app The Machine nelle impostazioni di Android oppure rimuovi il telefono. Le chiamate già ricevute restano.

## Cosa può fare

Niente sul tuo telefono. Legge soltanto le notifiche e, dopo il tuo consenso, le chiamate.

## Connetterlo

1. Installa l’app The Machine da Google Play e accedi.
2. Nell’app, apri **Connessioni**, poi **Altro**, scegli le notifiche Android e premi **Consenti l’accesso alle notifiche**.
3. Attiva The Machine nella schermata di Android per l’accesso alle notifiche, poi torna all’app. La pagina mostrerà Connesso.

Le notifiche arrivano man mano che vengono ricevute. Se il telefono è offline, l’app le conserva e le invia in seguito. La scheda prende il nome dal modello del telefono e mostra In attesa del telefono finché il telefono non invia la prima notifica.

Se hai un orologio Wear OS associato allo stesso telefono Android, installa The Machine anche sull’orologio per acquisire la voce, gestire le attività e prendere appunti delle riunioni. Scopri di più nell’articolo [App per smartwatch Wear OS](wear-os.md).

### In alternativa, tramite l’app OpenClaw

Su una Machine ospitata:

1. Installa OpenClaw da Google Play sul telefono.
2. Nella dashboard, apri **Connessioni**, poi **Altro**, scegli le notifiche Android, premi **Usa invece l’app OpenClaw**, poi **Mostra un codice di configurazione**.
3. Nell’app OpenClaw, aggiungi un Gateway e scansiona il codice. Torna alla dashboard e premi **Approva**.
4. Consenti l’accesso alle notifiche quando l’app lo chiede. Poi attiva Inoltra gli eventi delle notifiche nelle impostazioni dell’app, così le notifiche arrivano man mano che vengono ricevute, non solo durante il controllo ogni 10 minuti.

Sul tuo computer, associa il telefono nell’app OpenClaw, poi esegui `assistant connect android`.

## Rimuovere un telefono

Nella dashboard, apri **Connessioni**, poi Android, quindi premi **Rimuovi** accanto al telefono. L’invio si interrompe subito e vengono rimossi anche i contenuti inviati che non erano ancora stati letti. Quelli già ricevuti restano. Per collegare di nuovo il telefono, nell’app The Machine sul telefono apri **Aggiungine un altro**, poi **Notifiche Android**. Se la pagina mostra **In attesa del telefono**, premi **Riprova** per configurarlo da capo.

## Telefono non connesso

Apri l’app The Machine sul telefono. Se la scheda indica che l’accesso alle notifiche è disattivato, premi di nuovo **Consenti l’accesso alle notifiche** nell’app.

Se il telefono è associato tramite l’app OpenClaw, apri l’app OpenClaw sul telefono. Un nuovo telefono deve prima essere associato:

- Su una Machine ospitata: premi **Mostra un codice di configurazione** e scansionalo nell’app OpenClaw, come descritto in Connetterlo.
- Sul tuo computer: esegui `openclaw qr` in un terminale, poi scansiona il codice nell’app OpenClaw.

## Rimuovere la connessione

- Nella dashboard, apri **Connessioni**, poi Android, **Dettagli** e infine **Disconnetti**. Tutti i telefoni smettono di inviare.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto al telefono nella pagina di configurazione.

## Rimuoverla dal telefono

Disattiva l’accesso alle notifiche per l’app The Machine nelle impostazioni di Android, oppure per l’app OpenClaw, oppure annulla l’associazione del telefono nell’app OpenClaw. Per le chiamate, disattiva l’accesso al registro chiamate per l’app The Machine.
