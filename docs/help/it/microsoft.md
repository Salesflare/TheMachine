---
title: Microsoft Outlook e Calendario
area: connections
summary: Email e riunioni di Outlook per Microsoft 365 e Outlook.com. Le email vengono inviate solo dopo la tua approvazione.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: e2801111e1a33fd1
---
## Cosa legge

- **Outlook**: tutte le tue email, quelle degli ultimi 7 giorni al momento della connessione e poi tutte le nuove.
- **Calendario Outlook**: le tue riunioni, solo in lettura.

Di solito le nuove email arrivano entro un minuto: Microsoft avvisa il servizio di hosting che ci sono nuove email nella tua posta in arrivo, senza inviarne il contenuto. Il servizio di hosting avvisa la tua Machine, che controlla la posta. Se questa funzione non è configurata, la tua Machine controlla ogni 5 minuti.

Le email nella cartella Altro e le newsletter vengono controllate rapidamente: mittente, oggetto e qualche parola. Se una è importante, viene letta per intero e può diventare un’attività.

La tua Machine conserva anche il testo dei file PDF, Word, Excel e PowerPoint allegati alle email, come informazioni, mai come attività. Vedi [File nelle email](gmail.md#files-in-your-email).

## Cosa può inviare e modificare

- Un’email da un’attività, solo dopo la tua approvazione. Viene inviata dall’indirizzo della casella, non da un alias.
- Una risposta viene aggiunta alla conversazione di Outlook relativa all’email a cui risponde.
- È possibile allegare file, fino a un totale di 18 MB. Se non è possibile aggiungere un file, non viene inviato nulla.
- Dopo che Outlook conferma l’invio della risposta, i messaggi della conversazione nella Posta in arrivo vengono spostati nella cartella Posticipati per alcuni giorni (3, salvo diversa indicazione nell’attività). Poi tornano nella Posta in arrivo o quando qualcuno risponde, e non restano mai fuori oltre la scadenza.
- L’attività resta in **Per te** e mostra **Invio…** mentre Outlook controlla. In quel momento non puoi modificare la risposta. Se Outlook non riesce a confermare, la conversazione resta dov’è e l’avviso rimane in **Per te**. Controlla Outlook prima di inviare di nuovo. Quando la risposta è stata gestita, premi **Segna come fatto**.

Il calendario non viene mai modificato.

Su un’email possono apparire le reazioni emoji di Gmail. La connessione a Outlook non può inviare reazioni alle email.

## Foto di colleghi e contatti

A Microsoft viene chiesto anche di leggere i profili di base della tua organizzazione (nome, email e foto) e i tuoi contatti di Outlook. La tua Machine usa queste informazioni solo per mostrare le foto, le mansioni e le aziende delle persone già presenti nel tuo Graph, fino a 200 foto al giorno. Per chi non ha una foto, viene fatto un nuovo controllo dopo 30 giorni.

L’amministratore della tua organizzazione potrebbe dover approvare le foto dei colleghi. Se non lo fa, Outlook si connette comunque, ma senza queste foto. Se avevi già connesso un account, compare un’attività: premi **Riconnetti** oppure **Non serve** per chiuderla definitivamente. Un account personale (Outlook.com, Hotmail) non ha colleghi, quindi l’attività chiede solo le foto dei contatti.

## Connetti Outlook

Su una Machine ospitata:

1. Apri la pagina di configurazione su app.themachine.computer/setup.
2. Premi **Collega Microsoft** e accedi.
3. Se Microsoft chiede l’approvazione di un amministratore, invia il link all’amministratore di Microsoft 365 (**Copia link**). Dopo l’approvazione, chiunque nella tua organizzazione potrà connettersi. Se sei l’amministratore, premi **Sono l’amministratore: approva ora**.

Oppure, nella dashboard: **Connessioni**, **Email**, seleziona Outlook e premi **Accedi con Microsoft**. Il link per l’amministratore è subito sotto il pulsante.

Sul tuo computer, una volta [associato al tuo account](friends.md#a-machine-on-your-own-computer): apri **Connessioni**, poi **Email**, seleziona Outlook e premi **Accedi con Microsoft**. La posta e il calendario si connettono insieme. Dopo aver completato l’accesso a Microsoft, torni in **Connessioni** nella dashboard.

Per i team IT che usano una propria app Microsoft Entra: seleziona **Usa la tua app** lì oppure esegui `assistant connect outlook`.

## Rimuovi la connessione

- Su una Machine ospitata: premi **Disconnetti** accanto all’account nella pagina di configurazione. **Disconnetti ↗** in Connessioni apre quella pagina.
- Sul tuo computer: apri **Connessioni**, seleziona l’account, poi **Dettagli** e **Disconnetti**.

## Rimuovi l’app da Microsoft

Microsoft non ci permette di revocare l’accesso, quindi rimuovi l’app anche da lì:

- Account aziendale o scolastico: myapps.microsoft.com
- Account personale: account.live.com/consent/Manage
