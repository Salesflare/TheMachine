---
title: Notifiche Android
area: connections
summary: Le notifiche e le chiamate del tuo telefono Android, tramite l’app The Machine. Legge soltanto.
covers: connector:android
code: onboarding.py, machine/sources/phone_app.py, machine/sources/exclusions.py, helpers/android-notifications.mjs
site: Allow notification access, Allow call log access, Use the OpenClaw app instead, Show a setup code, Approve, Remove
translated: bda1a3e8b2a76951
---
## Cosa legge

Le notifiche del tuo telefono Android, tramite l’app The Machine. I codici monouso restano fuori, così come le notifiche continue, per esempio quelle della musica. Restano fuori anche le nuove notifiche di posta e chat di un’app che la tua Machine legge già tramite una propria connessione, come Gmail, Slack o Signal, finché quella connessione funziona. Le chiamate, i promemoria e gli eventi di quelle app continuano ad arrivare.

Per un’app con più account, come Gmail o Slack, restano fuori solo le notifiche dell’account collegato, quando la riga dell’account nella notifica corrisponde esattamente all’indirizzo o al workspace di quell’account. Senza una connessione, o se ha un problema, le notifiche arrivano. Quelle già arrivate restano.

I messaggi nella chat con il bot Telegram della tua Machine sono avvisi della Machine stessa. Vengono conservati, ma non vengono mai letti per creare attività e non vengono mai indicati come origine di un’attività.

Le notifiche delle altre app arrivano sempre, comprese quelle di WhatsApp, Teams, LinkedIn, X, Salesflare e Google Calendar. Le rispettive connessioni leggono solo una parte delle notifiche oppure non riescono a capire a quale account si riferisce una notifica. Tramite l’app OpenClaw, invece, le notifiche di WhatsApp, Telegram, Signal e Discord restano fuori.

Se arrivano più messaggi di seguito nella stessa chat, vengono ricevuti tutti, fino agli ultimi 30, anche quando la notifica mostra solo il più recente.

Anche le persone che ti scrivono su Messenger, Instagram o via SMS vengono aggiunte al tuo Graph, anche se la notifica appare solo sul telefono. Se il nome completo corrisponde a una persona che conosci, viene collegato a quella persona. Altrimenti, la chat resta separata e puoi unirla a un contatto. Se conosci due persone con quel nome, non viene collegata a nessuna delle due. Un solo nome di battesimo, un nickname o un SMS di una persona nuova non vengono collegati a nessuno.

Le tue risposte in queste app non compaiono nelle notifiche, quindi la tua Machine non dirà mai che non hai risposto.

Le notifiche di nuovi messaggi da LinkedIn, X, Teams e Intercom possono chiedere alla tua Machine di controllare prima l’app collegata. Se riesce ad associare un’anteprima a una chat di LinkedIn, X o Teams, la mostra nella [Posta in arrivo](inbox.md) finché non arriva il messaggio completo.

### Chiamate

L’app The Machine può anche ricevere le chiamate: in entrata, in uscita, perse e rifiutate, con il numero e il paese, l’indicazione che il chiamante ha nascosto il numero, il nome del contatto mostrato dal telefono, l’ora, la durata e l’app usata per chiamare, se non è quella del telefono.

Le chiamate hanno una connessione separata dalle notifiche. Nell’app, apri **Connessioni**, poi **Altro**, scegli le chiamate Android e premi **Consenti l’accesso al registro chiamate**. L’app spiega cosa verrà condiviso, poi Android chiede l’autorizzazione per accedere al registro chiamate. Se un telefono invia solo le chiamate, le sue notifiche risultano disattivate e la tua Machine non ti chiederà di attivarle.

Vengono importate prima le chiamate degli ultimi 30 giorni, poi quelle nuove in background. Le chiamate appaiono nella cronologia e vengono collegate alle persone tramite il numero. Arrivano solo alla tua Machine, mai al Network.

Ogni chiamata appare una sola volta, anche se reinstalli l’app, passi a un nuovo telefono o ne colleghi un secondo. Se una chiamata compare più volte nell’elenco, viene unificata automaticamente.

