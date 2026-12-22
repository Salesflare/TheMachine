---
title: Microsoft Outlook e Calendario
area: connections
summary: Posta e riunioni di Outlook per Microsoft 365 e Outlook.com. L’email viene inviata solo dopo la tua approvazione.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, machine/people/ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 86c8f4ffa737780e
---
## Cosa legge

- **Outlook**: tutta la posta degli ultimi 7 giorni al momento della connessione, poi tutti i nuovi messaggi.
- **Calendario Outlook**: le tue riunioni, in sola lettura.

Di solito i nuovi messaggi arrivano entro un minuto: Microsoft avvisa il servizio di hosting che ci sono nuovi messaggi nella posta in arrivo, senza inviargliene il contenuto, e il servizio avvisa la tua Machine di controllare. Se questa opzione non è configurata, la tua Machine controlla ogni 5 minuti.

Prima dà un’occhiata veloce ai messaggi in Altro e alle newsletter: mittente, oggetto e qualche parola. Se un messaggio è importante, lo legge per intero e può trasformarlo in un’attività.

Conserva anche il testo dei file PDF, Word, Excel e PowerPoint allegati alle email, come informazioni da consultare, mai come attività. Vedi [File nelle email](gmail.md#files-in-your-email).

## Cosa può inviare e modificare

- Un’email creata da un’attività, solo dopo la tua approvazione. Viene inviata dall’indirizzo della casella di posta, non da un alias.
- Una risposta viene inserita nella conversazione di Outlook dell’email a cui risponde.
- Gli allegati possono arrivare a un totale di 18 MB. Se non è possibile aggiungere un file, non viene inviato nulla.
- Dopo che Outlook conferma l’invio della risposta, i messaggi della conversazione presenti in Posta in arrivo vengono spostati nella cartella Posticipati per alcuni giorni (3, a meno che l’attività non indichi diversamente). Tornano in Posta in arrivo allo scadere del periodo o quando qualcuno risponde, e non restano mai spostati oltre la scadenza.
- L’attività resta in **Per te** e mostra **Invio…** mentre Outlook controlla. In quel momento non puoi modificare la risposta. Se Outlook non riesce a confermare, la conversazione resta al suo posto e l’avviso rimane in **Per te**. Controlla Outlook prima di inviarla di nuovo. Quando la risposta è stata gestita, premi **Segna come fatto**.

Il calendario non viene mai modificato.

Su un’email possono comparire le reazioni emoji di Gmail. La connessione a Outlook non può inviare reazioni alle email.

## Foto di colleghi e contatti

Chiediamo a Microsoft anche di leggere i profili di base delle persone della tua organizzazione (nome, email e foto) e i tuoi contatti di Outlook. La tua Machine li usa solo per mostrare foto, ruoli e aziende di persone già presenti nel tuo Graph, fino a 200 foto al giorno. Se una persona non ha una foto, la controlla di nuovo dopo 30 giorni.

L’amministratore della tua organizzazione potrebbe dover approvare le foto dei colleghi. Se non le approva, Outlook si connette comunque, ma senza queste foto. Per un account connesso prima di questa modifica compare un’attività: premi **Riconnetti** oppure **Non serve** per chiuderla definitivamente. Un account personale (Outlook.com, Hotmail) non ha colleghi, quindi l’attività chiede solo le foto dei contatti.

## Connetti Outlook

Su una Machine ospitata:

1. Apri la pagina di configurazione su app.themachine.computer/setup.
2. Premi **Collega Microsoft** e accedi.
3. Se Microsoft chiede l’approvazione di un amministratore, inviagli il link (**Copia link**). Dopo l’approvazione, tutti nella tua organizzazione potranno connettersi. Se sei l’amministratore, premi **Sono l’amministratore: approva ora**.

Oppure, nella dashboard, apri **Connessioni**, poi **Email**, scegli Outlook e premi **Accedi con Microsoft**. Il link per l’amministratore si trova subito sotto il pulsante.

Sul tuo computer, dopo averlo [abbinato al tuo account](friends.md#a-machine-on-your-own-computer), apri **Connessioni**, poi **Email**, scegli Outlook e premi **Accedi con Microsoft**. Posta e calendario si connettono insieme. Dopo il passaggio su Microsoft, tornerai in **Connessioni** nella dashboard.

Per i team IT che usano una propria app Microsoft Entra: apri **Usa la tua app** oppure esegui `assistant connect outlook`.

## Se la tua organizzazione blocca la connessione

Se in Connessioni compare **Bloccato dalla tua organizzazione**, le regole Microsoft della tua azienda impediscono a The Machine di connettersi. Riprovarci non serve. Chiedi all’amministratore di consentire la connessione. La tua Machine riprova ogni 15 minuti e recupera da sola i messaggi mancanti.

Per l’amministratore, in Microsoft Entra:

1. Apri i log di accesso della persona e cerca l’app **The Machine** negli accessi non interattivi.
2. L’accesso non riuscito indica il criterio di accesso condizionale che lo ha bloccato. Consenti l’app o la persona in quel criterio.
3. Se non trovi un criterio con quel nome, controlla in Applicazioni aziendali che The Machine sia attiva e che la persona possa usarla.

The Machine legge la posta dal proprio computer o server, non dal tuo computer di lavoro. Un criterio che richiede un dispositivo aziendale o la rete dell’ufficio impedisce la connessione.

## Rimuovi la connessione

- Su una Machine ospitata: premi **Disconnetti** accanto all’account nella pagina di configurazione. **Disconnetti ↗** in Connessioni ti porta alla pagina.
- Sul tuo computer: apri **Connessioni**, seleziona l’account, poi **Dettagli** e **Disconnetti**.

## Disinstalla da Microsoft

Microsoft non ci permette di revocare un accesso, quindi rimuovi l’app anche da qui:

- Account aziendale o dell’istituto di istruzione: myapps.microsoft.com
- Account personale: account.live.com/consent/Manage
