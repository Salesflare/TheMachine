---
title: Notifiche Android
area: connections
summary: Le notifiche e le chiamate del tuo telefono Android, tramite l’app The Machine. L’app legge soltanto.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 77c720e88e578ac8
---
## Cosa legge

Le notifiche del tuo telefono Android, tramite l’app The Machine. I codici monouso non vengono incluse, così come le notifiche continue, per esempio quelle della musica. Non vengono incluse neanche le notifiche di nuove email e chat di un’app che la tua Machine legge già tramite una propria connessione, come Gmail, Slack o Signal, finché la connessione funziona. Le chiamate, i promemoria e gli eventi di queste app continuano ad arrivare.

Se un’app ha più account, come Gmail o Slack, non vengono incluse solo le notifiche dell’account connesso, e solo quando il campo dell’account nella notifica corrisponde esattamente all’indirizzo o all’area di lavoro di quell’account. Se non c’è una connessione o se ha un problema, arrivano. Le notifiche già ricevute restano.

I messaggi nella chat con il bot Telegram della tua Machine sono notifiche a sé. Vengono conservati, ma non vengono mai letti per ricavarne attività né mostrati come origine di un’attività.

Le notifiche delle altre app arrivano sempre, incluse quelle di WhatsApp, Teams, LinkedIn, X, Salesflare e Google Calendar, perché le relative connessioni leggono solo una parte delle notifiche oppure non possono capire a quale account si riferisce una notifica. Tramite l’app OpenClaw, le notifiche di WhatsApp, Telegram, Signal e Discord non arrivano.

Anche chi ti scrive su Messenger, Instagram o tramite SMS entra nel tuo Graph, anche se il messaggio è visibile solo sul telefono. Se il nome completo corrisponde a una sola persona che conosci, il messaggio viene collegato a quella persona. Altrimenti la chat resta separata, ma puoi unirla. Se conosci due persone con quel nome, non viene collegata a nessuna delle due. Un nome, un nickname o un messaggio di una persona che non conosci non vengono collegati a nessuno.

Le tue risposte in queste app non compaiono nelle notifiche, quindi la tua Machine non dirà mai che non hai risposto lì.

Le notifiche di nuovi messaggi da LinkedIn, X, Teams e Intercom possono chiedere alla tua Machine di controllare prima l’app connessa. Se riesce ad associare un’anteprima a una chat di LinkedIn, X o Teams, la mostra nella [Posta in arrivo](inbox.md) finché non arriva il messaggio completo.

### Chiamate

L’app The Machine può ricevere anche le tue chiamate: in entrata, in uscita, perse e rifiutate. Include il numero e il relativo paese, se chi chiama ha nascosto il proprio numero, il nome del contatto mostrato dal telefono, l’ora, la durata e l’app usata per chiamare, se non è quella del telefono.

Le chiamate hanno una connessione separata dalle notifiche. Nell’app, apri **Connessioni**, poi **Altro**, seleziona Android calls e tocca **Consenti l’accesso al registro chiamate**. L’app spiega dove vengono inviati i dati, poi Android chiede l’accesso al registro chiamate. Se un telefono invia solo le chiamate, le notifiche risultano disattivate e la tua Machine non ti chiede di attivarle.

All’inizio arrivano le chiamate degli ultimi 30 giorni, poi quelle nuove vengono sincronizzate in background. Le chiamate compaiono nella cronologia e vengono collegate alle persone tramite il loro numero. Arrivano solo alla tua Machine, mai al Network.

Le chiamate compaiono nella scheda del telefono in **Connessioni**, separate dalle notifiche. Android calls mostra lo stato Connesso e il nome del telefono mentre quel telefono invia le chiamate. **Apri la scheda** apre la scheda. Se disattivi l’accesso al registro chiamate, lo stato Connesso scompare quando il telefono si connette di nuovo.

Per interrompere l’invio, disattiva l’accesso al registro chiamate per l’app The Machine nelle impostazioni di Android oppure rimuovi il telefono. Le chiamate già ricevute restano.

## Cosa può fare

Niente sul tuo telefono. Legge solo le notifiche e, una volta che dai il consenso, le chiamate.

## Connetti il telefono

1. Installa l’app The Machine da Google Play e accedi.
2. Nell’app, apri **Connessioni**, poi **Altro**, seleziona Android notifications e tocca **Consenti l’accesso alle notifiche**.
3. Attiva The Machine nella schermata di Android per l’accesso alle notifiche, poi torna all’app. La pagina mostrerà Connesso.

Le notifiche inizieranno ad arrivare appena ricevute. Se il telefono è offline, l’app le conserva e le invia in seguito. La scheda usa il modello del telefono come nome e mostra In attesa del telefono finché il telefono non invia i primi dati.

Se hai associato un orologio Wear OS allo stesso telefono Android, installa The Machine anche sull’orologio per acquisire la voce, gestire le attività e prendere appunti durante le riunioni. Vedi [App per smartwatch Wear OS](wear-os.md).

### Oppure tramite l’app OpenClaw

Su una Machine ospitata:

1. Installa OpenClaw da Google Play sul telefono.
2. Nella dashboard, apri **Connessioni**, poi **Altro**, seleziona Android notifications, tocca **Usa invece l’app OpenClaw**, poi **Mostra un codice di configurazione**.
3. Nell’app OpenClaw, aggiungi un Gateway e scansiona il codice. Torna alla dashboard e tocca **Approva**.
4. Consenti l’accesso alle notifiche quando richiesto dall’app. Poi attiva Forward Notification Events nelle impostazioni dell’app, così le notifiche arrivano appena ricevute e non solo durante il controllo ogni 10 minuti.

Sul tuo computer, associa il telefono nell’app OpenClaw, poi esegui `assistant connect android`.

## Rimuovi un telefono

Nella dashboard: apri **Connessioni**, poi Android e tocca **Rimuovi** accanto al telefono. Il telefono smette subito di inviare dati e vengono eliminati anche quelli inviati ma non ancora letti. Quelli già ricevuti restano. Per connetterlo di nuovo, nell’app The Machine sul telefono apri **Notifiche Android** in **Aggiungine un altro**. Quando la pagina mostra **In attesa del telefono**, tocca **Riprova** per configurarlo da capo.

## Telefono non connesso

Apri l’app The Machine sul telefono. La scheda mostra **In attesa del telefono** finché il telefono non si connette, di solito entro pochi minuti. Se la scheda indica che l’accesso alle notifiche è disattivato, tocca di nuovo **Consenti l’accesso alle notifiche** nell’app.

Se il telefono è associato tramite l’app OpenClaw, apri l’app OpenClaw sul telefono. Per associare un nuovo telefono:

- Su una Machine ospitata: tocca **Mostra un codice di configurazione** e scansionalo nell’app OpenClaw, come descritto in Connetti il telefono.
- Sul tuo computer: esegui `openclaw qr` in un terminale, poi scansiona il codice nell’app OpenClaw.

## Rimuovi la connessione

- Nella dashboard: apri **Connessioni**, poi Android, **Dettagli** e infine **Disconnetti**. Tutti i telefoni smettono di inviare dati.
- Su una Machine ospitata puoi anche toccare **Rimuovi** accanto al telefono nella pagina di configurazione.

## Rimuovi la connessione dal telefono

Disattiva l’accesso alle notifiche per l’app The Machine nelle impostazioni di Android. Se hai connesso il telefono tramite l’app OpenClaw, disattiva l’accesso per quell’app oppure annulla l’associazione del telefono. Per le chiamate, disattiva l’accesso al registro chiamate per l’app The Machine.
