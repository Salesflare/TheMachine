---
title: Salesforce
area: connections
summary: Deal, attività e interazioni di Salesforce sulle persone e sui progetti. Se attivi l’opzione, può mantenere aggiornati i dati di contatto in Salesforce.
covers: connector:salesforce
code: connectors/salesforce.py, crm_sync.py, onboarding.py
site: Connect Salesforce, More sources, Remove, Sign in with Salesforce
translated: c278286d0e0e73a5
---
## Cosa legge

I nuovi deal e quelli che passano a un’altra fase o cambiano importo. Le tue attività aperte, le chiamate e le altre attività registrate come completate con note, oltre alle riunioni con una descrizione. Legge gli ultimi 7 giorni al momento della connessione, poi importa i nuovi elementi ogni 15 minuti.

Ogni deal diventa un progetto nel tuo Graph. I contatti associati compaiono sulle rispettive persone come contatti Salesforce nel relativo account.

## Cosa può modificare

Niente, finché non attivi **Aggiorna i dati di contatto**. L’accesso a Salesforce resta sulla tua Machine.

## Collega Salesforce

Su una Machine ospitata:

1. Apri la pagina di configurazione all’indirizzo app.themachine.computer/setup e vai su **Altre fonti**.
2. Apri Salesforce e premi **Collega Salesforce**.
3. Accedi a Salesforce e autorizza The Machine (realizzata da Salesflare).

Oppure, nella dashboard: vai su **Connessioni**, **Clienti**, seleziona Salesforce e premi **Accedi con Salesforce**. Se usi una Machine sul tuo computer, prima collegala al tuo account.

Il tuo utente Salesforce deve avere accesso all’API, incluso nella maggior parte delle edizioni.

## Aggiorna i dati di contatto

Quando la tua Machine trova dati più recenti su uno dei tuoi contatti Salesforce, può aggiornare il contatto: qualifica, telefono e link a LinkedIn, se la tua organizzazione ha un campo LinkedIn per i contatti.

1. In **Connessioni**, apri Salesforce, poi **Aggiorna i dati di contatto** sulla scheda e premi **Mostra cosa cambierebbe**.
2. Controlla l’elenco, poi premi **Attiva** oppure **Non ora**.

Ecco quali dati aggiorna:

- Solo informazioni condivise dalla persona stessa, per esempio sul suo profilo LinkedIn o Slack, oppure impostate da te nella sua pagina. Mai informazioni dedotte.
- Solo se l’informazione è più recente dell’ultima modifica del contatto in Salesforce. Le modifiche fatte in Salesforce hanno la precedenza.
- Solo i campi con valori diversi e mai un campo vuoto. Non modifica mai l’indirizzo email né l’account.
- Ogni modifica viene registrata con la data nella pagina della persona.

Premi **Disattiva** per interrompere gli aggiornamenti. Una connessione condivisa dalla tua Fleet può solo leggere i dati.

## Rimuovi la connessione

- Nella dashboard: vai su **Connessioni**, apri Salesforce, poi **Dettagli** e **Disconnetti**. I dati già importati restano.
- Su una Machine ospitata, **Disconnetti ↗** apre la pagina di configurazione: premi **Rimuovi** accanto a Salesforce.

## Revoca l’accesso in Salesforce

In Salesforce, apri le impostazioni personali e poi Connected Apps OAuth Usage, oppure chiedi all’amministratore di revocare l’accesso di The Machine. A quel punto non potrà più leggere né modificare dati.
