---
title: Notion
area: connections
summary: Le tue pagine, i commenti, le menzioni e le attività che ti sono assegnate su Notion. Le risposte, le nuove pagine, le modifiche e il completamento delle attività attendono la tua conferma.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 6d9c5670e851266b
---
## Cosa legge

Le pagine che la tua connessione a Notion può vedere. Include:

- I commenti sulle tue pagine, le risposte alle discussioni a cui partecipi e i commenti in cui ti menzionano. Un commento che richiede il tuo intervento diventa un’attività.
- Gli elementi del database assegnati a te, con la relativa scadenza e lo stato. Ognuno diventa un’attività e la scadenza appare in **Calendario**. Quando l’elemento viene completato in Notion, l’attività si chiude da sola. **Annulla** la riapre.
- Le pagine che hai scritto o modificato negli ultimi 2 giorni, con il relativo testo. Una casella non selezionata, un’azione da svolgere o un’attività di follow-up dopo una riunione può diventare un’attività. Il resto serve da contesto.
- Le nuove pagine che altre persone aggiungono e che puoi vedere, con il relativo testo. In un database, solo le righe create da un’app, per esempio un’app per prendere appunti.
- Gli appunti delle riunioni: gli appunti delle riunioni di Notion AI e le pagine con trascrizioni create da un’app per prendere appunti, per esempio come righe in un database di riunioni. Appaiono sulla riunione in **Calendario**, con l’etichetta **Da Notion**, come gli appunti di Zoom o Granola. Solo le azioni che spettano a te diventano attività. Le caselle selezionate e le attività assegnate ad altre persone servono da contesto.
- Una notifica discreta quando qualcuno modifica una pagina che avevi chiesto di far modificare. Non fa mai vibrare il dispositivo.

Le pagine funzionano come le note di [Obsidian](obsidian.md). Quando modifichi una pagina, si aggiorna la stessa pagina. Quando la tua Machine lavora a un’attività, legge solo le pagine pertinenti, nell’area dell’attività. Quando ti connetti per la prima volta, le tue pagine vengono aggiunte solo come contesto, così non riempiono le tue attività.

La prima sincronizzazione include gli ultimi 7 giorni. Le persone vengono associate al tuo [Graph](graph.md) tramite il loro indirizzo email. Se Notion non lo condivide, vengono associate solo tramite il nome completo, se corrisponde a quello di una sola persona nel tuo Graph.

Per usare Notion solo per svolgere attività, disattiva **Leggi pagine e commenti** in **Dettagli**.

## Cosa può fare

Quando un’attività o una riunione richiede un’altra pagina, la tua Machine legge quella pagina solo mentre ci lavora. Di un file presente in una pagina vede solo il nome. Trova le pagine tramite il titolo, non i file al loro interno.

Per ognuna di queste azioni, l’attività attende la tua conferma:

- Rispondere a un commento nella relativa discussione.
- Creare una nuova pagina. Rimane privata finché non la condividi.
- Modificare una pagina. Premi **Rivedi le modifiche** per vedere ogni paragrafo prima e dopo, poi **Salva**. Scrive solo nella pagina che hai visto. Se qualcuno la modifica nel frattempo, non viene scritto nulla e l’attività te lo segnala.
- Segnare come completata un’attività assegnata a te. Cambia solo lo stato.

Non elimina, condivide o sposta mai una pagina.

## Connetti Notion

1. Nella dashboard: **Connessioni**, **Documenti e file**, Notion. Oppure, nella pagina di configurazione di una Machine ospitata su app.themachine.computer/setup: **Altre fonti**, Notion. Sul tuo computer, prima associala al tuo account.
2. Premi **Accedi con Notion**, scegli l’area di lavoro e le pagine che può vedere, quindi autorizza l’accesso.
3. Una volta tornato in The Machine, controlla subito l’accesso e mostra il nome dell’area di lavoro.

Per collegare un’altra area di lavoro, aggiungi di nuovo Notion.

## Incolla un token

In **Oppure incolla un token di integrazione**, premi **Recupera il tuo token**. Notion apre la pagina delle integrazioni: crea un’integrazione interna, autorizza la lettura e l’inserimento di contenuti e commenti, e la lettura delle informazioni utente con gli indirizzi email. Copia il token, incollalo e premi **Collega**.

Poi condividi le tue pagine con l’integrazione in Notion, alla voce **Connessioni** di ogni pagina. Sul tuo computer, te lo chiede anche `assistant connect notion`.

## Rimuovi Notion

- Nella dashboard: **Connessioni**, apri Notion, **Dettagli**, poi **Disconnetti**. I dati già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Notion nella pagina di configurazione.

## Revoca l’accesso in Notion

In Notion: **Impostazioni**, **Connessioni**, poi disconnetti The Machine. Se hai incollato un token, elimina l’integrazione dalla pagina delle integrazioni.
