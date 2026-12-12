---
title: Microsoft Outlook e Calendario
area: connections
summary: Email e riunioni di Outlook, per Microsoft 365 e Outlook.com. Le email vengono inviate solo dopo la tua approvazione.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 0d97bc7babdbf595
---
## Cosa legge

- **Outlook**: tutte le tue email degli ultimi 7 giorni al momento della connessione, poi tutte quelle nuove.
- **Calendario Outlook**: le tue riunioni, in sola lettura.

Le nuove email arrivano di solito entro un minuto: Microsoft avvisa il servizio di hosting che nella tua posta in arrivo ci sono nuove email, senza inviargli il contenuto. Il servizio di hosting avvisa la tua Machine, che controlla la posta. Se questa opzione non è configurata, la tua Machine controlla ogni 5 minuti.

Le email in Altro e le newsletter vengono prima controllate rapidamente: mittente, oggetto e qualche parola. Se una è importante, viene letta per intero e può diventare un’attività.

## Cosa può inviare e modificare

- Un’email da un’attività, solo dopo la tua approvazione. Viene inviata dall’indirizzo della casella di posta, non da un alias.
- Una risposta viene inserita nella conversazione di Outlook dell’email a cui risponde.
- Dopo che Outlook conferma la risposta, i messaggi della conversazione nella Posta in arrivo vengono spostati in una cartella Posticipati per alcuni giorni (3, a meno che l’attività non indichi diversamente). Tornano nella Posta in arrivo allo scadere del periodo o quando qualcuno risponde, e non restano mai fuori oltre la scadenza.
- L’attività resta in **Per te** e mostra **Invio…** mentre Outlook controlla. In quel momento non puoi modificare la risposta. Se Outlook non riesce a confermarla, la conversazione resta dov’è e l’avviso rimane in **Per te**. Controlla Outlook prima di inviarla di nuovo. Quando la risposta è stata gestita, premi **Segna come fatto**.

Il calendario non viene mai modificato.

Una reazione emoji di Gmail può comparire sulla relativa email. La connessione a Outlook non può inviare reazioni alle email.

## Foto di colleghi e contatti

Viene chiesto a Microsoft anche di leggere i profili di base delle persone nella tua organizzazione (nome, email e foto) e i tuoi contatti di Outlook. La tua Machine usa queste informazioni solo per mostrare foto, ruoli e aziende delle persone già presenti nel tuo Graph, fino a 200 foto al giorno. Se una persona non ha una foto, viene controllata di nuovo dopo 30 giorni.

L’amministratore della tua organizzazione potrebbe dover approvare le foto dei colleghi. Se non lo fa, Outlook si connette comunque, ma senza queste foto. Se hai collegato un account prima di questa modifica, riceverai un’attività: premi **Riconnetti** oppure **Non serve** per chiuderla definitivamente. Un account personale (Outlook.com, Hotmail) non ha colleghi, quindi l’attività chiede solo le foto dei contatti.

## Connetti Outlook

Su una Machine ospitata:

1. Apri la pagina di configurazione su app.themachine.computer/setup.
2. Premi **Collega Microsoft** e accedi.
3. Se Microsoft chiede l’approvazione di un amministratore, invia il link all’amministratore di Microsoft 365 (**Copia link**). Quando approva, chiunque nella tua organizzazione può connettersi. Se sei l’amministratore, premi **Sono l’amministratore: approva ora**.

Oppure, nella dashboard: apri **Connessioni**, **Email**, seleziona Outlook e premi **Accedi con Microsoft**. Il link per l’amministratore si trova subito sotto il pulsante.

Sul tuo computer, dopo averlo [abbinato al tuo account](friends.md#a-machine-on-your-own-computer): apri **Connessioni**, poi **Email**, seleziona Outlook e premi **Accedi con Microsoft**. Email e calendario si connettono insieme. Dopo l’accesso a Microsoft, tornerai in **Connessioni** nella dashboard.

Per i team IT che usano una propria app Microsoft Entra: apri **Usa la tua app** nella stessa pagina oppure esegui `assistant connect outlook`.

## Rimuovi la connessione

- Su una Machine ospitata: premi **Disconnetti** accanto all’account nella pagina di configurazione. **Disconnetti ↗** in Connessioni ti porta a quella pagina.
- Sul tuo computer: apri **Connessioni**, seleziona l’account, apri **Dettagli** e premi **Disconnetti**.

## Disinstalla l’app da Microsoft

Microsoft non ci permette di revocare un accesso, quindi rimuovi l’app anche da lì:

- Account aziendale o scolastico: myapps.microsoft.com
- Account personale: account.live.com/consent/Manage
