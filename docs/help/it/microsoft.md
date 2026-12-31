---
title: Microsoft Outlook e Calendario
area: connections
summary: Email e riunioni di Outlook per Microsoft 365 e Outlook.com. L’email viene inviata solo dopo la tua approvazione.
covers: connector:outlook, connector:outlook_calendar
code: machine/sources/ms_graph.py, machine/people/ms_photos.py, onboarding.py, machine/fleet/mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: b300978d022b8565
---
## Cosa legge

- **Outlook**: tutte le tue email, quelle degli ultimi 7 giorni quando ti connetti e poi tutte le nuove.
- **Calendario Outlook**: le tue riunioni, solo in lettura.

Di solito le nuove email arrivano entro un minuto: Microsoft avvisa il servizio di hosting che nella tua casella è arrivata una nuova email, senza inviarne il contenuto. Il servizio di hosting chiede quindi alla tua Machine di controllare. Se questa funzione non è configurata, la tua Machine controlla ogni 5 minuti.

Prima dà un’occhiata alle email in Altro e alle newsletter: mittente, oggetto e poche parole. Se una è importante, la legge per intero e può trasformarla in un’attività.

Conserva anche il testo dei file PDF, Word, Excel e PowerPoint allegati alle tue email, come conoscenza e mai come attività. Vedi [File nelle tue email](gmail.md#files-in-your-email).

## Cosa può inviare e modificare

- Un’email da un’attività, solo dopo la tua approvazione. Viene inviata dall’indirizzo della casella, non da un alias.
- Una risposta viene inserita nella conversazione di Outlook a cui risponde.
- Puoi allegare file, per un totale massimo di 18 MB. Se non è possibile aggiungerne uno, non viene inviato nulla.
- Dopo che Outlook conferma la risposta, i messaggi della conversazione in Posta in arrivo vengono spostati in una cartella Posticipati per alcuni giorni (3, a meno che l’attività non indichi diversamente). Poi tornano nella Posta in arrivo, oppure quando qualcuno risponde, e non restano mai fuori oltre la scadenza.
- L’attività resta in **Per te** e mostra **Invio…** mentre Outlook controlla. Nel frattempo non puoi modificare la risposta. Se Outlook non la conferma, la conversazione resta dov’è e l’avviso rimane in **Per te**. Controlla Outlook prima di inviare di nuovo. Quando la risposta è stata gestita, premi **Segna come fatto**.

Il calendario non viene mai modificato.

Una reazione emoji di Gmail può comparire sulla relativa email. La connessione a Outlook non può inviare reazioni alle email.

## Foto di colleghi e contatti

A Microsoft viene anche chiesto il permesso di leggere i profili di base della tua organizzazione (nome, email e foto) e i tuoi contatti di Outlook. La tua Machine li usa solo per mostrare le foto, i ruoli e le aziende di persone già presenti nel tuo Graph, fino a 200 foto al giorno. Per chi non ha una foto, viene fatto un nuovo controllo dopo 30 giorni.

L’amministratore della tua organizzazione potrebbe dover approvare le foto dei colleghi. Se non lo fa, Outlook si connette comunque, ma senza queste foto. Per un account collegato prima di questa novità, viene creata un’attività: premi **Riconnetti** oppure **Non serve** per chiuderla definitivamente. Un account personale (Outlook.com, Hotmail) non ha colleghi, quindi l’attività chiede solo le foto dei contatti.

## Connetti Outlook

Su una Machine ospitata:

1. Apri la pagina di configurazione su app.themachine.computer/setup.
2. Premi **Collega Microsoft** e accedi.
3. Se Microsoft chiede l’approvazione dell’amministratore, invia il link all’amministratore di Microsoft 365 (**Copia link**). Una volta approvato, chiunque nella tua organizzazione può connettersi. Se sei l’amministratore, premi **Sono admin: approva ora**.

Oppure, nella dashboard: **Connessioni**, **Email**, seleziona Outlook e premi **Accedi con Microsoft**. Il link per l’amministratore si trova subito sotto il pulsante.

Sul tuo computer, dopo averlo [abbinato al tuo account](friends.md#a-machine-on-your-own-computer): apri **Connessioni**, poi **Email**, seleziona Outlook e premi **Accedi con Microsoft**. Email e calendario si connettono insieme. Dopo il passaggio su Microsoft, torni in **Connessioni** nella dashboard.

Per i team IT che hanno una propria app Microsoft Entra: apri **Usa la tua app** oppure esegui `assistant connect outlook`.

## Se la tua organizzazione lo blocca

Se in Connessioni vedi **Bloccato dalla tua organizzazione**, significa che le regole Microsoft della tua azienda impediscono l’accesso a The Machine. Riconnetterti non serve. Chiedi all’amministratore di consentirlo. La tua Machine riprova ogni 15 minuti e recupera tutto da sola.

Per l’amministratore, in Microsoft Entra:

1. Apri i log di accesso della persona e cerca l’app **The Machine** tra gli accessi non interattivi.
2. Nell’accesso non riuscito è indicata la regola di accesso condizionale che l’ha bloccato. Consenti l’app o la persona da lì.
3. Se non è indicata nessuna regola, controlla in Applicazioni aziendali che The Machine sia attiva e che la persona possa usarla.

The Machine legge le tue email dal proprio computer o server, non dal computer di lavoro. Una regola che richiede un dispositivo aziendale o la rete dell’ufficio ne impedisce l’accesso.

## Rimuovi la connessione

- Su una Machine ospitata: apri l’account in **Connessioni**, poi **Dettagli** e **Disconnetti**. Così rimuovi la posta e il calendario di Outlook per quell’account.
- Sul tuo computer: apri **Connessioni**, seleziona l’account, poi **Dettagli** e **Disconnetti**.

## Disinstalla su Microsoft

Microsoft non ci permette di revocare l’accesso, quindi rimuovilo anche da lì:

- Account aziendale o scolastico: myapps.microsoft.com
- Account personale: account.live.com/consent/Manage
