---
title: Microsoft Teams
area: connections
summary: Chat di Teams, chat delle riunioni e note delle riunioni con un account aziendale o scolastico. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:teams
code: connectors/teams.py, machine/sending/teams_send.py, machine/sources/ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: b60338585f792a6a
---
## Cosa legge

Le tue chat 1:1, di gruppo e delle riunioni in Teams: gli ultimi 7 giorni al momento della connessione, poi i nuovi messaggi ogni pochi minuti. Circa un anno di chat meno recenti e di conversazioni nei canali, con l’approvazione dell’amministratore, viene importato in seguito come [storico](history.md), poco alla volta, senza rallentare nulla.

Con l’approvazione dell’amministratore, legge anche:

- Le conversazioni nei canali dei tuoi team.
- Le trascrizioni delle riunioni che hai organizzato.
- Le note delle riunioni e le attività di Copilot, se hai una licenza Microsoft 365 Copilot.

Ogni trascrizione o serie di note viene aggiunta alla relativa riunione nel Calendario, con l’etichetta **Da Teams**. Se non ci sono trascrizioni o note, la chat della riunione è comunque disponibile.

I bot, le app e i messaggi di sistema sono esclusi.

## Cosa può fare

Rispondere nella chat 1:1, di gruppo o della riunione da cui proviene un’attività. The Machine prepara la risposta, che viene inviata a tuo nome e in quella chat solo dopo che l’hai controllata e hai premuto **Invia ora**. Non avvia mai una nuova chat.

Non pubblica nei canali. Per rispondere in una conversazione di un canale, aprila con **Apri in Teams**.

Inviare e annullare le reazioni nelle chat in cui la connessione a Teams può inviare risposte. Nei messaggi dei canali non è disponibile il selettore delle reazioni perché la connessione non ha l’autorizzazione per inviare messaggi lì.

## Cosa richiede

Microsoft chiede di autorizzare The Machine a leggere le tue chat e il tuo profilo e a inviare messaggi nelle chat a tuo nome. Non serve l’approvazione di un amministratore.

Se hai connesso Teams prima che fosse possibile inviare risposte, la scheda mostra **Riconnettiti per inviare le risposte.** Premi **Riconnetti** e autorizza di nuovo. Nel frattempo, puoi inviare la bozza da Teams.

Per accedere ai canali, alle trascrizioni e alle note di Copilot, l’amministratore della tua organizzazione deve approvare una volta. Fino a quel momento, la scheda di Teams indica cosa non può ancora leggere e perché.

Funziona solo con un account Microsoft aziendale o scolastico. Con gli account personali non ci sono chat di Teams da leggere in questo modo.

## Connetti

Su una Machine ospitata:

1. Nella dashboard, apri **Connessioni**, poi **Chat** per **Microsoft Teams** oppure **Riunioni** per **Riunioni Teams**. In entrambi i casi accedi con lo stesso account.
2. Premi **Accedi con Microsoft** e autorizza l’accesso. Tornerai alla dashboard.
3. Per accedere ai canali e alle note delle riunioni, invia all’amministratore il link mostrato nella pagina di accesso. Dopo l’approvazione, connetti di nuovo Teams.

Durante la configurazione, la pagina di configurazione ha anche **Connetti Microsoft Teams**.

Sul tuo computer, dopo averla [abbinata al tuo account](friends.md#a-machine-on-your-own-computer): apri **Connessioni**, poi **Chat** o **Riunioni**, scegli **Microsoft Teams** o **Riunioni Teams** e premi **Accedi con Microsoft**. In questo caso legge le tue chat e le chat delle riunioni. I canali e le note delle riunioni non sono ancora disponibili.

## Rimuovi

Nella dashboard: apri **Connessioni**, seleziona Microsoft Teams e apri **Dettagli**, poi **Disconnetti**. Su una Machine ospitata, **Rimuovi ↗** apre la pagina di configurazione: lì premi **Rimuovi**. I contenuti già importati restano disponibili.

## Revoca l’accesso da Microsoft

Apri myapps.microsoft.com e rimuovi The Machine. Se Outlook è connesso con lo stesso indirizzo, verrà disconnesso anche quello.
