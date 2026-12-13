---
title: Microsoft Outlook e Calendario
area: connections
summary: Email e riunioni di Outlook per Microsoft 365 e Outlook.com. Le email vengono inviate solo dopo la tua approvazione.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 1681f8a64162c0f7
---
## Cosa legge

- **Outlook**: tutte le tue email degli ultimi 7 giorni al momento della connessione, poi tutte quelle nuove.
- **Calendario Outlook**: le tue riunioni, in sola lettura.

Di solito le nuove email arrivano entro un minuto: Microsoft avvisa il servizio di hosting che nella posta in arrivo ci sono nuove email, senza trasmetterle, e il servizio di hosting dice alla tua Machine di controllare. Se questa funzione non è configurata, la tua Machine controlla ogni 5 minuti.

Le email in Altro e le newsletter vengono prima controllate rapidamente: mittente, oggetto e qualche parola. Se una è importante, viene letta per intero e può diventare un’attività.

Anche il testo dei file PDF, Word, Excel e PowerPoint allegati alle tue email viene conservato come conoscenza, mai come attività. Vedi [File nelle email](gmail.md#files-in-your-email).

## Cosa può inviare e modificare

- Un’email da un’attività, solo dopo la tua approvazione. Viene inviata dall’indirizzo della casella di posta, non da un alias.
- Una risposta viene inserita nella conversazione di Outlook a cui risponde.
- Dopo la conferma di Outlook, i messaggi della conversazione presenti nella Posta in arrivo vengono spostati in una cartella Posticipata per alcuni giorni (3, a meno che l’attività non indichi diversamente). Tornano nella Posta in arrivo allo scadere del periodo o quando qualcuno risponde, e non restano mai fuori oltre la scadenza.
- L’attività resta in **Per te** e mostra **Invio…** mentre Outlook verifica l’invio. Nel frattempo non puoi modificare la risposta. Se Outlook non riesce a confermare, la conversazione resta dov’è e l’avviso rimane in **Per te**. Controlla Outlook prima di inviarla di nuovo. Quando la risposta è stata gestita, premi **Segna come fatto**.

Il calendario non viene mai modificato.

Una reazione emoji di Gmail può comparire sull’email. La connessione a Outlook non può inviare reazioni alle email.

## Foto di colleghi e contatti

Viene chiesto a Microsoft di leggere anche i profili di base delle persone della tua organizzazione (nome, email e foto) e i tuoi contatti di Outlook. La tua Machine usa queste informazioni solo per mostrare foto, ruoli e aziende delle persone già presenti nel tuo Graph, fino a 200 foto al giorno. Per chi non ha una foto, viene fatto un nuovo controllo dopo 30 giorni.

L’amministratore della tua organizzazione potrebbe dover approvare l’uso delle foto dei colleghi. Se non lo fa, Outlook si connette comunque, ma senza queste foto. Se hai collegato un account prima che fosse disponibile questa funzione, troverai un’attività: premi **Riconnetti** oppure **Non serve** per chiuderla definitivamente. Un account personale (Outlook.com, Hotmail) non ha colleghi, quindi l’attività chiede solo le foto dei contatti.

## Connettilo

Su una Machine ospitata:

1. Apri la pagina di configurazione all’indirizzo app.themachine.computer/setup.
2. Premi **Collega Microsoft** e accedi.
3. Se Microsoft chiede l’approvazione di un amministratore, invia il link al tuo amministratore di Microsoft 365 (**Copia link**). Una volta approvato, tutti nella tua organizzazione potranno connettersi. Se sei l’amministratore, premi **Sono l’amministratore: approva ora**.

Oppure, nella dashboard: apri **Connessioni**, poi **Email**, scegli Outlook e premi **Accedi con Microsoft**. Il link per l’amministratore è subito sotto il pulsante.

Sul tuo computer, dopo averlo [associato al tuo account](friends.md#a-machine-on-your-own-computer), apri **Connessioni**, poi **Email**, scegli Outlook e premi **Accedi con Microsoft**. Posta ed email si connettono insieme. Dopo l’accesso a Microsoft, torni in **Connessioni** nella dashboard.

Se il team IT usa una propria app Microsoft Entra, apri **Usa la tua app** oppure esegui `assistant connect outlook`.

## Rimuovilo

- Su una Machine ospitata: premi **Disconnetti** accanto all’account nella pagina di configurazione. **Disconnetti ↗** in Connessioni ti porta lì.
- Sul tuo computer: apri **Connessioni**, seleziona l’account, poi **Dettagli** e **Disconnetti**.

## Rimuovi l’accesso da Microsoft

Microsoft non ci permette di revocare un accesso, quindi rimuovilo anche da lì:

- Account aziendale o scolastico: myapps.microsoft.com
- Account personale: account.live.com/consent/Manage
