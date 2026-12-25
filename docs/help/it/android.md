---
title: Notifiche Android
area: connections
summary: Le notifiche e le chiamate del tuo telefono Android, tramite l’app The Machine.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/phone_threads.py, machine/sending/phone_reply.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: dfb0dac260bbdbec
---
## Cosa legge

Le notifiche del tuo telefono Android, tramite l’app The Machine. I codici monouso restano esclusi, così come le notifiche persistenti, per esempio quelle della musica. Restano escluse anche le notifiche di nuove email e chat di un’app che la tua Machine legge già tramite una propria connessione, come Gmail, Slack o Signal, finché la connessione funziona. Le chiamate, i promemoria e gli eventi di queste app continuano ad arrivare.

Se un’app ha più account, come Gmail o Slack, restano escluse solo le notifiche dell’account collegato, quando la riga dell’account nella notifica corrisponde esattamente all’indirizzo o all’area di lavoro di quell’account. Senza una connessione, o se la connessione ha un problema, le notifiche arrivano. Quelle già arrivate restano.

I messaggi nella chat con il bot Telegram della tua Machine sono notifiche a sé. Vengono conservati, ma non vengono mai letti per creare attività né indicati come origine di un’attività.

Le notifiche delle altre app arrivano sempre, incluse quelle di WhatsApp, Teams, LinkedIn, X, Salesflare e Google Calendar, perché le relative connessioni leggono solo una parte delle notifiche o non riescono a capire a quale account si riferisce una notifica. Tramite l’app OpenClaw, le notifiche di WhatsApp, Telegram, Signal e Discord restano escluse.

Anche le persone che ti scrivono su Messenger, Instagram o via SMS fanno parte del tuo Graph, anche quando solo il telefono mostra i messaggi. Se il nome completo corrisponde a una sola persona che conosci, il messaggio viene collegato a quella persona. Altrimenti la chat resta separata, ma puoi unirla a una persona. Se conosci due persone con lo stesso nome, la chat non viene collegata a nessuna delle due. Un nome, un nome utente o un SMS da una persona che non conosci non viene collegato a nessuno.

Le tue risposte in queste app non compaiono nelle notifiche, quindi la tua Machine non dirà mai che non hai risposto lì.

Le notifiche di nuovi messaggi da LinkedIn, X, Teams e Intercom possono chiedere alla tua Machine di controllare prima l’app collegata. Se riesce ad associare un’anteprima a una chat di LinkedIn, X o Teams, la mostra in [Posta in arrivo](inbox.md) finché non arriva il messaggio completo.

### Chiamate

L’app The Machine può ricevere anche le tue chiamate: in entrata, in uscita, perse e rifiutate, con il numero e il relativo Paese, l’indicazione se il chiamante ha nascosto il numero, il nome del contatto mostrato dal telefono, l’ora, la durata e l’app usata per chiamare, se diversa da quella del telefono.

Le chiamate hanno una connessione separata dalle notifiche: nell’app, apri **Connessioni**, poi **Altro**, seleziona le chiamate Android e premi **Consenti l’accesso al registro chiamate**. L’app spiega quali dati vengono inviati e poi Android chiede l’autorizzazione ad accedere al registro chiamate. Se un telefono invia solo le chiamate, le notifiche risultano disattivate e la tua Machine non ti chiede di attivarle.

Per prima cosa arrivano le chiamate degli ultimi 30 giorni, poi quelle nuove in background. Le chiamate compaiono nella cronologia e vengono collegate alle persone tramite il numero. Vengono inviate solo alla tua Machine, mai al Network.

Le chiamate compaiono sulla scheda del telefono in **Connessioni**, separate dalle notifiche. Chiamate Android indica «Connesso» e mostra il nome del telefono mentre questo invia le chiamate. **Apri la scheda** apre quella scheda. Se disattivi l’accesso al registro chiamate, lo stato non sarà più «Connesso» dopo il successivo accesso del telefono.

Per interrompere l’invio, disattiva l’accesso al registro chiamate per l’app The Machine nelle impostazioni Android oppure rimuovi il telefono. Le chiamate già arrivate restano.

## Cosa può fare

Legge le notifiche e, dopo la tua conferma, anche le chiamate. Non apre né scarta mai una notifica.

### Chat di Messenger e Instagram

Questa funzione è in fase di test e non è ancora disponibile per tutti. Se è disponibile, apri **Connessioni**, poi Android, nell’app sul telefono e premi **Attiva** accanto alle chat di Messenger e Instagram. Prima, l’app spiega quali dati vengono inviati.

