---
title: Notion
area: connections
summary: Le tue pagine e i tuoi commenti su Notion, le menzioni e le attività che ti sono assegnate. Le risposte, le nuove pagine, le modifiche e il completamento delle attività attendono la tua conferma.
covers: connector:notion
code: connectors/notion.py, machine/sending/doc_writes.py, machine/todos/notion_heads_up.py, machine/meetings/meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 046715c134d0496a
---
## Cosa legge

Le pagine visibili dalla tua connessione a Notion. Include:

- I commenti sulle tue pagine, le risposte alle discussioni a cui partecipi e i commenti in cui vieni menzionato. Quelli che richiedono il tuo intervento diventano attività.
- Gli elementi dei database che ti sono assegnati, con la relativa scadenza e lo stato. Ognuno diventa un’attività e la sua scadenza appare in **Calendario**. Quando l’elemento viene completato in Notion, l’attività si chiude da sola. **Annulla** la riapre.
- Le pagine che hai scritto o modificato negli ultimi 2 giorni, con il loro testo. Una casella non selezionata, un’azione da svolgere o un promemoria successivo a una riunione possono diventare un’attività. Il resto serve da contesto.
- Le nuove pagine che altre persone aggiungono e che puoi vedere, con il loro testo. In un database, include solo le righe create da un’app, per esempio un’app per gli appunti.
- Gli appunti delle riunioni: gli appunti delle riunioni di Notion AI e le pagine con trascrizioni create da un’app per gli appunti, per esempio come righe in un database di riunioni. Compaiono sulla riunione in **Calendario**, contrassegnati con **Da Notion**, come gli appunti di Zoom o Granola. Solo le azioni da svolgere assegnate a te diventano attività. Le caselle selezionate e le attività assegnate ad altre persone servono da contesto.
- Una notifica discreta quando qualcuno modifica una pagina che avevi chiesto di aggiornare. Non emette mai suoni o vibrazioni.

Le pagine funzionano come gli appunti di [Obsidian](obsidian.md). Quando modifichi una pagina, viene aggiornata quella esistente. Quando la tua Machine lavora a un’attività, legge solo le pagine pertinenti, nell’area dell’attività. Quando ti connetti per la prima volta, le tue pagine vengono aggiunte solo come contesto, così non riempiono l’elenco delle attività.

Quando elimini una pagina, la sposti nel cestino o smetti di condividerla con The Machine, la tua Machine la dimentica al controllo successivo: il testo, le versioni precedenti e i commenti.

Quando un’attività richiama qualcosa che potresti aver annotato, come una decisione, un prezzo o un piano, la tua Machine cerca una volta nelle tue pagine, anche in quelle più vecchie, usando il titolo.

La prima sincronizzazione include gli ultimi 7 giorni. In seguito, le pagine più vecchie vengono aggiunte gradualmente come [cronologia](history.md), fino a circa un anno prima per impostazione predefinita, così la tua Machine può trovarle in base al significato. Non diventano mai attività. Le persone vengono associate al tuo [Graph](graph.md) tramite il loro indirizzo email. Se Notion non lo condivide, vengono associate solo se il loro nome completo corrisponde esattamente a quello di una sola persona nel tuo Graph.

Per usare Notion solo per svolgere attività, disattiva **Leggere pagine e commenti** in **Dettagli**.

## Cosa può fare

Quando un’attività o una riunione richiede un’altra pagina, la tua Machine legge solo quella pagina e solo mentre ci lavora. Per un file su una pagina vede solo il nome. Trova le pagine in base al titolo, non ai file che contengono.

Ognuna di queste azioni attende la tua conferma nell’attività corrispondente:

- Rispondere a un commento nella relativa discussione.
- Creare una nuova pagina. Resta privata finché non la condividi.
- Modificare una pagina. Premi **Rivedi le modifiche** per confrontare ogni paragrafo prima e dopo, poi **Salva**. Le modifiche vengono scritte solo nella pagina che hai esaminato. Se nel frattempo qualcuno l’ha modificata, non viene scritto nulla e l’attività te lo segnala.
- Contrassegnare come completata un’attività che ti è assegnata. Cambia solo il suo stato.

Non elimina, condivide o sposta mai una pagina.

## Connetti Notion

1. Nella dashboard: **Connessioni**, **Documenti e file**, Notion. Oppure, nella pagina di configurazione di una Machine ospitata su app.themachine.computer/setup: **Altre fonti**, Notion. Se usi il tuo computer, prima abbinalo al tuo account.
2. Premi **Accedi con Notion**, scegli l’area di lavoro e le pagine che può vedere, poi autorizza l’accesso.
3. Tornato in The Machine, l’accesso viene verificato subito e viene mostrato il nome dell’area di lavoro.

Per aggiungere un’altra area di lavoro, aggiungi di nuovo Notion.

## Incolla un token

In **Oppure incolla un token di integrazione**, premi **Recupera il tuo token**. Notion apre la pagina delle integrazioni: crea un’integrazione interna, consenti la lettura e l’inserimento di contenuti e commenti, e la lettura delle informazioni utente, compresi gli indirizzi email. Copia il token, incollalo e premi **Collega**.

Poi condividi le tue pagine con l’integrazione da Notion, in **Connessioni** su ogni pagina. Vengono incluse anche le pagine contenute in una pagina condivisa. Se ne trova pochissime, la scheda di Notion in **Connessioni** te lo segnala. Se usi il tuo computer, te lo chiede anche `assistant connect notion`.

## Rimuovi la connessione

- Nella dashboard: **Connessioni**, apri Notion, **Dettagli**, poi **Disconnetti**. Quello che è già stato importato resta.
- Se usi una Machine ospitata, puoi anche premere **Rimuovi** accanto a Notion nella pagina di configurazione.

## Revoca l’accesso in Notion

In Notion: **Impostazioni**, **Connessioni**, poi disconnetti The Machine. Se hai incollato un token, elimina l’integrazione dalla pagina delle integrazioni.
