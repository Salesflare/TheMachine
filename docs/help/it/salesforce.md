---
title: Salesforce
area: connections
summary: Trattative, attività e aggiornamenti da Salesforce sulle persone e sui progetti. Se attivi l’opzione, la tua Machine può tenere aggiornati i dati di contatto in Salesforce.
covers: connector:salesforce
code: connectors/salesforce.py, machine/people/crm_sync.py, onboarding.py
site: Connect Salesforce, More sources, Remove, Sign in with Salesforce
translated: 9d1d70dab167ed04
---
## Cosa legge

Le nuove trattative e quelle che passano a un’altra fase o cambiano importo. Le attività aperte, le chiamate e le altre attività registrate come completate con note, oltre alle riunioni con una descrizione. Legge gli ultimi 7 giorni al momento della connessione, poi le nuove attività ogni 15 minuti.

Ogni trattativa diventa un progetto nel tuo Graph e i contatti associati compaiono nelle rispettive schede delle persone come contatti Salesforce nell’account corrispondente.

## Cosa può modificare

Nulla, finché non attivi **Aggiorna i dati di contatto**. Le credenziali di accesso a Salesforce restano sulla tua Machine.

## Collega Salesforce

Su una Machine ospitata:

1. Apri la pagina di configurazione su app.themachine.computer/setup e vai a **Altre fonti**.
2. Apri Salesforce e premi **Collega Salesforce**.
3. Accedi a Salesforce e autorizza The Machine (sviluppata da Salesflare).

Oppure, nella dashboard: **Connessioni**, **Clienti**, seleziona Salesforce e premi **Accedi con Salesforce**. Se usi il tuo computer, prima abbina la Machine al tuo account.

L’utente Salesforce deve avere accesso API, incluso nella maggior parte delle edizioni.

## Aggiorna i dati di contatto

Quando la tua Machine trova informazioni più recenti su uno dei tuoi contatti Salesforce, può aggiornare il contatto: qualifica, telefono e link LinkedIn, se la tua organizzazione ha un campo LinkedIn per i contatti.

1. In **Connessioni**, apri Salesforce, poi **Aggiorna i dati di contatto** sulla scheda e premi **Mostra cosa cambierebbe**.
2. Controlla l’elenco, poi premi **Attiva** oppure **Non ora**.

Ecco cosa viene aggiornato:

- Solo le informazioni scritte dalla persona, per esempio nel suo profilo LinkedIn o Slack, oppure quelle che hai inserito nella sua scheda. Mai informazioni dedotte.
- Solo se l’informazione è più recente dell’ultima modifica del contatto in Salesforce. Le modifiche apportate lì hanno la precedenza.
- Solo i campi diversi, mai quelli vuoti. L’indirizzo email e l’account non vengono mai modificati.
- Ogni modifica viene registrata con la data nella scheda della persona.

Premi **Disattiva** per interrompere gli aggiornamenti. Una connessione condivisa dalla tua Fleet serve solo a leggere i dati.

## Rimuovi Salesforce

- Nella dashboard: **Connessioni**, apri Salesforce, **Dettagli**, poi **Disconnetti**. I dati già importati restano.
- Su una Machine ospitata puoi anche premere **Rimuovi** accanto a Salesforce nella pagina di configurazione.

## Revoca l’accesso in Salesforce

In Salesforce, apri le impostazioni personali, poi Utilizzo OAuth delle app collegate, oppure chiedi all’amministratore di revocare l’accesso di The Machine. A quel punto non potrà più leggere né modificare alcun dato.
