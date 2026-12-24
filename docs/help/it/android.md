---
title: Notifiche Android
area: connections
summary: Le notifiche e le chiamate del tuo telefono Android, tramite l’app The Machine. Legge soltanto.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 36c16ea3e1e8db54
---
## Cosa legge

Le notifiche del tuo telefono Android, tramite l’app The Machine. I codici monouso restano esclusi, così come le notifiche persistenti, per esempio quelle della musica. Restano escluse anche le notifiche di nuovi messaggi ed email da un’app che la tua Machine legge già tramite una sua connessione, come Gmail, Slack o Signal, finché la connessione funziona. Le chiamate, i promemoria e gli eventi di quelle app vengono comunque ricevuti.

Se un’app ha più account, come Gmail o Slack, restano escluse solo le notifiche dell’account connesso, quando la riga dell’account nella notifica corrisponde esattamente all’indirizzo o all’area di lavoro di quell’account. Se non c’è una connessione o se ha un problema, vengono ricevute. Le notifiche già ricevute restano.

I messaggi nella chat con il bot Telegram della tua Machine sono notifiche a sé. Vengono conservati, ma non vengono mai letti per creare attività e non vengono mai indicati come origine di un’attività.

Le notifiche delle altre app vengono sempre ricevute, comprese quelle di WhatsApp, Teams, LinkedIn, X, Salesflare e Google Calendar, perché le relative connessioni leggono solo una parte delle notifiche oppure non riescono a capire a quale account si riferisce una notifica. Tramite l’app OpenClaw, le notifiche di WhatsApp, Telegram, Signal e Discord restano escluse.

Anche chi ti scrive su Messenger, Instagram o via SMS fa parte del tuo Graph, anche quando il messaggio appare solo sul telefono. Se il nome completo corrisponde a una sola persona che conosci, il messaggio viene collegato a quella persona. Altrimenti, la chat resta indipendente e puoi unirla a un’altra. Se due persone che conosci hanno lo stesso nome, il messaggio non viene collegato a nessuna delle due. Un nome, un nickname o un SMS di una persona che non conosci non viene collegato a nessuno.

Le tue risposte in queste app non compaiono in una notifica, quindi la tua Machine non dirà mai che non hai risposto.

Le notifiche di nuovi messaggi da LinkedIn, X, Teams e Intercom possono chiedere alla tua Machine di controllare prima l’app connessa. Se riesce ad associare un’anteprima a una chat di LinkedIn, X o Teams, la mostra nella [Posta in arrivo](inbox.md) finché non arriva il messaggio completo.

### Chiamate

L’app The Machine può ricevere anche le tue chiamate: in entrata, in uscita, perse e rifiutate. Registra il numero e il relativo Paese, se il chiamante lo ha nascosto, il nome del contatto mostrato dal telefono, l’ora, la durata e l’app usata per chiamare, se non è quella predefinita del telefono.

Le chiamate hanno una connessione separata dalle notifiche: nell’app, apri **Connessioni**, poi **Altro**, seleziona le chiamate Android e premi **Consenti l’accesso al registro chiamate**. L’app spiega cosa viene condiviso, poi Android chiede l’autorizzazione per accedere al registro chiamate. Se un telefono invia solo le chiamate, le notifiche risultano disattivate e la tua Machine non ti chiede di attivarle.

All’inizio vengono importate le chiamate degli ultimi 30 giorni, poi quelle nuove vengono ricevute in background. Le chiamate compaiono nella cronologia e vengono collegate alle persone tramite il loro numero. Vengono inviate solo alla tua Machine, mai al Network.

Le chiamate compaiono nella scheda del telefono in **Connessioni**, separate dalle notifiche. Le chiamate Android risultano Connesse e mostrano il nome del telefono mentre questo invia le chiamate. **Apri la scheda** apre quella scheda. Se disattivi l’accesso al registro chiamate, lo stato Connesso scompare al successivo check-in del telefono.

