---
title: Notion
area: connections
summary: Le tue pagine, i commenti, le menzioni e le attività di Notion assegnate a te. Le risposte, le nuove pagine, le modifiche e il contrassegno delle attività come completate attendono la tua approvazione.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, machine/meetings/meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: df62086ee292d86b
---
## Cosa legge

Le pagine che la tua connessione a Notion può vedere. Include:

- I commenti sulle tue pagine, le risposte alle discussioni a cui partecipi e i commenti in cui ti menzionano. Se uno richiede il tuo intervento, diventa un’attività.
- Gli elementi del database assegnati a te, con la relativa scadenza e lo stato. Ognuno diventa un’attività e la scadenza appare in **Calendario**. Quando l’elemento viene completato in Notion, l’attività si chiude da sola. **Annulla** la riapre.
- Le pagine che hai scritto o modificato negli ultimi 2 giorni, con il relativo testo. Una casella non selezionata, un’azione da svolgere o un promemoria successivo a una riunione possono diventare un’attività. Il resto è contesto.
- Le nuove pagine che altre persone aggiungono e che puoi vedere, con il relativo testo. In un database, solo le righe create da un’app, per esempio un’app per appunti.
- Gli appunti delle riunioni: gli appunti delle riunioni di Notion AI e le pagine con le trascrizioni create da un’app per appunti, per esempio come righe in un database delle riunioni. Appaiono sulla riunione in **Calendario**, con l’etichetta **Da Notion**, come gli appunti di Zoom o Granola. Solo le azioni da svolgere che ti riguardano diventano attività. Le caselle selezionate e le attività assegnate ad altre persone restano contesto.
- Una notifica discreta quando qualcuno modifica una pagina che avevi chiesto di far modificare. Non emette mai un suono.

Le pagine funzionano come le note di [Obsidian](obsidian.md). Quando modifichi una pagina, si aggiorna la stessa pagina. Quando la tua Machine lavora a un’attività, legge solo le pagine pertinenti, e solo nell’area dell’attività. Quando colleghi Notion per la prima volta, le tue pagine vengono aggiunte solo come contesto, così non riempiono le tue attività.

Quando elimini una pagina, la sposti nel cestino o smetti di condividerla con The Machine, la tua Machine la dimentica al controllo successivo: il testo, le versioni precedenti e i commenti.

Quando un’attività si basa su qualcosa che potresti aver annotato, come una decisione, un prezzo o un piano, la tua Machine cerca una volta nelle tue pagine, anche in quelle meno recenti, usando il titolo.

La prima sincronizzazione copre gli ultimi 7 giorni. In seguito, le pagine meno recenti vengono aggiunte gradualmente come [cronologia](history.md), fino a circa un anno prima per impostazione predefinita, così la tua Machine può trovarle in base al significato. Non diventano mai attività. Le persone vengono collegate al tuo [Graph](graph.md) tramite il loro indirizzo email. Se Notion non lo condivide, vengono collegate solo se nel tuo Graph c’è una sola persona con lo stesso nome completo.

Per usarla solo per svolgere attività, disattiva **Leggi pagine e commenti** in **Dettagli**.

## Cosa può fare

Quando un’attività o una riunione richiede un’altra pagina, la tua Machine legge solo quella pagina, e solo mentre ci lavora. Di un file presente in una pagina vede solo il nome. Cerca le pagine in base al titolo, non i file che contengono.

Ognuna di queste azioni attende la tua approvazione nella relativa attività:

- Rispondere a un commento nella relativa discussione.
- Creare una nuova pagina. Resta privata finché non la condividi.
- Modificare una pagina. Premi **Rivedi le modifiche** per vedere ogni paragrafo prima e dopo, poi **Salva**. Le modifiche vengono scritte solo nella pagina che hai visto. Se nel frattempo qualcuno l’ha modificata, non viene scritto nulla e l’attività te lo segnala.
- Contrassegnare come completata un’attività assegnata a te. Cambia solo lo stato.

Non elimina, condivide né sposta mai una pagina.

## Collega Notion

1. Nella dashboard: **Connessioni**, **Documenti e file**, Notion. Oppure, nella pagina di configurazione di una Machine ospitata, vai su app.themachine.computer/setup e seleziona **Altre fonti**, Notion. Se usi il tuo computer, prima abbinala al tuo account.
2. Premi **Accedi con Notion**, scegli il tuo spazio di lavoro e le pagine che può vedere, quindi autorizza l’accesso.
3. Tornato in The Machine, controlla subito l’accesso e mostra il nome dello spazio di lavoro.

Per aggiungere un altro spazio di lavoro, aggiungi di nuovo Notion.

## Incolla invece un token

In **Oppure incolla un token di integrazione**, premi **Recupera il tuo token**. Notion apre la pagina delle integrazioni: crea un’integrazione interna, autorizza la lettura e l’inserimento di contenuti e commenti, e la lettura delle informazioni utente con gli indirizzi email. Copia il token, incollalo e premi **Collega**.

Poi condividi le tue pagine con l’integrazione in Notion, selezionando **Connessioni** su ogni pagina. Se usi il tuo computer, te lo chiede anche `assistant connect notion`.

## Rimuovi Notion

- Nella dashboard: **Connessioni**, apri Notion, **Dettagli**, poi **Disconnetti**. Quello che è già stato importato resta.
- Se usi una Machine ospitata, puoi anche premere **Rimuovi** accanto a Notion nella pagina di configurazione.

## Revoca l’accesso in Notion

In Notion: **Impostazioni**, **Connessioni**, poi disconnetti The Machine. Se hai incollato un token, elimina l’integrazione dalla pagina delle integrazioni.
