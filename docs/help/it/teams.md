---
title: Microsoft Teams
area: connections
summary: Chat di Teams, chat delle riunioni e note delle riunioni per un account aziendale o scolastico. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:teams
code: connectors/teams.py, machine/sending/teams_send.py, machine/sources/ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: 1bff400d8ba71d9c
---
## Cosa legge

Le tue chat individuali, di gruppo e delle riunioni in Teams: gli ultimi 7 giorni quando colleghi Teams, poi i nuovi messaggi ogni pochi minuti. Circa un anno di chat meno recenti e di thread dei canali, con l’autorizzazione dell’amministratore, arriva in seguito come [cronologia](history.md), un po’ alla volta, senza bloccare il resto.

Con l’autorizzazione dell’amministratore, legge anche:

- I thread dei canali nei tuoi team.
- Le trascrizioni delle riunioni che hai organizzato.
- Gli appunti e le attività di Copilot per le riunioni, se hai una licenza Microsoft 365 Copilot.

Ogni trascrizione o serie di appunti viene aggiunta alla riunione corrispondente nel Calendario, con l’etichetta **Da Teams**. Se non sono disponibili, la chat della riunione resta comunque accessibile.

I bot, le app e i messaggi di sistema sono esclusi.

## Cosa può fare

Rispondere nella chat individuale, di gruppo o della riunione da cui arriva un’attività. La tua Machine prepara la bozza della risposta, che viene inviata solo dopo che l’hai controllata e hai premuto **Invia ora**, a tuo nome e in quella chat. Non avvia mai una nuova chat.

Non pubblica nei canali. Per rispondere in un thread del canale, aprilo con **Apri in Teams**.

Inviare e ritirare reazioni nelle chat in cui la connessione a Teams può inviare risposte. I messaggi dei canali non hanno un selettore di reazioni perché la connessione non ha l’autorizzazione per inviare messaggi lì.

## Quali autorizzazioni servono

Microsoft chiede di consentire a The Machine di leggere le tue chat e il tuo profilo e di inviare messaggi nelle chat a tuo nome. Non serve l’autorizzazione di un amministratore.

Se hai collegato Teams prima che fosse possibile inviare risposte, la scheda mostra **Riconnetti per inviare risposte.** Premi **Riconnetti** e conferma di nuovo. Fino ad allora, puoi inviare la bozza da Teams.

Per i canali, le trascrizioni e gli appunti di Copilot, serve che l’amministratore della tua organizzazione approvi l’accesso una volta. Fino a quel momento, la scheda di Teams indica cosa non può ancora leggere e perché.

Funziona solo con un account Microsoft aziendale o scolastico. Gli account personali non hanno chat di Teams accessibili in questo modo.

## Collegalo

Su una Machine ospitata:

1. Nella dashboard, apri **Connessioni**, poi **Chat** per **Microsoft Teams** oppure **Riunioni** per **Riunioni Teams**. In entrambi i casi, l’accesso è lo stesso.
2. Premi **Accedi con Microsoft** e conferma. Tornerai alla dashboard.
3. Per i canali e gli appunti delle riunioni, invia all’amministratore il link mostrato nella pagina di accesso. Dopo l’approvazione, collega di nuovo Teams.

Durante la configurazione, nella pagina di configurazione trovi anche **Connetti Microsoft Teams**.

Sul tuo computer, dopo averlo [associato al tuo account](friends.md#a-machine-on-your-own-computer): apri **Connessioni**, poi **Chat** o **Riunioni**, scegli **Microsoft Teams** o **Riunioni Teams** e premi **Accedi con Microsoft**. In questo modo può leggere le chat e le chat delle riunioni. I canali e gli appunti delle riunioni non sono ancora disponibili.

## Rimuovilo

Nella dashboard: apri **Connessioni**, seleziona Microsoft Teams, poi **Dettagli** e **Disconnetti**. I contenuti già importati restano.

## Revoca l’accesso da Microsoft

Apri myapps.microsoft.com e rimuovi The Machine. Se Outlook è collegato con lo stesso indirizzo, verrà scollegato anche Outlook.
