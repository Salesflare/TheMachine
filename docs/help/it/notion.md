---
title: Notion
area: connections
summary: Le tue pagine, i commenti, le menzioni e le attività che ti sono assegnate su Notion. Le risposte, le nuove pagine, le modifiche e il completamento delle attività aspettano la tua conferma.
covers: connector:notion
code: connectors/notion.py, machine/sending/doc_writes.py, machine/todos/notion_heads_up.py, machine/meetings/meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 2ef457acf5f2edc0
---
## Cosa legge

Le pagine che la tua connessione a Notion può vedere. Include:

- I commenti sulle tue pagine, le risposte alle discussioni a cui partecipi e i commenti in cui ti citano. Quelli che richiedono un tuo intervento diventano attività.
- Gli elementi del database che ti sono assegnati, con scadenza e stato. Ognuno diventa un’attività e la relativa scadenza appare in **Calendario**. Quando completi l’elemento in Notion, l’attività si chiude automaticamente. **Annulla** la riapre.
- Le pagine che hai scritto o modificato negli ultimi 2 giorni, con il loro testo. Una casella non selezionata, un’azione da fare o un promemoria dopo una riunione possono diventare attività. Il resto rimane come contesto.
- Le nuove pagine che altre persone aggiungono e che puoi vedere, con il loro testo. Nei database, solo le righe create da un’app, per esempio un’app per prendere appunti.
- Le note delle riunioni: le note delle riunioni di Notion AI e le pagine con le trascrizioni create da un’app per prendere appunti, per esempio come righe in un database di riunioni. Appaiono sulla riunione in **Calendario**, contrassegnate come **Da Notion**, come le note di Zoom o Granola. Solo le azioni che spettano a te diventano attività. Le caselle selezionate e le attività assegnate ad altre persone restano come contesto.
- Un avviso discreto quando qualcuno modifica una pagina che avevi chiesto di aggiornare. Non fa mai vibrare il telefono.

Le pagine funzionano come le note di [Obsidian](obsidian.md). Quando modifichi una pagina, viene aggiornata quella stessa pagina. Quando la tua Machine lavora a un’attività, legge solo le pagine pertinenti, e solo nell’area dell’attività. Quando colleghi Notion per la prima volta, le tue pagine vengono aggiunte solo come contesto, così non riempiono le tue attività.

Se elimini una pagina, la sposti nel cestino o smetti di condividerla con The Machine, la tua Machine la dimentica al controllo successivo: il testo, le versioni precedenti e i commenti.

Quando un’attività riguarda qualcosa che potresti aver annotato, come una decisione, un prezzo o un piano, la tua Machine cerca una volta nelle tue pagine, anche in quelle meno recenti, usando il titolo.

La prima sincronizzazione risale a 7 giorni fa. In seguito, le pagine meno recenti vengono aggiunte gradualmente come [cronologia](history.md), fino a circa un anno prima per impostazione predefinita, così la tua Machine può trovarle in base al significato. Non diventano mai attività. Le persone vengono collegate al tuo [Graph](graph.md) tramite il loro indirizzo email. Se Notion non lo condivide, vengono collegate solo se il loro nome completo corrisponde esattamente a quello di una sola persona nel tuo Graph.

Per usare Notion solo per svolgere attività, disattiva **Leggi pagine e commenti** in **Dettagli**.

## Cosa può fare

Quando un’attività o una riunione richiede un’altra pagina, la tua Machine legge solo quella pagina, e solo mentre ci lavora. Di un file presente in una pagina vede solo il nome. Trova le pagine in base al titolo, non i file al loro interno.

Ognuna di queste azioni aspetta la tua conferma nell’attività corrispondente:

- Rispondere a un commento nella relativa discussione.
- Creare una nuova pagina. Rimane privata finché non la condividi.
- Modificare una pagina. Premi **Rivedi le modifiche** per vedere ogni paragrafo prima e dopo, poi **Salva**. Le modifiche vengono applicate solo alla pagina che hai esaminato. Se nel frattempo qualcuno la modifica, non viene scritto nulla e l’attività te lo segnala.
- Segnare come completata un’attività che ti è assegnata. Cambia solo il suo stato.

Non elimina, condivide o sposta mai una pagina.

## Collegare Notion

1. Nella dashboard: **Connessioni**, **Documenti e file**, Notion. Oppure, nella pagina di configurazione di una Machine ospitata, all’indirizzo app.themachine.computer/setup: **Altre fonti**, Notion. Sul tuo computer, prima devi abbinarla al tuo account.
2. Premi **Accedi con Notion**, scegli l’area di lavoro e le pagine che può vedere, poi autorizza l’accesso.
3. Tornando a The Machine, controlla subito l’accesso e mostra il nome dell’area di lavoro.

Per aggiungere un’altra area di lavoro, collega di nuovo Notion.

## Incollare un token

In **Oppure incolla un token di integrazione**, premi **Recupera il tuo token**. Notion apre la pagina delle integrazioni: crea un’integrazione interna, autorizza la lettura e l’inserimento di contenuti e commenti, e la lettura delle informazioni utente con gli indirizzi email. Copia il token, incollalo e premi **Collega**.

Poi condividi le tue pagine con l’integrazione in Notion, da **Connessioni** su ogni pagina. Sul tuo computer, te lo chiede anche `assistant connect notion`.

## Rimuovere Notion

- Nella dashboard: **Connessioni**, apri Notion, **Dettagli**, poi **Disconnetti**. I contenuti già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Notion nella pagina di configurazione.

## Revocare l’accesso in Notion

In Notion: **Impostazioni**, **Connessioni**, poi disconnetti The Machine. Se hai incollato un token, elimina l’integrazione dalla pagina delle integrazioni.
