---
title: Notifiche Android
area: connections
summary: Le notifiche e le chiamate sul tuo telefono Android, tramite l’app The Machine. Vengono solo lette.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: 77c720e88e578ac8
---
## Cosa legge

Le notifiche sul tuo telefono Android, tramite l’app The Machine. I codici monouso non vengono inoltrati, né le notifiche persistenti come quelle della musica. Lo stesso vale per le notifiche di nuove email e chat da un’app che la tua Machine legge già tramite una sua connessione, come Gmail, Slack o Signal, finché la connessione funziona. Le chiamate, i promemoria e gli eventi di quelle app vengono comunque inoltrati.

Se un’app ha più account, come Gmail o Slack, non vengono inoltrate solo le notifiche dell’account connesso, quando la riga dell’account nella notifica corrisponde esattamente all’indirizzo o all’area di lavoro di quell’account. Se non c’è una connessione, o se ha un problema, vengono inoltrate. Le notifiche già ricevute restano.

I messaggi nella chat con il bot Telegram della tua Machine sono notifiche a sé. Vengono conservati, ma non vengono mai letti per creare attività né indicati come fonte di un’attività.

Le notifiche delle altre app vengono sempre inoltrate, incluse quelle di WhatsApp, Teams, LinkedIn, X, Salesflare e Google Calendar, perché le relative connessioni leggono solo una parte di ciò che notificano oppure non riescono a capire a quale account si riferisce una notifica. Tramite l’app OpenClaw, invece, le notifiche di WhatsApp, Telegram, Signal e Discord non vengono inoltrate.

Anche le persone che ti scrivono su Messenger, Instagram o via SMS entrano nel tuo Graph, anche se la notifica è visibile solo sul telefono. Se il nome completo corrisponde a una persona che conosci, viene collegato al suo profilo. Altrimenti, la chat resta indipendente e puoi unirla a un profilo. Se due persone che conosci hanno lo stesso nome, non viene collegata a nessuna delle due. Un nome, un nickname o un messaggio di una persona nuova non viene collegato a nessuno.

Le tue risposte in queste app non compaiono nelle notifiche, quindi la tua Machine non dirà mai che non hai risposto lì.

Le notifiche di nuovi messaggi da LinkedIn, X, Teams e Intercom possono chiedere alla tua Machine di controllare prima l’app connessa. Se riesce ad associare un’anteprima a una chat di LinkedIn, X o Teams, la mostra nella [Posta in arrivo](inbox.md) finché non arriva il messaggio completo.

### Chiamate

L’app The Machine può inoltrare anche le chiamate: in entrata, in uscita, perse e rifiutate. Include il numero e il relativo Paese, se il chiamante ha nascosto il numero, il nome del contatto mostrato dal telefono, l’ora, la durata e l’app usata per chiamare, se diversa da quella del telefono.

Le chiamate hanno una connessione separata dalle notifiche: nell’app, apri **Connessioni**, poi **Altro**, seleziona le chiamate Android e tocca **Consenti l’accesso al registro chiamate**. L’app spiega cosa viene inoltrato, poi Android chiede l’accesso al registro chiamate. Se un telefono inoltra solo le chiamate, le notifiche risultano disattivate e la tua Machine non ti chiede di attivarle.

Vengono importati prima gli ultimi 30 giorni, poi le nuove chiamate in background. Le chiamate compaiono nella cronologia e vengono collegate alle persone tramite il loro numero. Vanno solo alla tua Machine, mai al Network.

Le chiamate compaiono nella scheda del telefono in **Connessioni**, separate dalle notifiche. Le chiamate Android risultano Connesse, con il nome del telefono, mentre quel telefono le inoltra. **Apri la scheda** apre la scheda. Se disattivi l’accesso al registro chiamate, lo stato non risulterà più Connesso dopo il successivo accesso del telefono.

