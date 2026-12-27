---
title: Pagine
area: graph
summary: Pagine private che puoi creare e personalizzare, con le tue bacheche, attività e calendario, i dati dei servizi collegati, tabelle ricavate dai tuoi messaggi e contenuti scritti da te.
covers: tab:pages
code: machine/knowledge/living_pages.py, machine/knowledge/page_shape.py, machine/knowledge/page_figures.py, machine/app/page_own.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: 8f409055170ae96b
---
**Pagine** è una funzione sperimentale. Quando è attiva sulla tua Machine, compare nella barra laterale. Le pagine restano private.

## Crea una pagina

Scegli **Nuova pagina**. Scrivi nel campo in basso cosa vuoi vedere, in qualsiasi lingua, per esempio «la nostra visibilità nell’IA rispetto a due concorrenti» o «una tabella dei preventivi per il giardino». Oppure inizia a scrivere. Puoi anche chiedere una pagina nella chat di un’attività.

La tua Machine crea la pagina migliore possibile a partire da quello che hai scritto, poi puoi modificarla. «I nostri due concorrenti principali» viene cercato tra i dati. Se ti fa una domanda, rispondi nello stesso campo.

Una pagina consulta prima di tutto ciò che la tua Machine conserva: bacheche, progetti, persone, attività, obiettivi, routine e calendario. Scrivi «chi sta avanzando nel flusso di test» e trova la bacheca giusta, anche se il suo nome usa parole diverse. La pagina mostra:

- quanti progetti ci sono in ogni fase e quanto tempo ci sono rimasti in media
- chi si è spostato, da quale fase a quale e quando
- chi non si è spostato durante l’intero periodo
- chi ha raggiunto l’ultima fase e quanti giorni ci ha messo

Se hai più bacheche, scegline un’altra accanto al periodo: tutta la pagina mostrerà i dati di quella bacheca. Il nome che la pagina si assegna cambia insieme alla pagina; quello che le hai dato tu resta invariato. Il nome di un progetto apre il progetto.

Il campo serve solo a modificare la pagina. Se chiedi un consiglio o qualcosa da fare, come «invia questa email ogni lunedì», ti propone **Apri nella chat**: crea una nuova attività con la tua frase già inserita, che non viene creata finché non la aggiungi.

## Modificala

Scrivi nello stesso campo cosa vuoi cambiare: «ultimi 90 giorni», «metti prima la tabella», «rimuovi le fonti». Oppure modifica la pagina manualmente:

- **Periodo**: scegli un periodo sotto il nome della pagina. Un grafico può avere un periodo diverso, che puoi selezionare dal menu ⋯.
- **Confronta**: aggiungi fino a tre concorrenti a un grafico. Tocca × per rimuoverne uno.
- **⋯** su un blocco: trascinalo per spostarlo, oppure toccalo per spostarlo, rinominarlo o rimuoverlo, o per visualizzare un grafico come tabella.
- **Le tue parole**: scrivi sotto l’ultimo blocco. Le righe che iniziano con un trattino diventano un elenco. Con **Aggiungi le attività aperte alle attività** nel menu ⋯ dell’elenco, puoi trasformarle in attività.
- **Tabelle**: tocca una cella di una tabella ricavata dai tuoi messaggi per correggerla. La tua versione viene mantenuta.
- **Ordine**: scrivi «ordina per data». Gli elementi più recenti vengono mostrati per primi, oppure quelli in scadenza prima se sono tutti futuri. Scrivi «prima i più vecchi» per invertire l’ordine.

**Brand nelle risposte dell’IA** e **Per modello di IA** mostrano la media del periodo scelto e indicano se è aumentata o diminuita rispetto al periodo precedente. Se non ci sono abbastanza giorni per un confronto attendibile, la cella lo segnala. Un servizio che fornisce solo il dato più recente per ogni modello di IA mostra solo quello.

Se non cambia nulla, il campo spiega perché: la pagina mostra già quel dato, la pagina non può farlo e indica cosa può fare, oppure non ha trovato informazioni sull’argomento.

Per ogni modifica è disponibile **Annulla**. Se un’operazione richiede troppo tempo o non riesce, non cambia nulla e la frase resta nel campo, così puoi riprovare.

## Da dove arrivano i dati

I dati che la tua Machine conserva vengono calcolati ogni volta che apri la pagina, senza IA. Gli spostamenti sulla bacheca sono disponibili a partire dal primo che è stato conservato. La riga sotto il nome della pagina indica da quando. Se il periodo scelto inizia prima, non ci sono dati da confrontare e vengono mostrati solo quelli conservati.

I dati provengono dai servizi che hai collegato, come Rankshift, Trakkr, Stripe o Salesforce, e vengono letti ogni volta che apri la pagina. Le tabelle vengono create a partire dai tuoi messaggi e dalle tue riunioni, cercando le informazioni in base alle parole e al significato. Vengono aggiornate quando cambiano i messaggi.

Tocca la riga sotto il nome della pagina per vedere le fonti e quanto sono aggiornate. La cronologia del browser non viene mai usata.

Mentre è in corso un [esperimento](experiments.md) per un obiettivo, una pagina può anche mostrare le domande che pone il tuo servizio di visibilità nell’IA, iniziando da quelle che ti citano meno.

Se una pagina richiede un servizio che non hai collegato, ti dice quale. Collegalo da lì e la pagina si aggiornerà automaticamente al termine della prima lettura.
