---
title: Microsoft Outlook e Calendario
area: connections
summary: Email e riunioni di Outlook, per Microsoft 365 e Outlook.com. Le email vengono inviate solo dopo la tua approvazione.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: b22dcb908b65ee63
---
## Cosa legge

- **Outlook**: tutte le tue email degli ultimi 7 giorni al momento della connessione, poi tutte le nuove.
- **Calendario Outlook**: le tue riunioni, in sola lettura.

Di solito le nuove email arrivano entro un minuto: Microsoft avvisa il servizio di hosting che nella tua casella è arrivata della posta, senza inviare il contenuto, e il servizio avvisa la tua Machine di controllare. Se questa funzione non è configurata, la tua Machine controlla ogni 5 minuti.

Le email in Altro e le newsletter vengono controllate rapidamente per prime: mittente, oggetto e qualche parola. Se una è importante, viene letta per intero e può diventare un’attività.

## Cosa può inviare e modificare

- Un’email creata da un’attività, solo dopo la tua approvazione. Viene inviata dall’indirizzo della casella, non da un alias.
- La risposta viene inserita nella conversazione di Outlook dell’email a cui risponde.
- Dopo l’invio di una risposta, i messaggi della conversazione vengono spostati per alcuni giorni in una cartella Posticipata di Outlook (3 giorni, salvo diversa indicazione nell’attività), poi tornano nella Posta in arrivo o prima, se qualcuno risponde. Non restano mai fuori dalla Posta in arrivo oltre la scadenza dell’attività. La schermata di revisione te lo segnala prima dell’invio.

Il calendario non viene mai modificato.

## Foto di colleghi e contatti

Chiediamo anche a Microsoft di leggere i profili di base delle persone della tua organizzazione (nome, email e foto) e i tuoi contatti di Outlook. La tua Machine li usa solo per mostrare foto, qualifiche e aziende delle persone già presenti nel tuo Graph, fino a 200 foto al giorno. I profili senza foto vengono ricontrollati dopo 30 giorni.

L’amministratore della tua organizzazione potrebbe dover approvare le foto dei colleghi. Se non lo fa, Outlook si collega comunque, ma senza queste foto. Un account collegato prima di questa modifica riceve un’attività: premi **Riconnetti** oppure **Non serve** per chiuderla definitivamente. Gli account personali (Outlook.com, Hotmail) non hanno colleghi, quindi l’attività riguarda solo le foto dei contatti.

## Collega Outlook

Su una Machine ospitata:

1. Apri la pagina di configurazione all’indirizzo app.themachine.computer/setup.
2. Premi **Collega Microsoft** e accedi.
3. Se Microsoft richiede l’approvazione di un amministratore, invia il link all’amministratore di Microsoft 365 (**Copia link**). Una volta approvato, chiunque nella tua organizzazione potrà collegarsi. Se sei admin, premi **Sono admin: approva ora**.

Oppure, nella dashboard: apri **Connessioni**, poi **Email**, seleziona Outlook e premi **Accedi con Microsoft**. Il link per l’amministratore si trova subito sotto il pulsante.

Sul tuo computer, dopo averla [associata al tuo account](friends.md#a-machine-on-your-own-computer), apri **Connessioni**, poi **Email**, seleziona Outlook e premi **Accedi con Microsoft**. Email e calendario si collegano insieme. Dopo aver effettuato l’accesso a Microsoft, tornerai a **Connessioni** nella dashboard.

Per i team IT che usano una propria app Microsoft Entra: apri **Usa la tua app** oppure esegui `assistant connect outlook`.

## Rimuovi Outlook

- Su una Machine ospitata: premi **Disconnetti** accanto all’account nella pagina di configurazione. **Disconnetti ↗** in Connessioni ti porta lì.
- Sul tuo computer: apri **Connessioni**, seleziona l’account, poi **Dettagli** e **Disconnetti**.

## Rimuovi l’accesso da Microsoft

Microsoft non ci permette di revocare l’autorizzazione di accesso, quindi rimuovila anche da lì:

- Account aziendale o scolastico: myapps.microsoft.com
- Account personale: account.live.com/consent/Manage
