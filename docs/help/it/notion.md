---
title: Notion
area: connections
summary: Le tue pagine, i commenti, le menzioni e le attività di Notion assegnate a te. Le risposte, le nuove pagine, le modifiche e il completamento delle attività aspettano la tua approvazione.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 676fcb14df724776
---
## Cosa legge

Le pagine a cui può accedere la tua connessione a Notion. Include:

- I commenti sulle tue pagine, le risposte alle discussioni a cui partecipi e i commenti in cui ti viene menzionato. Un commento che richiede il tuo intervento diventa un'attività.
- Gli elementi del database assegnati a te, con la relativa scadenza e il relativo stato. Ognuno diventa un'attività e la scadenza appare in **Calendario**. Quando completi l'elemento in Notion, l'attività si chiude da sola. **Annulla** la riapre.
- Le pagine che hai scritto o modificato negli ultimi 2 giorni, con il loro testo. Una casella non selezionata, un'azione da fare o un'attività successiva a una riunione possono diventare un'attività. Il resto fornisce contesto.
- Le nuove pagine che altri aggiungono e che puoi vedere, con il loro testo. In un database, solo le righe create da un'app, per esempio un'app per appunti.
- Gli appunti delle riunioni: gli appunti delle riunioni di Notion AI e le pagine con trascrizioni create da un'app per appunti, per esempio come righe in un database delle riunioni. Compaiono nella riunione in **Calendario**, con l'etichetta **Da Notion**, come gli appunti di Zoom o Granola. Solo le attività da fare assegnate a te diventano attività. Le caselle selezionate e gli elementi assegnati ad altri forniscono contesto.
- Una notifica discreta quando qualcuno modifica una pagina che avevi chiesto di modificare. Non emette mai suoni né vibra.

Le pagine funzionano come note di [Obsidian](obsidian.md). Quando modifichi una pagina, viene aggiornata la stessa pagina. Quando la tua Machine lavora a un'attività, legge solo le pagine pertinenti, nell'area dell'attività. Quando ti connetti per la prima volta, le tue pagine vengono aggiunte solo come contesto, quindi non riempiono l'elenco delle attività.

Quando un'attività fa riferimento a qualcosa che potresti aver annotato, come una decisione, un prezzo o un piano, la tua Machine cerca una volta nelle tue pagine, incluse quelle meno recenti, in base al titolo.

La prima sincronizzazione risale a 7 giorni prima. Le persone vengono associate al tuo [Graph](graph.md) tramite il loro indirizzo email. Se Notion non lo fornisce, l'associazione avviene solo quando il nome completo corrisponde esattamente a quello di una sola persona nel tuo Graph.

Per usare Notion solo per svolgere attività, disattiva **Leggi pagine e commenti** in **Dettagli**.

## Cosa può fare

Quando un'attività o una riunione richiede un'altra pagina, la tua Machine legge quella pagina, solo mentre ci lavora. Di un file allegato a una pagina vede solo il nome. Trova le pagine in base al titolo, non ai file che contengono.

Ognuna di queste azioni aspetta la tua approvazione nell'attività corrispondente:

- Rispondere a un commento nella relativa discussione.
- Creare una nuova pagina. Rimane privata finché non la condividi.
- Modificare una pagina. Premi **Rivedi le modifiche** per vedere ogni paragrafo prima e dopo, poi **Salva**. Scrive solo nella pagina che hai visualizzato. Se qualcuno la modifica nel frattempo, non viene scritto nulla e l'attività te lo segnala.
- Contrassegnare come completata un'attività assegnata a te. Cambia solo il suo stato.

Non elimina, condivide o sposta mai una pagina.

## Collegala

1. Nella dashboard: **Connessioni**, **Documenti e file**, Notion. Oppure, nella pagina di configurazione di una Machine ospitata, all'indirizzo app.themachine.computer/setup: **Altre fonti**, Notion. Sul tuo computer, associala prima al tuo account.
2. Premi **Accedi con Notion**, scegli lo spazio di lavoro e le pagine a cui può accedere, poi autorizza l'accesso.
3. Tornata a The Machine, la connessione verifica subito l'accesso e mostra il nome dello spazio di lavoro.

Per aggiungere un altro spazio di lavoro, collega di nuovo Notion.

## Incolla un token

In **Oppure incolla un token di integrazione**, premi **Recupera il tuo token**. Notion apre la pagina delle integrazioni: crea un'integrazione interna, autorizza la lettura e l'inserimento di contenuti e commenti, e la lettura delle informazioni utente con gli indirizzi email. Copia il token, incollalo e premi **Collega**.

Poi, in Notion, condividi le tue pagine con l'integrazione da **Connessioni** su ciascuna pagina. Sul tuo computer, anche `assistant connect notion` te lo chiede.

## Rimuovila

- Nella dashboard: **Connessioni**, apri Notion, **Dettagli**, poi **Disconnetti**. I contenuti già importati restano.
- Se usi una Machine ospitata, puoi anche premere **Rimuovi** accanto a Notion nella pagina di configurazione.

## Revoca l'accesso in Notion

In Notion: **Impostazioni**, **Connessioni**, poi disconnetti The Machine. Se hai incollato un token, elimina l'integrazione dalla pagina delle integrazioni.
