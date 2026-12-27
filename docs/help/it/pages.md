---
title: Pagine
area: graph
summary: Pagine private da creare come vuoi, con le tue bacheche, attività e calendario, i dati dei servizi collegati, le tabelle ricavate dai tuoi messaggi e i tuoi testi.
covers: tab:pages
code: machine/knowledge/living_pages.py, machine/knowledge/page_shape.py, machine/knowledge/page_figures.py, machine/app/page_own.py, machine/knowledge/page_work.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: c1d0540d73075552
---
**Pagine** è una funzione sperimentale. Quando è attiva per la tua Machine, appare nella barra laterale. Le pagine restano private.

## Crea una pagina

Scegli **Nuova pagina**. Nel campo in basso, descrivi cosa vuoi vedere, in qualsiasi lingua, per esempio «la nostra visibilità nell’IA rispetto a due concorrenti» o «una tabella dei preventivi per il giardino». Oppure inizia a scrivere. Puoi anche chiedere una pagina nella chat di un’attività.

La tua Machine crea la pagina migliore possibile a partire dalla tua richiesta, poi puoi modificarla. «I nostri due concorrenti principali» viene cercato nei dati. Se ti fa una domanda, rispondi nello stesso campo.

La pagina cerca prima tra le informazioni che la tua Machine conserva: bacheche, progetti, persone, attività, obiettivi, routine e calendario. Scrivi «chi sta avanzando nella pipeline di test» e troverà la bacheca adatta, anche se il nome usa parole diverse. La pagina mostra:

- quanti progetti ci sono in ogni fase e quanto tempo ci sono rimasti in media
- chi è passato da una fase a un’altra e quando
- chi non è avanzato durante tutto il periodo
- chi ha raggiunto l’ultima fase e quanti giorni ci ha messo

Se hai più bacheche, scegline un’altra accanto al periodo e tutta la pagina mostrerà i dati relativi a quella bacheca. Il nome scelto dalla pagina cambia insieme alla bacheca; quello che hai scelto tu resta invariato. Seleziona il nome di un progetto per aprirlo.

Le informazioni che ha già sono subito visibili nella pagina. Cercare nei tuoi messaggi, appunti e riunioni richiede più tempo, fino a qualche minuto. La pagina mostra subito il nome e le sezioni, che si riempiono appena sono pronte. Sopra il campo vedi a che punto è, con **Ferma**.

Se vuoi, puoi uscire dalla pagina, chiudere l’app o continuare a modificarla mentre aspetti. Se scrivi altro nel campo, la pagina ne terrà conto. Nell’elenco, lo stato della pagina è **In preparazione**; riceverai una notifica quando sarà pronta se non la stai guardando. Viene creata una pagina alla volta.

Se non trova qualcosa, la pagina indica cosa manca. Se potrebbe esserci altro oltre a quello che ha trovato, te lo dice. Sotto ogni tabella trovi quanti messaggi ha letto e in che intervallo di tempo. Se si ferma prima di completare tutte le sezioni, quello che ha trovato resta e **Continua** prosegue con il resto. Quando raggiungi il limite del tuo piano IA, si mette in pausa e riprende da sola in seguito; puoi comunque fare modifiche che non richiedono ricerche.

Il campo serve solo a modificare la pagina. Se chiedi un consiglio o un’attività da svolgere, come «invia questa email ogni lunedì», ti propone **Apri nella chat**: crea una nuova attività con la tua frase già inserita, che non fa nulla finché non la aggiungi.

## Modifica la pagina

Nel campo, scrivi cosa vuoi cambiare: «ultimi 90 giorni», «metti prima la tabella», «rimuovi le fonti». Oppure modifica la pagina manualmente:

- **Periodo**: selezionalo sotto il nome della pagina. Un grafico può avere un periodo diverso, che trovi nel menu ⋯.
- **Confronta**: aggiungi fino a tre concorrenti a un grafico. Tocca × per rimuoverne uno.
- **⋯** su un blocco: trascinalo per spostarlo oppure toccalo per spostarlo, rinominarlo o rimuoverlo, o per visualizzare un grafico come tabella.
- **Le tue parole**: scrivi sotto l’ultimo blocco. Le righe che iniziano con un trattino diventano un elenco. Dal menu ⋯ dell’elenco, **Aggiungi le attività aperte alle attività** trasforma le voci in attività.
- **Tabelle**: tocca una cella di una tabella ricavata dai tuoi messaggi per correggerla. La tua versione viene mantenuta.
- **Ordine**: scrivi «ordina per data». Gli elementi più recenti vengono mostrati per primi, oppure quelli in scadenza prima, se sono tutti futuri. Scrivi «prima i meno recenti» per invertire l’ordine.

**Brand nelle risposte dell’IA** e **Per modello di IA** mostrano la media del periodo scelto e indicano se è aumentata o diminuita rispetto al periodo precedente. Se non ci sono abbastanza giorni per un confronto attendibile, la cella te lo segnala. Un servizio che fornisce solo l’ultimo dato disponibile per ogni modello di IA mostra solo quello.

Se non può applicare una modifica, il campo spiega perché: la pagina mostra già quell’informazione, non può fare quella cosa (e ti dice cosa può fare) oppure non ha trovato informazioni al riguardo.

Puoi **Annulla**re ogni modifica. Se in quel momento la tua frase non è interpretabile, non cambia nulla e resta nel campo, così puoi riprovare.

## Da dove arrivano i dati

I dati che la tua Machine conserva vengono calcolati ogni volta che apri la pagina, senza IA. Gli spostamenti in una bacheca sono registrati a partire dal primo dato conservato: la riga sotto il nome della pagina indica da quando. Se il periodo scelto inizia prima, non ci sono dati con cui fare un confronto e vengono mostrati solo quelli conservati.

I dati provengono dai servizi che hai collegato, come Rankshift, Trakkr, Stripe o Salesforce, e vengono letti ogni volta che apri la pagina. Le tabelle vengono create a partire dai tuoi messaggi, appunti e riunioni, cercando sia le parole che il significato.

Ogni riga proviene da messaggi che la tua Machine riesce a ritrovare; i dati che non compaiono nei messaggi vengono esclusi. Quando apri una pagina, se una tabella ha più di un giorno, viene aggiornata se i suoi messaggi sono cambiati. La creazione di una pagina si limita a leggere: non invia messaggi, non modifica dati e non apre altro.

Tocca la riga sotto il nome della pagina per vedere le fonti e quanto sono aggiornate. La cronologia del browser non viene mai usata.

Mentre è attivo un [esperimento](experiments.md) su un obiettivo, la pagina può mostrare anche le domande del servizio di visibilità nell’IA, con in cima quelle che ti menzionano meno.

Se una pagina ha bisogno di un servizio che non hai collegato, ti dice quale. Collegalo da lì: la pagina si aggiornerà da sola al termine della prima lettura.
