---
title: Notion
area: connections
summary: Le tue pagine, i commenti, le menzioni e le attività che ti sono state assegnate su Notion. Le risposte, le nuove pagine, le modifiche e il completamento delle attività attendono la tua conferma.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 9dad02ca9db240c6
---
## Cosa legge

Le pagine che la tua connessione a Notion può vedere. Include:

- I commenti sulle tue pagine, le risposte alle discussioni a cui partecipi e i commenti in cui ti viene menzionato. Quelli che richiedono il tuo intervento diventano un’attività.
- Gli elementi dei database assegnati a te, con la relativa scadenza e lo stato. Ognuno diventa un’attività e la scadenza appare in **Calendario**. Quando l’elemento viene completato su Notion, l’attività si chiude automaticamente. **Annulla** la riapre.
- Le pagine che hai scritto o modificato negli ultimi 2 giorni, con il loro testo. Una casella non selezionata, un’azione da fare o un seguito dopo una riunione possono diventare un’attività. Il resto resta come contesto.
- Le nuove pagine che puoi vedere e che qualcun altro aggiunge, con il loro testo. In un database, solo le righe create da un’app, per esempio un’app per prendere appunti.
- Gli appunti delle riunioni: gli appunti delle riunioni di Notion AI e le pagine con trascrizioni create da un’app per prendere appunti, per esempio come righe in un database delle riunioni. Appaiono sulla riunione in **Calendario**, contrassegnati con **Da Notion**, come gli appunti di Zoom o Granola. Solo le azioni assegnate a te diventano attività. Le caselle selezionate e le attività assegnate ad altri restano come contesto.
- Una notifica discreta quando qualcuno modifica una pagina che avevi chiesto di aggiornare. Non ti avvisa mai con una vibrazione.

Le pagine funzionano come le note di [Obsidian](obsidian.md). Quando modifichi una pagina, si aggiorna la stessa pagina. Quando la tua Machine lavora su un’attività, legge solo le pagine pertinenti, e solo nell’area dell’attività. Quando colleghi Notion per la prima volta, le tue pagine vengono aggiunte solo come contesto, così non riempiono le tue attività.

Quando elimini una pagina, la sposti nel cestino o smetti di condividerla con The Machine, la tua Machine la dimentica al controllo successivo: il testo, le versioni precedenti e i commenti.

Quando un’attività fa riferimento a qualcosa che potresti aver annotato, come una decisione, un prezzo o un piano, la tua Machine cerca una volta nelle tue pagine, anche in quelle più vecchie, usando il titolo.

La prima sincronizzazione copre gli ultimi 7 giorni. In seguito, le pagine più vecchie vengono aggiunte gradualmente come [cronologia](history.md), risalendo a circa un anno per impostazione predefinita, così la tua Machine può trovarle in base al significato. Non diventano mai attività. Le persone vengono collegate al tuo [Graph](graph.md) tramite il loro indirizzo email. Se Notion non lo condivide, vengono collegate solo quando il loro nome completo corrisponde esattamente a quello di una sola persona nel tuo Graph.

Per usare Notion solo per svolgere attività, disattiva **Leggi pagine e commenti** in **Dettagli**.

## Cosa può fare

Quando un’attività o una riunione richiede un’altra pagina, la tua Machine legge quella pagina solo mentre ci lavora. Di un file su una pagina vede solo il nome. Trova le pagine in base al titolo, non ai file che contengono.

Ognuna di queste azioni attende la tua conferma nell’attività:

- Rispondere a un commento nella relativa discussione.
- Creare una nuova pagina. Resta privata finché non la condividi.
- Modificare una pagina. Premi **Rivedi le modifiche** per vedere ogni paragrafo prima e dopo, poi premi **Salva**. La tua Machine scrive solo nella pagina che hai visualizzato. Se nel frattempo qualcuno l’ha modificata, non viene scritto nulla e l’attività te lo segnala.
- Contrassegnare come completata un’attività assegnata a te. Cambia solo il suo stato.

Non elimina, condivide o sposta mai una pagina.

## Collegalo

1. Nella dashboard: **Connessioni**, **Documenti e file**, Notion. Oppure, nella pagina di configurazione di una Machine ospitata, su app.themachine.computer/setup: **Altre fonti**, Notion. Sul tuo computer, associala prima al tuo account.
2. Premi **Accedi con Notion**, scegli l’area di lavoro e le pagine che può vedere, poi autorizza l’accesso.
3. Tornando a The Machine, la connessione viene verificata subito e viene mostrato il nome dell’area di lavoro.

Per collegare un’altra area di lavoro, aggiungi di nuovo Notion.

## Incolla un token

In **Oppure incolla un token di integrazione**, premi **Recupera il tuo token**. Notion apre la pagina delle integrazioni: crea un’integrazione interna, consenti la lettura e l’inserimento di contenuti e commenti e la lettura delle informazioni utente con gli indirizzi email. Copia il token, incollalo e premi **Collega**.

Poi condividi le tue pagine con l’integrazione su Notion, in **Connessioni** su ogni pagina. Sul tuo computer, anche `assistant connect notion` te lo chiede.

## Rimuovilo

- Nella dashboard: **Connessioni**, apri Notion, **Dettagli**, poi **Disconnetti**. I contenuti già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Notion nella pagina di configurazione.

## Revoca l’accesso su Notion

Su Notion: **Impostazioni**, **Connessioni**, poi disconnetti The Machine. Se hai incollato un token, elimina l’integrazione dalla pagina delle integrazioni.
