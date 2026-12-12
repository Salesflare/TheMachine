---
title: Microsoft Outlook e Calendario
area: connections
summary: Email e riunioni di Outlook, per Microsoft 365 e Outlook.com. Le email vengono inviate solo dopo la tua approvazione.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 8db2a21219893604
---
## Cosa legge

- **Outlook**: tutta la posta degli ultimi 7 giorni al momento della connessione, poi tutte le nuove email.
- **Calendario Outlook**: le tue riunioni, in sola lettura.

Le nuove email arrivano di solito entro un minuto: Microsoft avvisa il servizio di hosting che nella tua casella c’è della nuova posta, senza inviarne il contenuto, e il servizio di hosting dice alla tua Machine di controllare. Se questa impostazione non è attiva, la tua Machine controlla ogni 5 minuti.

La posta in Other e le newsletter vengono controllate rapidamente: mittente, oggetto e poche parole. Se un’email è importante, viene letta per intero e può diventare un’attività.

## Cosa può inviare e modificare

- Un’email da un’attività, solo dopo la tua approvazione. Viene inviata dall’indirizzo della casella, non da un alias.
- Una risposta viene aggiunta alla conversazione di Outlook dell’email a cui risponde.
- Dopo l’invio di una risposta, i messaggi della conversazione vengono spostati per qualche giorno in una cartella Posticipati di Outlook (3 giorni, a meno che l’attività non indichi diversamente) e poi tornano nella Posta in arrivo, oppure prima se qualcuno risponde. Non restano mai fuori dalla Posta in arrivo oltre la scadenza dell’attività. La schermata di revisione te lo segnala prima dell’invio.

Il calendario non viene mai modificato.

Nel messaggio può comparire una reazione emoji di Gmail. La connessione a Outlook non può inviare reazioni alle email.

## Foto di colleghi e contatti

A Microsoft viene chiesto anche di leggere i profili di base delle persone della tua organizzazione (nome, email e foto) e i tuoi contatti di Outlook. La tua Machine usa queste informazioni solo per mostrare le foto, le qualifiche e le aziende di persone già presenti nel tuo Graph, fino a un massimo di 200 foto al giorno. Le foto mancanti vengono ricontrollate dopo 30 giorni.

L’amministratore della tua organizzazione potrebbe dover approvare le foto dei colleghi. Se non lo fa, Outlook si connette comunque, ma senza queste foto. Se hai collegato l’account in precedenza, ricevi un’attività: premi **Riconnetti** oppure **Non serve** per chiuderla definitivamente. Un account personale (Outlook.com, Hotmail) non ha colleghi, quindi l’attività chiede solo le foto dei contatti.

## Connetti Outlook

Su una Machine ospitata:

1. Apri la pagina di configurazione all’indirizzo app.themachine.computer/setup.
2. Premi **Collega Microsoft** e accedi.
3. Se Microsoft chiede l’approvazione di un amministratore, invia il link all’amministratore di Microsoft 365 (**Copia link**). Dopo l’approvazione, chiunque nella tua organizzazione potrà connettersi. Se sei l’amministratore, premi **Sono admin: approva ora**.

Oppure, nella dashboard, apri **Connessioni**, poi **Email**, seleziona Outlook e premi **Accedi con Microsoft**. Il link per l’amministratore si trova subito sotto il pulsante.

Sul tuo computer, dopo averlo [associato al tuo account](friends.md#a-machine-on-your-own-computer), apri **Connessioni**, poi **Email**, seleziona Outlook e premi **Accedi con Microsoft**. La posta e il calendario si connettono insieme. Dopo aver completato l’accesso a Microsoft, torni a **Connessioni** nella dashboard.

Per i team IT con una propria app Microsoft Entra: apri **Usa la tua app** oppure esegui `assistant connect outlook`.

## Rimuovi la connessione

- Su una Machine ospitata: premi **Disconnetti** accanto all’account nella pagina di configurazione. Da Connessioni, **Disconnetti ↗** ti porta lì.
- Sul tuo computer: apri **Connessioni**, seleziona l’account, poi **Dettagli** e infine **Disconnetti**.

## Disinstalla l’app da Microsoft

Microsoft non ci permette di revocare un accesso, quindi rimuovi l’app anche da lì:

- Account aziendale o scolastico: myapps.microsoft.com
- Account personale: account.live.com/consent/Manage