Le chiamate arrivano sulla scheda del telefono in **Connessioni** e vengono conteggiate separatamente dalle notifiche. La voce Chiamate Android mostra lo stato Connessa e il nome del telefono mentre questo invia le chiamate. **Apri la scheda** apre quella scheda. Se disattivi l’accesso al registro chiamate, lo stato Connessa scompare al successivo collegamento del telefono.

Per interrompere la condivisione, disattiva l’accesso al registro chiamate per l’app The Machine nelle impostazioni Android oppure rimuovi il telefono. Le chiamate già arrivate restano.

## Cosa può fare

Niente sul telefono. Legge soltanto le notifiche e, dopo che dai il consenso, le chiamate.

## Collegare il telefono

1. Installa l’app The Machine da Google Play e accedi.
2. Nell’app, apri **Connessioni**, poi **Altro**, scegli le notifiche Android e premi **Consenti l’accesso alle notifiche**.
3. Attiva The Machine nella schermata di Android per l’accesso alle notifiche, poi torna all’app. La pagina mostrerà Connessa.

Le notifiche arrivano man mano che vengono ricevute. Se il telefono è offline, l’app le conserva e le invia in seguito. La scheda prende il nome dal modello del telefono e mostra **In attesa del telefono** finché il telefono non invia i primi dati.

Se hai abbinato un orologio Wear OS allo stesso telefono Android, installa The Machine anche sull’orologio per registrare la voce, gestire le attività e prendere appunti delle riunioni. Vedi [App per smartwatch Wear OS](wear-os.md).

### Oppure tramite l’app OpenClaw

Funziona solo su una Machine che usa ancora OpenClaw. In tutti gli altri casi, usa l’app The Machine.

Su una Machine ospitata:

1. Installa OpenClaw da Google Play sul telefono.
2. Nella dashboard, apri **Connessioni**, poi **Altro**, scegli le notifiche Android, premi **Usa invece l’app OpenClaw**, quindi **Mostra un codice di configurazione**.
3. Nell’app OpenClaw, aggiungi un Gateway e scansiona il codice. Torna alla dashboard e premi **Approva**.
4. Consenti l’accesso alle notifiche quando richiesto dall’app. Poi attiva Forward Notification Events nelle impostazioni dell’app, così le notifiche arrivano man mano che vengono ricevute e non solo durante il controllo ogni 10 minuti.

Sul tuo computer, abbina il telefono nell’app OpenClaw, poi esegui `assistant connect android`.

## Rimuovere un telefono

Nella dashboard: apri **Connessioni**, poi Android, quindi premi **Rimuovi** accanto al telefono. Smetterà subito di inviare dati e verranno rimossi anche quelli inviati ma non ancora letti. Quelli già importati restano. Per collegarlo di nuovo, apri **Notifiche Android** in **Aggiungine un altro** nell’app The Machine sul telefono. Quando la pagina mostra **In attesa del telefono**, premi **Riprova** per configurare di nuovo il collegamento.

## Telefono non connesso

Apri l’app The Machine sul telefono. La scheda mostra **In attesa del telefono** finché il telefono non si collega, di solito entro pochi minuti. Se la scheda indica che l’accesso alle notifiche è disattivato, premi di nuovo **Consenti l’accesso alle notifiche** nell’app.

Se il telefono è abbinato tramite l’app OpenClaw, apri l’app OpenClaw sul telefono. Per un telefono nuovo, devi prima abbinarlo:

- Su una Machine ospitata: premi **Mostra un codice di configurazione** e scansionalo nell’app OpenClaw, come descritto in Collegare il telefono.
- Sul tuo computer: esegui `openclaw qr` in un terminale, poi scansiona il codice nell’app OpenClaw.

## Disconnettere il telefono

- Nella dashboard: apri **Connessioni**, poi Android, quindi **Dettagli** e **Disconnetti**. Tutti i telefoni smetteranno di inviare dati.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto al telefono nella pagina di configurazione.

## Rimuoverlo dal telefono

Disattiva l’accesso alle notifiche per l’app The Machine nelle impostazioni Android. Se hai collegato il telefono tramite l’app OpenClaw, disattiva l’accesso per quell’app oppure annulla l’abbinamento del telefono al suo interno. Per le chiamate, disattiva l’accesso al registro chiamate per l’app The Machine.
