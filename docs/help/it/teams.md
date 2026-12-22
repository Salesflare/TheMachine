---
title: Microsoft Teams
area: connections
summary: Chat di Teams, chat delle riunioni e note delle riunioni per un account aziendale o scolastico. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:teams
code: connectors/teams.py, machine/sending/teams_send.py, ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: ed251e9c4aa37cfd
---
## Cosa legge

Le tue chat 1:1, di gruppo e delle riunioni in Teams: gli ultimi 7 giorni al momento della connessione, poi i nuovi messaggi ogni pochi minuti. Circa un anno di chat meno recenti e, con l’approvazione dell’amministratore, le conversazioni nei canali vengono importati in seguito come [cronologia](history.md), poco alla volta e senza rallentare il resto.

Con l’approvazione dell’amministratore, legge anche:

- Le conversazioni nei canali dei tuoi team.
- Le trascrizioni delle riunioni che hai organizzato.
- Le note delle riunioni e le attività suggerite da Copilot, se hai una licenza Microsoft 365 Copilot.

Ogni trascrizione o serie di note viene aggiunta alla riunione corrispondente nel tuo Calendario, con l’etichetta **Da Teams**. Anche senza trascrizioni o note, la chat della riunione resta disponibile.

I bot, le app e i messaggi di sistema vengono esclusi.

## Cosa può fare

Rispondere nella chat 1:1, di gruppo o della riunione da cui proviene un’attività. The Machine prepara la risposta, che viene inviata a tuo nome nella chat solo dopo che l’hai controllata e hai premuto **Invia ora**. Non avvia mai una nuova chat.

Non pubblica nei canali. Per rispondere in una conversazione di un canale, aprila con **Apri in Teams**.

Aggiungere e rimuovere reazioni nelle chat in cui la connessione a Teams può inviare risposte. I messaggi nei canali non hanno il selettore di reazioni perché la connessione non ha il permesso di inviare messaggi lì.

## Autorizzazioni richieste

Microsoft chiede di consentire a The Machine di leggere le tue chat e il tuo profilo e di inviare messaggi nelle chat a tuo nome. Non serve l’approvazione dell’amministratore.

Se hai collegato Teams prima di consentire l’invio, sulla scheda compare **Riconnetti per inviare risposte.** Premi **Riconnetti** e approva di nuovo. Fino ad allora, puoi inviare la bozza da Teams.

Per accedere ai canali, alle trascrizioni e alle note di Copilot, serve l’approvazione dell’amministratore della tua organizzazione. Fino a quel momento, la scheda di Teams indica cosa non può ancora leggere e perché.

Funziona solo con un account Microsoft aziendale o scolastico. Gli account personali non hanno chat di Teams leggibili in questo modo.

## Connetti Teams

Su una Machine ospitata:

1. Nella dashboard, apri **Connessioni**, poi **Chat** per **Microsoft Teams** o **Riunioni** per **Riunioni Teams**. Per entrambe le opzioni usi lo stesso accesso.
2. Premi **Accedi con Microsoft** e approva. Tornerai alla dashboard.
3. Per i canali e le note delle riunioni, invia all’amministratore il link mostrato nella pagina di accesso. Dopo l’approvazione, collega di nuovo Teams.

Durante la configurazione, trovi anche **Connetti Microsoft Teams** nella pagina di configurazione.

Sul tuo computer, dopo aver [associato la tua Machine al tuo account](friends.md#a-machine-on-your-own-computer), apri **Connessioni**, poi **Chat** o **Riunioni**, seleziona **Microsoft Teams** o **Riunioni Teams** e premi **Accedi con Microsoft**. In questo caso, legge le tue chat e le chat delle riunioni. I canali e le note delle riunioni non sono ancora disponibili.

## Rimuovi Teams

Nella dashboard, apri **Connessioni**, seleziona Microsoft Teams, poi **Dettagli** e **Disconnetti**. I dati già importati restano.

## Revoca l’accesso in Microsoft

Apri myapps.microsoft.com e rimuovi The Machine. Se Outlook è collegato con lo stesso indirizzo, verrà disconnesso anche quello.