- Cosa arriva: i messaggi contenuti nelle notifiche di Messenger o Instagram, con il mittente e l’ora, incluse le tue risposte. I messaggi più vecchi, le foto e i file restano esclusi.
- Risposte: una risposta che approvi viene inviata dal tuo account tramite la notifica della chat sul telefono. Solo testo.
- Quando non è possibile: se la notifica non è più presente perché hai letto la chat o l’hai rimossa con uno swipe, non puoi inviare una risposta da qui. La tua Machine ti dirà che non è stato inviato nulla e ti proporrà di aprire Messenger o Instagram. Lo stesso vale se il telefono è spento o fuori portata. Se ospiti la tua Machine e non usi il nostro relay, non può riattivare il telefono: tieni aperta l’app sul telefono mentre invii la risposta, altrimenti non verrà inviata e l’attività te lo dirà.

Premi **Disattiva** nello stesso punto per interrompere la funzione. I messaggi già arrivati restano. La funzione si interrompe solo su questo telefono; la scheda mostra eventuali altri telefoni che continuano a inviare le chat.

## Collegare il telefono

1. Installa l’app The Machine da Google Play e accedi.
2. Nell’app, apri **Connessioni**, poi **Altro**, seleziona le notifiche Android e premi **Consenti l’accesso alle notifiche**.
3. Nella schermata di accesso alle notifiche di Android, attiva The Machine e poi torna all’app. La pagina mostrerà «Connesso».

Le notifiche arrivano man mano che vengono ricevute. Se il telefono è offline, l’app le conserva e le invia in seguito. La scheda mostra il modello del telefono e indica **In attesa del telefono** finché il telefono non invia i primi dati.

Se hai abbinato un orologio Wear OS allo stesso telefono Android, installa The Machine anche sull’orologio per acquisire la voce, consultare le tue attività e prendere appunti sulle riunioni. Scopri di più nell’articolo [App per smartwatch Wear OS](wear-os.md).

### Oppure tramite l’app OpenClaw

Su una Machine ospitata:

1. Installa OpenClaw da Google Play sul telefono.
2. Nella dashboard, apri **Connessioni**, poi **Altro**, seleziona le notifiche Android, premi **Usa invece l’app OpenClaw** e poi **Mostra un codice di configurazione**.
3. Nell’app OpenClaw, aggiungi un Gateway e scansiona il codice. Torna alla dashboard e premi **Approva**.
4. Quando l’app lo chiede, consenti l’accesso alle notifiche. Poi, nelle impostazioni dell’app, attiva Forward Notification Events, così le notifiche arrivano man mano che vengono ricevute e non solo durante il controllo ogni 10 minuti.

Sul tuo computer, abbina il telefono nell’app OpenClaw, poi esegui `assistant connect android`.

## Rimuovere un telefono

Nella dashboard, apri **Connessioni**, poi Android, quindi premi **Rimuovi** accanto al telefono. L’invio si interrompe subito e vengono rimossi anche i contenuti inviati che non hai ancora letto. Quelli già ricevuti restano. Per collegare di nuovo il telefono, apri **Notifiche Android** sotto **Aggiungine un altro** nell’app The Machine sul telefono. Se la pagina indica **In attesa del telefono**, premi **Riprova** per configurarlo da capo.

## Telefono non connesso

Apri l’app The Machine sul telefono. La scheda indica **In attesa del telefono** finché il telefono non si collega, di solito entro pochi minuti. Se la scheda indica che l’accesso alle notifiche è disattivato, premi di nuovo **Consenti l’accesso alle notifiche** nell’app.

Se il telefono è abbinato tramite l’app OpenClaw, apri l’app OpenClaw sul telefono. Un nuovo telefono deve prima essere abbinato:

- Su una Machine ospitata: premi **Mostra un codice di configurazione** e scansionalo nell’app OpenClaw, come descritto in Collegare il telefono.
- Sul tuo computer: esegui `openclaw qr` in un terminale, poi scansiona il codice nell’app OpenClaw.

## Rimuovere la connessione

- Nella dashboard: apri **Connessioni**, poi Android, **Dettagli** e infine **Disconnetti**. Tutti i telefoni smettono di inviare dati.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto al telefono nella pagina di configurazione.

## Rimuovere la connessione dal telefono

Disattiva l’accesso alle notifiche per l’app The Machine nelle impostazioni Android. Se hai collegato il telefono tramite l’app OpenClaw, disattiva l’accesso anche per quell’app oppure rimuovi l’abbinamento dall’app. Per le chiamate, disattiva l’accesso al registro chiamate per l’app The Machine.
