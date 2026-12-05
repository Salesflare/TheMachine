---
title: Notion
area: connections
summary: Commenti, menzioni e attività di Notion assegnate a te. Risposte, nuove pagine, modifiche e completamento delle attività aspettano la tua conferma.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 5f2725ec4c9b760a
---
## Cosa legge

Le pagine che la tua connessione a Notion può vedere. Include:

- I commenti sulle tue pagine, le risposte alle discussioni a cui partecipi e i commenti in cui ti menzionano. Quelli che richiedono il tuo intervento diventano un’attività.
- Gli elementi dei database assegnati a te, con la relativa scadenza e il relativo stato. Ognuno diventa un’attività e la scadenza appare in **Calendario**. Quando l’elemento è completato in Notion, l’attività si chiude da sola. **Annulla** la riapre.
- Le nuove pagine che altre persone aggiungono e che puoi vedere.
- Un avviso discreto quando qualcuno modifica una pagina che avevi chiesto di modificare. Non fa mai vibrare il telefono.

La prima sincronizzazione risale a 7 giorni fa. Le persone vengono associate al tuo [Graph](graph.md) tramite il loro indirizzo email. Se Notion non ne fornisce uno, vengono associate solo tramite un nome completo che corrisponde esattamente a quello di una sola persona nel tuo Graph.

Per usarla solo per svolgere attività, disattiva **Leggere commenti e menzioni** in **Dettagli**.

## Cosa può fare

Quando un’attività o una riunione richiede il testo di una pagina, la tua Machine legge quella pagina solo mentre ci lavora. Di un file presente nella pagina vede solo il nome. Trova le pagine dal titolo, non dai file che contengono.

Ognuna di queste azioni aspetta la tua conferma nell’attività corrispondente:

- Rispondere a un commento nella relativa discussione.
- Creare una nuova pagina. È privata finché non la condividi.
- Modificare una pagina. Premi **Rivedi le modifiche** per vedere ogni paragrafo prima e dopo, poi **Salva**. Le modifiche vengono applicate solo alla pagina così come l’hai vista. Se nel frattempo qualcuno l’ha modificata, non viene scritto nulla e l’attività te lo segnala.
- Contrassegnare come completata un’attività assegnata a te. Cambia solo il suo stato.

Non elimina, condivide né sposta mai una pagina.

## Collega Notion

1. Nella dashboard: **Connessioni**, **Documenti e file**, Notion. Oppure, nella pagina di configurazione di una Machine ospitata, su app.themachine.computer/setup: **Altre fonti**, Notion. Sul tuo computer, prima collegala al tuo account.
2. Premi **Accedi con Notion**, scegli il tuo spazio di lavoro e le pagine che può vedere, quindi autorizza l’accesso.
3. Tornata in The Machine, la connessione verifica subito l’accesso e mostra il nome dello spazio di lavoro.

Per aggiungere un altro spazio di lavoro, aggiungi di nuovo Notion.

## Incolla un token

In **Oppure incolla un token di integrazione**, premi **Recupera il tuo token**. Notion apre la pagina delle integrazioni: crea un’integrazione interna, consenti la lettura e l’inserimento di contenuti e commenti, oltre alla lettura delle informazioni utente con indirizzi email. Copia il token, incollalo e premi **Collega**.

Poi condividi le tue pagine con l’integrazione in Notion, da **Connessioni** in ogni pagina. Sul tuo computer, te lo chiede anche `assistant connect notion`.

## Rimuovi la connessione

- Nella dashboard: **Connessioni**, apri Notion, **Dettagli**, poi **Disconnetti**. I contenuti già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Notion nella pagina di configurazione.

## Revoca l’accesso in Notion

In Notion: **Impostazioni**, **Connessioni**, poi disconnetti The Machine. Per un token incollato, elimina l’integrazione dalla pagina delle integrazioni.