Per interrompere la condivisione, disattiva l’accesso al registro chiamate per l’app The Machine nelle impostazioni Android oppure rimuovi il telefono. Le chiamate già ricevute restano.

## Cosa può fare

Niente sul tuo telefono. Legge soltanto le notifiche e, dopo che dai il consenso, le chiamate.

## Connetti il telefono

1. Installa l’app The Machine da Google Play e accedi.
2. Nell’app, apri **Connessioni**, poi **Altro**, seleziona le notifiche Android e premi **Consenti l’accesso alle notifiche**.
3. Attiva The Machine nella schermata di Android per l’accesso alle notifiche, poi torna nell’app. La pagina mostrerà lo stato Connesso.

Le notifiche verranno ricevute man mano che arrivano. Se il telefono è offline, l’app le conserva e le invia in seguito. La scheda prende il nome dal modello del telefono e mostra In attesa del telefono finché il telefono non invia i primi dati.

Se hai associato un orologio Wear OS allo stesso telefono Android, installa The Machine anche sull’orologio per registrare la voce, gestire le tue attività e prendere appunti sulle riunioni. Scopri di più nell’articolo sull’[App Wear OS per smartwatch](wear-os.md).

### Oppure tramite l’app OpenClaw

Su una Machine ospitata:

1. Installa OpenClaw da Google Play sul telefono.
2. Nella dashboard, apri **Connessioni**, poi **Altro**, seleziona le notifiche Android, premi **Usa invece l’app OpenClaw**, poi **Mostra un codice di configurazione**.
3. Nell’app OpenClaw, aggiungi un Gateway e scansiona il codice. Torna alla dashboard e premi **Approva**.
4. Quando l’app te lo chiede, consenti l’accesso alle notifiche. Poi attiva Inoltra eventi di notifica nelle impostazioni dell’app, così le notifiche vengono ricevute man mano che arrivano, non solo durante il controllo ogni 10 minuti.

Sul tuo computer, associa il telefono nell’app OpenClaw, poi esegui `assistant connect android`.

## Rimuovi un telefono

Nella dashboard: apri **Connessioni**, seleziona Android, poi premi **Rimuovi** accanto al telefono. Il telefono smette subito di inviare dati e vengono eliminate anche le notifiche inviate ma non ancora lette. Quelle già ricevute restano. Per collegare di nuovo il telefono, nell’app The Machine sul telefono apri **Notifiche Android** in **Aggiungine un altro**. Quando la pagina mostra **In attesa del telefono**, premi **Riprova** per configurare di nuovo la connessione.

## Telefono non connesso

Apri l’app The Machine sul telefono. La scheda mostra **In attesa del telefono** finché il telefono non effettua il check-in, di solito entro qualche minuto. Se la scheda indica che l’accesso alle notifiche è disattivato, premi di nuovo **Consenti l’accesso alle notifiche** nell’app.

Se hai associato il telefono tramite l’app OpenClaw, aprila sul telefono. Per associare un nuovo telefono, segui prima questi passaggi:

- Su una Machine ospitata: premi **Mostra un codice di configurazione** e scansionalo nell’app OpenClaw, come indicato in Connetti il telefono.
- Sul tuo computer: esegui `openclaw qr` in un terminale, poi scansiona il codice nell’app OpenClaw.

## Scollega la connessione

- Nella dashboard: apri **Connessioni**, seleziona Android, poi **Dettagli** e **Disconnetti**. Tutti i telefoni smettono di inviare dati.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto al telefono nella pagina di configurazione.

## Rimuovi la connessione dal telefono

Disattiva l’accesso alle notifiche per l’app The Machine nelle impostazioni Android, oppure per l’app OpenClaw, oppure annulla l’associazione del telefono nell’app OpenClaw. Per le chiamate, disattiva l’accesso al registro chiamate per l’app The Machine.
