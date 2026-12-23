---
title: Microsoft Outlook e Calendario
area: connections
summary: Email e riunioni di Outlook per Microsoft 365 e Outlook.com. Le email vengono inviate solo dopo la tua approvazione.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, machine/people/ms_photos.py, onboarding.py, machine/fleet/mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 7967d8017f8861f9
---
## Cosa legge

- **Outlook**: tutte le tue email degli ultimi 7 giorni al momento della connessione, poi tutte quelle nuove.
- **Calendario Outlook**: le tue riunioni, in sola lettura.

Di solito le nuove email arrivano entro un minuto: Microsoft avvisa il servizio di hosting che ci sono nuove email nella tua casella, senza inviarne il contenuto. Il servizio di hosting chiede quindi alla tua Machine di controllare. Se la notifica non è configurata, la tua Machine controlla ogni 5 minuti.

Le email in Altro e le newsletter vengono controllate rapidamente: mittente, oggetto e qualche parola. Se una è importante, viene letta per intero e può diventare un’attività.

La tua Machine conserva anche il testo dei file PDF, Word, Excel e PowerPoint allegati alle email, come informazioni, mai come attività. Vedi [File nelle tue email](gmail.md#files-in-your-email).

## Cosa può inviare e modificare

- Un’email da un’attività, solo dopo la tua approvazione. Viene inviata dall’indirizzo della casella stessa, non da un alias.
- Una risposta viene aggiunta alla conversazione di Outlook relativa all’email a cui risponde.
- Puoi allegare file, fino a un totale di 18 MB. Se non è possibile aggiungere un file, non viene inviato nulla.
- Dopo la conferma della risposta da parte di Outlook, i messaggi della conversazione che si trovano in Posta in arrivo vengono spostati in una cartella Posticipati per alcuni giorni (3, a meno che l’attività non indichi diversamente). Tornano in Posta in arrivo allo scadere del periodo o quando qualcuno risponde, e non restano mai fuori oltre la scadenza.
- L’attività resta in **Per te** e mostra **Invio…** mentre Outlook controlla. In quel momento non puoi modificare la risposta. Se Outlook non riesce a confermare, la conversazione resta dov’è e l’avviso rimane in **Per te**. Controlla Outlook prima di inviare di nuovo. Quando la risposta è stata gestita, premi **Segna come fatto**.

Il calendario non viene mai modificato.

Una reazione emoji di Gmail può comparire sulla relativa email. La connessione a Outlook non può inviare reazioni alle email.

## Foto di colleghi e contatti

Viene chiesto a Microsoft anche di leggere i profili di base delle persone della tua organizzazione (nome, email e foto) e i tuoi contatti di Outlook. La tua Machine usa queste informazioni solo per mostrare foto, ruoli e aziende delle persone già presenti nel tuo Graph, fino a 200 foto al giorno. Se una persona non ha una foto, viene controllata di nuovo dopo 30 giorni.

L’amministratore della tua organizzazione potrebbe dover approvare le foto dei colleghi. Se non lo fa, Outlook si connette comunque, ma senza queste foto. Se l’account era già connesso, compare un’unica attività: premi **Riconnetti** oppure **Non serve** per chiuderla definitivamente. Un account personale (Outlook.com, Hotmail) non ha colleghi, quindi l’attività chiede solo le foto dei contatti.

## Connetti Outlook

Su una Machine ospitata:

1. Apri la pagina di configurazione su app.themachine.computer/setup.
2. Premi **Collega Microsoft** e accedi.
3. Se Microsoft richiede l’approvazione di un amministratore, invia il link al tuo amministratore di Microsoft 365 (**Copia link**). Dopo l’approvazione, tutti i membri della tua organizzazione potranno connettersi. Se sei l’amministratore, premi **Sono l’amministratore: approva ora**.

Oppure, nella dashboard, apri **Connessioni**, poi **Email**, seleziona Outlook e premi **Accedi con Microsoft**. Il link per l’amministratore si trova subito sotto il pulsante.

Sul tuo computer, dopo averlo [associato al tuo account](friends.md#a-machine-on-your-own-computer), apri **Connessioni**, poi **Email**, seleziona Outlook e premi **Accedi con Microsoft**. Email e calendario si connettono insieme. Dopo aver completato l’accesso a Microsoft, tornerai in **Connessioni** nella dashboard.

Per i team IT che usano una propria app Microsoft Entra: apri **Usa la tua app** lì oppure esegui `assistant connect outlook`.

## Se la tua organizzazione blocca la connessione

Se in Connessioni compare **Bloccato dalla tua organizzazione**, le regole Microsoft della tua azienda impediscono a The Machine di connettersi. Riprovare non serve. Chiedi all’amministratore di consentire la connessione. La tua Machine riprova ogni 15 minuti e recupera automaticamente i messaggi.

Per l’amministratore, in Microsoft Entra:

1. Apri i log di accesso della persona e cerca l’app **The Machine** tra gli accessi non interattivi.
2. L’accesso non riuscito indica il criterio di accesso condizionale che lo ha bloccato. Consenti l’app o la persona da lì.
3. Se non trovi un criterio con quel nome, controlla in Applicazioni aziendali che The Machine sia attiva e che la persona possa usarla.

The Machine legge le tue email dal proprio computer o server, non dal tuo computer di lavoro. Un criterio che richiede un dispositivo aziendale o la rete dell’ufficio impedisce la connessione.

## Rimuovi la connessione

- Su una Machine ospitata: premi **Disconnetti** accanto all’account nella pagina di configurazione. Da Connessioni, **Disconnetti ↗** ti porta alla pagina.
- Sul tuo computer: apri **Connessioni**, seleziona l’account, poi **Dettagli** e **Disconnetti**.

## Disinstalla l’app su Microsoft

Microsoft non ci permette di revocare un accesso, quindi rimuovi l’app anche da lì:

- Account aziendale o dell’istituto di istruzione: myapps.microsoft.com
- Account personale: account.live.com/consent/Manage