Per interrompere l’inoltro, disattiva l’accesso al registro chiamate per l’app The Machine nelle impostazioni di Android oppure rimuovi il telefono. Le chiamate già ricevute restano.

## Cosa può fare

Niente sul telefono. Legge solo le notifiche e, dopo che hai dato il consenso, le chiamate.

## Collegamento

1. Installa l’app The Machine da Google Play e accedi.
2. Nell’app, apri **Connessioni**, poi **Altro**, seleziona le notifiche Android e tocca **Consenti l’accesso alle notifiche**.
3. Attiva The Machine nella schermata di Android per l’accesso alle notifiche, poi torna all’app. La pagina indicherà che la connessione è attiva.

Le notifiche vengono inoltrate man mano che arrivano. Se il telefono è offline, l’app le conserva e le invia in seguito. La scheda riporta il modello del telefono e indica **In attesa del telefono** finché il telefono non invia i primi dati.

Se hai abbinato un orologio Wear OS allo stesso telefono Android, installa The Machine anche sull’orologio per acquisire la voce, consultare le tue attività e prendere appunti sulle riunioni. Vedi [App per smartwatch Wear OS](wear-os.md).

### In alternativa, tramite l’app OpenClaw

Con una Machine ospitata:

1. Installa OpenClaw da Google Play sul telefono.
2. Nella dashboard, apri **Connessioni**, poi **Altro**, seleziona le notifiche Android, tocca **Usa invece l’app OpenClaw**, poi **Mostra un codice di configurazione**.
3. Nell’app OpenClaw, aggiungi un Gateway e scansiona il codice. Torna alla dashboard e tocca **Approva**.
4. Consenti l’accesso alle notifiche quando l’app te lo chiede. Poi attiva **Inoltra eventi di notifica** nelle impostazioni dell’app, così le notifiche vengono inoltrate man mano che arrivano e non solo durante il controllo ogni 10 minuti.

Sul tuo computer, abbina il telefono nell’app OpenClaw, poi esegui `assistant connect android`.

## Rimuovere un telefono

Nella dashboard: apri **Connessioni**, seleziona Android, poi tocca **Rimuovi** accanto al telefono. L’invio si interrompe subito e vengono eliminati anche i dati inviati ma non ancora letti. Quelli già ricevuti restano. Per collegare di nuovo il telefono, nell’app The Machine sul telefono apri **Notifiche Android** sotto **Aggiungine un altro**. Se la pagina indica **In attesa del telefono**, tocca **Riprova** per configurarlo da capo.

## Telefono non connesso

Apri l’app The Machine sul telefono. La scheda indica **In attesa del telefono** finché il telefono non si collega, di solito entro pochi minuti. Se la scheda indica che l’accesso alle notifiche è disattivato, tocca di nuovo **Consenti l’accesso alle notifiche** nell’app.

Se il telefono è abbinato tramite l’app OpenClaw, apri l’app OpenClaw sul telefono. Un nuovo telefono deve prima essere abbinato:

- Con una Machine ospitata: tocca **Mostra un codice di configurazione** e scansionalo nell’app OpenClaw, come descritto in Collegamento.
- Sul tuo computer: esegui `openclaw qr` in un terminale, poi scansiona il codice nell’app OpenClaw.

## Rimuoverla

- Nella dashboard: apri **Connessioni**, seleziona Android, poi **Dettagli** e **Disconnetti**. Tutti i telefoni smetteranno di inviare dati.
- Con una Machine ospitata, puoi anche toccare **Rimuovi** accanto al telefono nella pagina di configurazione.

## Rimuoverla dal telefono

Disattiva l’accesso alle notifiche per l’app The Machine nelle impostazioni di Android. Se hai collegato il telefono tramite l’app OpenClaw, disattiva l’accesso per quell’app oppure rimuovi l’abbinamento del telefono. Per le chiamate, disattiva l’accesso al registro chiamate per l’app The Machine.
