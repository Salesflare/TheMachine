---
title: Microsoft Outlook e Calendario
area: connections
summary: Posta e riunioni di Outlook per Microsoft 365 e Outlook.com. Le email vengono inviate solo dopo la tua approvazione.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 4c7e37514a2e0251
---
## Cosa legge

- **Outlook**: tutta la posta degli ultimi 7 giorni al momento della connessione, poi tutti i nuovi messaggi.
- **Calendario Outlook**: le tue riunioni, in sola lettura.

Di solito i nuovi messaggi arrivano entro un minuto: Microsoft avvisa il servizio di hosting che c’è nuova posta in arrivo, senza inviargli i messaggi, e il servizio avvisa la tua Machine di controllare. Se questa funzione non è configurata, la tua Machine controlla ogni 5 minuti.

Prima controlla rapidamente i messaggi in Altro e le newsletter: mittente, oggetto e poche parole. Se uno è importante, lo legge per intero e può trasformarlo in un’attività.

Conserva anche il testo dei file PDF, Word, Excel e PowerPoint allegati alle email, come informazioni utili, mai come attività. Consulta [File nelle email](gmail.md#files-in-your-email).

## Cosa può inviare e modificare

- Un’email da un’attività, solo dopo la tua approvazione. Viene inviata dall’indirizzo della casella di posta, non da un alias.
- Una risposta viene inserita nella conversazione di Outlook a cui risponde.
- Gli allegati possono pesare fino a 18 MB in totale. Se non è possibile aggiungerne uno, non viene inviato nulla.
- Dopo che Outlook conferma la risposta, i messaggi della conversazione presenti nella Posta in arrivo vengono spostati in una cartella Posticipati per alcuni giorni (3, a meno che l’attività non indichi diversamente). Tornano nella Posta in arrivo allo scadere del periodo o quando qualcuno risponde, e non restano mai fuori oltre la scadenza.
- L’attività resta in **Per te** e mostra **Invio…** mentre Outlook controlla. In quel momento non puoi modificare la risposta. Se Outlook non riesce a confermare, la conversazione resta dov’è e l’avviso rimane in **Per te**. Controlla Outlook prima di inviare di nuovo. Una volta gestita la risposta, premi **Segna come fatto**.

Il calendario non viene mai modificato.

Un’email può mostrare una reazione emoji di Gmail. La connessione a Outlook non può inviare reazioni alle email.

## Foto di colleghi e contatti

Microsoft può anche leggere i profili di base delle persone nella tua organizzazione (nome, email e foto) e i tuoi contatti di Outlook. La tua Machine li usa solo per mostrare foto, ruoli e aziende delle persone già presenti nel tuo Graph, fino a 200 foto al giorno. Se una persona non ha una foto, la verifica viene ripetuta dopo 30 giorni.

L’amministratore della tua organizzazione potrebbe dover approvare le foto dei colleghi. Se non lo fa, Outlook si connette comunque, ma senza queste foto. Per un account connesso in precedenza, compare un’attività: premi **Riconnetti** oppure **Non serve** per chiuderla definitivamente. Un account personale (Outlook.com, Hotmail) non ha colleghi, quindi l’attività chiede solo di accedere alle foto dei contatti.

## Connetti Outlook

Su una Machine ospitata:

1. Apri la pagina di configurazione all’indirizzo app.themachine.computer/setup.
2. Premi **Collega Microsoft** e accedi.
3. Se Microsoft chiede l’approvazione di un amministratore, invia il link al tuo amministratore di Microsoft 365 (**Copia link**). Dopo l’approvazione, tutti i membri della tua organizzazione potranno connettersi. Se sei l’amministratore, premi **Sono l’amministratore: approva ora**.

In alternativa, nella dashboard: apri **Connessioni**, poi **Email**, seleziona Outlook e premi **Accedi con Microsoft**. Il link per l’amministratore si trova subito sotto il pulsante.

Sul tuo computer, dopo averlo [associato al tuo account](friends.md#a-machine-on-your-own-computer): apri **Connessioni**, poi **Email**, seleziona Outlook e premi **Accedi con Microsoft**. Posta e calendario si connettono insieme. Dopo aver usato Microsoft, tornerai in **Connessioni** nella dashboard.

Per i team IT che usano una propria app Microsoft Entra: apri **Usa la tua app** oppure esegui `assistant connect outlook`.

## Se la tua organizzazione blocca la connessione

Se in Connessioni compare **Bloccato dalla tua organizzazione**, le regole Microsoft della tua azienda impediscono a The Machine di connettersi. Riprovare non serve. Chiedi all’amministratore di consentire la connessione. La tua Machine riprova ogni 15 minuti e recupera i messaggi automaticamente.

Per l’amministratore, in Microsoft Entra:

1. Apri i log di accesso della persona e cerca l’app **The Machine** nella sezione degli accessi non interattivi.
2. Nell’accesso non riuscito è indicato il criterio di accesso condizionale che l’ha bloccato. Consenti l’app o la persona tramite quel criterio.
3. Se non trovi un criterio, controlla in Applicazioni aziendali che The Machine sia attivata e che la persona possa usarla.

The Machine legge la posta dal proprio computer o server, non dal computer di lavoro. Un criterio che richiede un dispositivo aziendale o la rete dell’ufficio impedirà la connessione.

## Disconnetti Outlook

- Su una Machine ospitata: premi **Disconnetti** accanto all’account nella pagina di configurazione. In Connessioni, **Disconnetti ↗** ti porta a quella pagina.
- Sul tuo computer: apri **Connessioni**, seleziona l’account, poi **Dettagli** e infine **Disconnetti**.

## Rimuovi l’accesso da Microsoft

Microsoft non ci permette di revocare un accesso, quindi rimuovilo anche da Microsoft:

- Account aziendale o scolastico: myapps.microsoft.com
- Account personale: account.live.com/consent/Manage
