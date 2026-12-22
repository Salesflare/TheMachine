---
title: Salesforce
area: connections
summary: Offerte, compiti e attività di Salesforce sulle tue persone e sui tuoi progetti. Se attivi l’opzione, può mantenere aggiornati i dati di contatto.
covers: connector:salesforce
code: connectors/salesforce.py, machine/people/crm_sync.py, onboarding.py
site: Connect Salesforce, More sources, Remove, Sign in with Salesforce
translated: 1df4c098db540112
---
## Cosa legge

Le nuove offerte e quelle che passano a un’altra fase o cambiano importo. I tuoi compiti aperti, le chiamate e le altre attività registrate come completate con note, oltre alle riunioni con una descrizione. I dati degli ultimi 7 giorni al momento della connessione, poi quelli nuovi ogni 15 minuti.

Ogni offerta diventa un progetto nel tuo Graph e i contatti associati compaiono nelle pagine delle persone, come contatti Salesforce nella rispettiva azienda.

## Cosa può modificare

Niente, finché non attivi **Aggiorna i dati di contatto**. L’accesso a Salesforce resta sulla tua Machine.

## Connetti Salesforce

Su una Machine ospitata:

1. Apri la pagina di configurazione su app.themachine.computer/setup e vai a **Altre fonti**.
2. Apri Salesforce e premi **Connetti Salesforce**.
3. Accedi a Salesforce e autorizza The Machine (realizzata da Salesflare).

Oppure, nella dashboard: **Connessioni**, **Clienti**, scegli Salesforce e premi **Accedi con Salesforce**. Se usi il tuo computer, prima collega la Machine al tuo account.

L’utente Salesforce deve avere accesso all’API, incluso nella maggior parte delle edizioni.

## Aggiorna i dati di contatto

Quando la tua Machine trova dati più aggiornati per uno dei tuoi contatti Salesforce, può aggiornare lì il contatto: qualifica, telefono e link a LinkedIn, se la tua organizzazione ha un campo LinkedIn per i contatti.

1. In **Connessioni**, apri Salesforce, poi **Aggiorna i dati di contatto** sulla relativa scheda e premi **Mostra cosa cambierebbe**.
2. Controlla l’elenco, poi premi **Attiva** oppure **Non ora**.

Ecco come funziona:

- Usa solo informazioni scritte dalla persona, per esempio sul suo profilo LinkedIn o Slack, oppure inserite da te nella sua pagina. Non fa mai supposizioni.
- Aggiorna solo i dati più recenti dell’ultima modifica del contatto in Salesforce. Se un dato è stato modificato lì, mantiene la modifica fatta in Salesforce.
- Aggiorna solo i campi diversi e mai quelli vuoti. Non modifica mai l’indirizzo email o l’azienda.
- Ogni modifica viene aggiunta alla pagina della persona con la relativa data.

Premi **Disattiva** per interrompere gli aggiornamenti. Una connessione condivisa dalla tua Fleet legge soltanto i dati.

## Rimuovi la connessione

- Nella dashboard: apri **Connessioni**, seleziona Salesforce, vai a **Dettagli** e premi **Disconnetti**. I dati già importati restano.
- Su una Machine ospitata, premi **Disconnetti ↗** per aprire la pagina di configurazione, poi premi **Rimuovi** accanto a Salesforce.

## Revoca l’accesso in Salesforce

In Salesforce, apri le impostazioni personali e vai a Connected Apps OAuth Usage, oppure chiedi all’amministratore di revocare l’accesso di The Machine. A quel punto non potrà più leggere né modificare alcun dato.
