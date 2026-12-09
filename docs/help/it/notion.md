---
title: Notion
area: connections
summary: Le tue pagine, i commenti, le menzioni e le attività di Notion assegnate a te. Le risposte, le nuove pagine, le modifiche e il completamento delle attività aspettano la tua approvazione.
covers: connector:notion
code: connectors/notion.py, doc_writes.py, notion_heads_up.py, meeting_notes.py
site: Sign in with Notion, Connect, More sources, Remove
translated: 6a101153493bd0c6
---
## Cosa legge

Le pagine che la tua connessione a Notion può vedere. Include:

- I commenti sulle tue pagine, le risposte alle discussioni a cui partecipi e i commenti in cui ti menzionano. Se un commento richiede il tuo intervento, diventa un’attività.
- Gli elementi dei database assegnati a te, con la relativa scadenza e lo stato. Ognuno diventa un’attività e la scadenza appare in **Calendario**. Quando l’elemento viene completato in Notion, l’attività si chiude automaticamente. **Annulla** la riapre.
- Le pagine che hai scritto o modificato negli ultimi 2 giorni, con il relativo testo. Una casella non selezionata, un’azione da svolgere o un’attività successiva a una riunione possono diventare un’attività. Il resto serve da contesto.
- Le nuove pagine che altre persone aggiungono e che puoi vedere, con il relativo testo. Nei database, solo le righe create da un’app, per esempio un’app per prendere appunti.
- Gli appunti delle riunioni: gli appunti delle riunioni di Notion AI e le pagine con trascrizioni create da un’app per prendere appunti, per esempio come righe in un database di riunioni. Appaiono sulla riunione in **Calendario**, contrassegnate con **Da Notion**, come gli appunti di Zoom o Granola. Solo le azioni da svolgere che riguardano te diventano attività. Le caselle selezionate e le attività assegnate ad altre persone servono da contesto.
- Una notifica discreta quando qualcuno modifica una pagina che avevi chiesto di modificare. Non emette mai suoni o vibrazioni.

Le pagine funzionano come le note di [Obsidian](obsidian.md). Quando modifichi una pagina, si aggiorna la stessa pagina. Quando la tua Machine lavora a un’attività, legge solo le pagine pertinenti, limitatamente all’area dell’attività. Quando colleghi Notion per la prima volta, le tue pagine vengono aggiunte solo come contesto, così non riempiono le tue attività.

Quando un’attività fa emergere qualcosa che potresti aver annotato, come una decisione, un prezzo o un piano, la tua Machine cerca una volta nelle tue pagine, incluse quelle meno recenti, usando il titolo.

La prima sincronizzazione recupera i dati degli ultimi 7 giorni. In seguito, le pagine più vecchie vengono aggiunte gradualmente come [cronologia](history.md), per impostazione predefinita fino a circa un anno fa, così la tua Machine può trovarle in base al significato. Non diventano mai attività. Le persone vengono collegate al tuo [Graph](graph.md) tramite il loro indirizzo email. Se Notion non lo condivide, vengono collegate solo se nel tuo Graph c’è una sola persona con quel nome completo esatto.

Per usare Notion solo per svolgere attività, disattiva **Leggi pagine e commenti** in **Dettagli**.

## Cosa può fare

Quando un’attività o una riunione richiede un’altra pagina, la tua Machine legge solo quella pagina e solo mentre ci lavora. Per un file su una pagina, vede solo il nome. Cerca le pagine in base al titolo, non i file al loro interno.

Ognuna di queste azioni aspetta la tua approvazione nell’attività corrispondente:

- Rispondere a un commento nella relativa discussione.
- Creare una nuova pagina. Resta privata finché non la condividi.
- Modificare una pagina. Premi **Rivedi le modifiche** per vedere ogni paragrafo prima e dopo, poi **Salva**. La modifica viene scritta solo nella pagina che hai visualizzato. Se nel frattempo qualcuno l’ha modificata, non viene scritto nulla e l’attività te lo segnala.
- Segnare come completata un’attività assegnata a te. Cambia solo lo stato.

Non elimina, condivide o sposta mai una pagina.

## Collega Notion

1. Nella dashboard: **Connessioni**, **Documenti e file**, Notion. Oppure, nella pagina di configurazione di una Machine ospitata, su app.themachine.computer/setup: **Altre fonti**, Notion. Sul tuo computer, prima abbina la tua Machine al tuo account.
2. Premi **Accedi con Notion**, scegli l’area di lavoro e le pagine che può vedere, poi autorizza l’accesso.
3. Tornata in The Machine, la connessione verifica subito l’accesso e mostra il nome dell’area di lavoro.

Per collegare un’altra area di lavoro, aggiungi di nuovo Notion.

## Incolla un token

In **Oppure incolla un token di integrazione**, premi **Recupera il tuo token**. Notion apre la pagina delle integrazioni: crea un’integrazione interna, autorizza la lettura e l’inserimento di contenuti e commenti, oltre alla lettura delle informazioni degli utenti con i loro indirizzi email. Copia il token, incollalo e premi **Collega**.

Poi, in Notion, condividi le tue pagine con l’integrazione, da **Connessioni** in ogni pagina. Anche sul tuo computer ti verrà chiesto di inserire il token: `assistant connect notion`.

## Rimuovi Notion

- Nella dashboard: **Connessioni**, apri Notion, seleziona **Dettagli**, poi **Disconnetti**. I dati già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Notion nella pagina di configurazione.

## Revoca l’accesso da Notion

In Notion: **Impostazioni**, **Connessioni**, poi disconnetti The Machine. Se hai incollato un token, elimina l’integrazione dalla pagina delle integrazioni.
