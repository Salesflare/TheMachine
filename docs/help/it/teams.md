---
title: Microsoft Teams
area: connections
summary: Chat, chat delle riunioni e note delle riunioni di Teams per un account aziendale o scolastico. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:teams
code: connectors/teams.py, teams_send.py, ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: 3fddcd89a70e6d15
---
## Cosa legge

Le tue chat 1:1, di gruppo e delle riunioni in Teams: gli ultimi 7 giorni al momento della connessione, poi i nuovi messaggi ogni pochi minuti. Circa un anno di chat meno recenti e di conversazioni nei canali, con l’approvazione di chi amministra l’organizzazione, verrà importato in seguito come [cronologia](history.md), poco alla volta e senza rallentare le altre attività.

Con l’approvazione di chi amministra l’organizzazione, legge anche:

- Le conversazioni nei canali dei tuoi team.
- Le trascrizioni delle riunioni che hai organizzato.
- Le note delle riunioni e le attività suggerite da Copilot, se hai una licenza Microsoft 365 Copilot.

Ogni trascrizione o serie di note viene aggiunta alla riunione corrispondente nel Calendario, con l’etichetta **Da Teams**. Se non sono disponibili, la chat della riunione è comunque presente.

I bot, le app e i messaggi di sistema vengono esclusi.

## Cosa può fare

Rispondere nella chat 1:1, di gruppo o della riunione da cui proviene un’attività. La Machine prepara la risposta, che viene inviata solo dopo che l’hai controllata e hai premuto **Invia ora**. La risposta viene inviata a tuo nome, in quella chat. Non avvia mai una nuova chat.

Non pubblica nei canali. Per rispondere in una conversazione di un canale, aprila con **Apri in Teams**.

Aggiungere e rimuovere reazioni nelle chat in cui la connessione a Teams può inviare risposte. Nei messaggi dei canali non è disponibile il selettore delle reazioni, perché la connessione non ha il permesso di inviarle.

## Cosa richiede

Microsoft chiede di consentire a The Machine di leggere le tue chat e il tuo profilo e di inviare messaggi nelle chat a tuo nome. Non serve l’approvazione di chi amministra l’organizzazione.

Se hai collegato Teams prima che fosse possibile inviare risposte, nella scheda compare **Riconnetti per inviare risposte.** Premi **Riconnetti** e approva di nuovo. Fino ad allora, puoi inviare la bozza da Teams.

Per i canali, le trascrizioni e le note di Copilot serve l’approvazione di chi amministra la tua organizzazione, una sola volta. Fino ad allora, la scheda di Teams indica cosa non può ancora leggere e perché.

Funziona solo con un account Microsoft aziendale o scolastico. Gli account personali non hanno chat di Teams leggibili in questo modo.

## Collegalo

Su una Machine ospitata:

1. Nella dashboard, apri **Connessioni**, poi **Chat** per **Microsoft Teams** oppure **Riunioni** per **Riunioni Teams**. In entrambi i casi, accedi con lo stesso account.
2. Premi **Accedi con Microsoft** e approva. Tornerai alla dashboard.
3. Per i canali e le note delle riunioni, invia a chi amministra l’organizzazione il link mostrato nella pagina di accesso. Dopo l’approvazione, collega di nuovo Teams.

Durante la configurazione, anche la pagina di setup mostra **Collega Microsoft Teams**.

Sul tuo computer, dopo averla [associata al tuo account](friends.md#a-machine-on-your-own-computer), apri **Connessioni**, poi **Chat** o **Riunioni**, scegli **Microsoft Teams** o **Riunioni Teams** e premi **Accedi con Microsoft**. In questo caso può leggere le tue chat e le chat delle riunioni. I canali e le note delle riunioni non sono ancora disponibili.

## Rimuovilo

Nella dashboard: apri **Connessioni**, seleziona Microsoft Teams, poi **Dettagli** e **Disconnetti**. I contenuti già importati restano disponibili.

## Revoca l’accesso in Microsoft

Apri myapps.microsoft.com e rimuovi The Machine. Se Outlook è collegato con lo stesso indirizzo, verrà scollegato anche quello.
