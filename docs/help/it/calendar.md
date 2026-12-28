---
title: Calendario
area: calendar
summary: La settimana che ti aspetta, tutta in un posto: riunioni, attività in scadenza, attività posticipate e promesse.
covers: tab:calendar
code: dashboard.html, dashboard/todos-trips.js, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 7f64182a89928d0b
---
## Cosa mostra

I tuoi giorni da oggi in poi, con:

- le riunioni dei calendari che hai collegato,
- le attività in scadenza quel giorno e quelle posticipate nel giorno in cui tornano,
- i promemoria sulle attività che hai passato ad altre persone,
- le promesse con una data,
- [viaggi ed eventi](calendar.md#trips-and-events) dalle email di prenotazioni e biglietti.

Una riunione presente in due calendari compare una sola volta. Un calendario condiviso con te mostra gli eventi dell’altra persona in tono attenuato, con il suo nome, e non crea mai un’attività. Gli eventi che durano tutto il giorno o più giorni sono mostrati come eventi giornalieri in ciascun giorno interessato. In Agenda, un viaggio compare per primo in ciascuno dei suoi giorni; in Settimana e Mese, è una fascia che copre tutti i giorni, per esempio «Viaggio a Lisbona».

Un programma concordato insieme è un’unica promessa, contrassegnata con «Con» e il nome dell’altra persona. Una promessa relativa a una riunione di quel giorno con la stessa persona compare sulla riga della riunione.

**In ritardo** compare per primo. Una riunione con un’attività ancora aperta mostra il relativo stato: **Preparazione pronta**, **In preparazione** mentre The Machine ci lavora, oppure **Attività**. Un’attività che risulta completata, perché hai già risposto o perché l’esecuzione l’ha trovata completata, non viene mostrata come **Scadenza**.

## Agenda, settimana o mese

- **Agenda** mostra ogni giorno. Scorri verso il basso per vedere i giorni successivi, oppure verso l’alto (o tocca **Mostra giorni precedenti**) per vedere quelli precedenti. Risale a una settimana prima di quando hai collegato il calendario e una riga in cima indica da quale giorno. Quando è disponibile la [cronologia](history.md), risale a circa un anno prima.
- **Settimana** mostra una griglia, da lunedì a domenica. Sul telefono mostra tre giorni.
- **Mese** mostra l’intero mese. Sul computer mostra fino a tre voci al giorno; sul telefono mostra dei puntini, e toccandone uno viene mostrato l’elenco di quel giorno.

**Oggi**, ‹ e › in alto ti permettono di spostarti tra le settimane o i mesi. La vista scelta viene memorizzata su quel dispositivo.

Nella griglia settimanale, gli eventi che si svolgono alla stessa ora sono affiancati, ma restano leggibili. Gli altri sono indicati con **+N**; selezionalo per aprire quel giorno in Agenda.

## Aprire una voce

Seleziona una riga per aprire la chat dell’attività, la promessa, il viaggio o l’evento oppure la riunione. Per una riunione che non puoi modificare qui, per esempio perché appartiene a un’altra persona o ha invitati, vengono mostrati i dettagli: quando, dove e chi. Le persone che The Machine conosce e le organizzazioni e i progetti associati alla riunione sono link alle rispettive pagine. Se l’invito non indica il nome di una persona, viene mostrato il nome che The Machine conosce, se disponibile; altrimenti, il suo indirizzo.

Se una riunione ha un’attività, la riga apre la riunione e la relativa etichetta (**Attività**, **Preparazione pronta**) apre l’attività. Sul telefono, apri la riunione e tocca l’attività sotto **Attività**.

Nel menu **⋮** in alto a destra, **Apri in Google Calendar** (o **Apri in Outlook**) apre la riunione nel relativo servizio. Non viene apportata alcuna modifica.

Una sala riunioni prenotata per una riunione viene mostrata sotto il luogo, mai come persona o in The Machine.

Il link a una riunione viene mostrato con il nome del servizio, come Zoom, Google Meet o Teams, oppure come **Videochiamata**. Apri la riunione per partecipare.

I file allegati a un invito di Google Calendar sono mostrati sotto **File**. Ognuno è un link alla propria posizione. La tua Machine conserva solo il titolo e il link, mai il file.

## Viaggi ed eventi

Quando nella tua posta arriva una prenotazione di un volo, un hotel, una casa vacanze, un treno, un autobus, un traghetto, un’auto a noleggio, un taxi o un parcheggio in aeroporto, la tua Machine la aggiunge a un viaggio. Le prenotazioni dello stesso itinerario, da una qualsiasi delle tue caselle email, vengono raccolte in un unico viaggio: il treno per l’aeroporto, i voli, l’auto, il soggiorno e il viaggio di ritorno. Le prenotazioni vengono unite quando i giorni si sovrappongono o quando una termina dove inizia l’altra.

Il viaggio viene mostrato come una fascia che copre tutti i suoi giorni. Aprilo per vedere le prenotazioni in ordine cronologico, con orari, indirizzo, codice di prenotazione e posto.

I biglietti per un concerto, una partita, un festival o una conferenza creano un evento, uno per ciascun evento, con il luogo, il codice di prenotazione, il posto e il numero di biglietti. Un secondo ordine per lo stesso evento viene aggiunto allo stesso evento. Un biglietto prenotato dalla casella di lavoro viene indicato come Lavoro, altrimenti come Personale. I biglietti per qualcosa che si svolge durante un viaggio vengono aggiunti al viaggio.

Per un viaggio ancora da fare, la tua Machine indica cosa manca, per esempio **Nessun alloggio prenotato per 2 notti**, oppure che non hai prenotato nulla dall’aeroporto all’hotel. Queste righe sono in tono attenuato e contrassegnate con **Nessuna prenotazione**. Se non hai prenotato alcun soggiorno, nella pagina del viaggio compare solo **Nessun alloggio trovato nelle tue email**, perché potresti alloggiare da amici.

- Ogni riga indica da chi proviene la prenotazione, per esempio **Da Example Tickets**, e apre l’email corrispondente.
- Se dall’email è stata creata un’attività, per esempio per pagare i biglietti, **Apri l’attività** la mostra.
- Le prenotazioni modificate aggiornano la relativa riga; quelle annullate vengono rimosse. Quando tutte le prenotazioni sono annullate, viene rimosso anche il viaggio o l’evento.
- Un rimborso in ritardo ha una propria attività. Se indica il codice di prenotazione di qualcosa che fa parte del viaggio, **Apri l’attività** compare su quella riga.
- Le prenotazioni fatte per qualcun altro, come il volo di una collega inoltrato a te, non compaiono nei tuoi viaggi.

### Il prossimo viaggio sopra le attività

Da una settimana prima del viaggio fino alla sua fine, sopra le tue attività compare una riga con le date e poi il volo, il treno, l’autobus o il traghetto di domani o di oggi, con orario e posto. Se un’email modifica un orario, per due giorni la riga mostra sia il nuovo orario sia quello precedente.

Se hai prenotato un soggiorno solo per alcune notti, la riga compare con due settimane di anticipo e indica quante notti sono senza alloggio, per esempio **1 notte senza alloggio**. Anche la fascia nel Calendario mostra quel numero.

Tocca la riga per aprire il viaggio. **×** la nasconde per quel viaggio su tutti i tuoi dispositivi. Non è un’attività e non invia notifiche. Su una Machine che gestisci autonomamente, `trip_line` in `config.json` la attiva.

### Come vengono lette le prenotazioni

La maggior parte delle conferme include i dettagli in un formato che la tua Machine legge senza IA. Per quelle che non lo fanno, come le email inoltrate o quelle di un piccolo sito di prenotazioni, il tuo [modello](model.md) legge l’email in background, poche alla volta, e si ferma quando sei vicino al limite di utilizzo. Quando la cronologia è disponibile, le email di prenotazione dell’anno di [cronologia](history.md) conservato dalla tua Machine vengono lette in background.

## Note e trascrizione delle riunioni

I dettagli di una riunione hanno due parti. **Note** è il riepilogo, con decisioni e azioni da svolgere. **Trascrizione** riporta parola per parola ciò che è stato detto. All’inizio è ripiegata e ne viene mostrata la durata; **Mostra** la apre.

Se non si caricano, il sistema riprova automaticamente per circa mezzo minuto. Poi tocca **Riprova**.

Ognuna ha le proprie opzioni **Aggiungi note** o **Aggiungi trascrizione**, **Carica file** per un file Markdown o di testo, **Modifica** e **Rimuovi** (tocca due volte). Il contenuto aggiunto a una non compare nell’altra. Per una riunione che puoi modificare, **Note** sotto il modulo le apre.

Se hai collegato [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), le note del servizio compaiono in Note e la trascrizione in Trascrizione, con l’etichetta **Da Zoom**, **Da Google Meet**, **Da Teams**, **Da Granola**, **Da Fireflies** o **Da Notion**. Non sostituiscono mai ciò che hai aggiunto: se sono presenti entrambi, vengono mostrati entrambi.

Le note possono anche essere aggiunte all’evento di calendario della riunione dopo il suo inizio, oppure arrivare via email da Zoom o Gemini. Quando la riunione termina, The Machine crea attività da quelle note solo per i passaggi successivi espliciti. Le stesse note ricevute in due modi creano una sola attività, che indica la riunione come fonte: «Fonte: note di» seguito dalla riunione.

Anche le promesse fatte a tuo nome durante una riunione vengono considerate, comprese quelle contenute nelle note inoltrate da una persona del tuo team. Ci sono due casi da verificare prima: qualcuno con cui non hai mai avuto a che fare dice che hai accettato un lavoro non retribuito, un prezzo più basso o un pagamento; oppure ti viene chiesto di inviare qualcosa a un indirizzo che non hai mai usato.

Quando arrivano le note o la trascrizione di una riunione, The Machine scrive automaticamente le proprie note, contrassegnate con **The Machine, con contesto**. Compaiono accanto alle tue e a quelle dell’app, senza sostituirle.

Includono un breve riepilogo, le decisioni e le azioni da svolgere con i relativi responsabili, nella lingua della riunione, più una o due sezioni specifiche per quel tipo di riunione, come le obiezioni in una chiamata commerciale. Per identificare correttamente nomi e ruoli, legge la trascrizione (oppure le note dell’app), gli invitati che conosce da The Machine, le riunioni precedenti con loro e le promesse ancora aperte.

I nomi trascritti in modo errato vengono corretti usando quelli che The Machine conosce. Se non è sicura, lo dice: «Dentrion (probabilmente Deltrian)». Assegna un nome alle persone non identificate solo quando è chiaro chi siano. Il ruolo o l’organizzazione di qualcuno menzionati durante la riunione vengono mostrati sotto **Persone** e appresi da The Machine.

**Verificato rispetto alla presentazione** elenca numeri, nomi o fatti detti durante la riunione che non corrispondono a quanto riportato in un file condiviso. Controlla i file inviati via email agli invitati in prossimità della riunione e i tuoi documenti pertinenti disponibili in [Docs](docs.md), [Notion](notion.md) o [Obsidian](obsidian.md). Indica i file controllati.

L’operazione viene eseguita una volta per riunione, con il tuo modello in background più economico e nel rispetto dei limiti di utilizzo. Mentre scrive, la riunione mostra **Sto scrivendo le note…**. Se non ci è riuscita, compare **Riprova**.

Puoi chiedere anche alla tua Machine di aggiungerle. Chiedilo in un’attività, per esempio: «aggiungi questa trascrizione alla riunione del consiglio di oggi». Una trascrizione viene aggiunta in Trascrizione, un riepilogo in Note. Nel Calendario, una riunione con queste informazioni mostra **Note** o **Trascrizione**.

The Machine legge entrambe per individuare le attività da svolgere dopo la riunione. Sono di Lavoro o Personali, come la riunione, e vengono condivise con il tuo team solo se anche la riunione è condivisa.

Puoi aprire i dettagli di una riunione ovunque la trovi: su una sequenza temporale, nei risultati di una ricerca nei messaggi o come fonte di un’attività. **Invito originale** nel menu **⋮** in alto a destra mostra l’invito così come è arrivato. Sul telefono si apre in una schermata a parte: **Indietro** in alto a sinistra, o il tasto Indietro del telefono, ti riporta a dove ti trovavi.

## Aggiungere o modificare un evento

Puoi modificare qui il tuo calendario Google. Outlook e gli altri calendari mostrano solo gli eventi. **Nuovo evento** ne aggiunge uno (sul telefono si trova sotto **+** nella barra in alto): scegli il calendario, un titolo e l’orario. Seleziona un evento senza invitati in quel calendario per modificarlo o **Elimina** (tocca due volte).

**Dove** suggerisce luoghi mentre scrivi: prima quelli che hai già usato e le tue organizzazioni, poi gli indirizzi di [OpenStreetMap](https://www.openstreetmap.org), un servizio di mappe gratuito. Per cercarli vengono inviate solo le parole che scrivi. Seleziona un suggerimento oppure mantieni il testo che hai inserito.

Con una Machine autogestita puoi anche scegliere il tuo servizio Photon per cercare indirizzi oppure disattivarlo: `place_search` in `config.json`.

**Invita** aggiunge persone da The Machine o qualsiasi indirizzo email. Questa opzione è disponibile solo nel tuo calendario. Le persone invitate sono elencate sopra il pulsante, che indica anche quante sono: **Aggiungi e invita 2**. Google invia gli inviti quando tocchi il pulsante, non prima. Se non ci sono invitati, nessuno riceve un invito o un aggiornamento.

Un’attività può anche proporre una modifica, per esempio l’aggiunta di un ritiro. Mostra esattamente cosa cambierà e la modifica viene applicata solo se selezioni **Aggiungi**, **Salva** o **Elimina**. Nel tuo calendario Google puoi anche [invitare persone](google-calendar.md#invite-people-from-a-to-do) da un’attività.

Non hai ancora riunioni? Se non hai collegato un calendario, **Collega il tuo calendario** apre Connessioni, dove puoi collegare [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) o [un altro calendario](other-calendars.md).

## Conflitti con l’altro calendario

Quando una riunione di lavoro si sovrappone a qualcosa nel tuo calendario personale, o viceversa, The Machine crea un’attività relativa all’evento più recente. Può preparare un breve messaggio per spostarlo oppure proporti di rifiutare l’invito. Non viene inviato nulla finché non lo approvi.

Un evento che si sovrappone a più eventi crea una sola attività relativa a quell’evento. Se ne sovrappone uno nuovo mentre l’attività è aperta, viene aggiunto alla stessa. Una volta completata o scartata, l’attività ricompare solo se una riunione viene creata o modificata in seguito.

Gli eventi che durano tutto il giorno, quelli con stato libero e quelli provvisori non vengono considerati; ogni conflitto viene segnalato una sola volta. Non vengono considerate nemmeno la posizione di lavoro, il tempo di concentrazione e l’assenza dall’ufficio impostati in Google. Neanche un blocco creato da te che contiene altre riunioni, come una giornata in ufficio, viene considerato: possono entrare in conflitto solo le riunioni al suo interno. Un blocco senza altre persone e senza riunioni, come un volo, può comunque entrare in conflitto con un evento che include altre persone.

Un’attività di Lavoro segnala solo che c’è un conflitto, così il tuo team non vede mai l’evento personale. Solo tu puoi vedere con cosa entra in conflitto: i primi due eventi e il numero di quelli successivi. Un’attività su cui non hai fatto nulla si chiude automaticamente se il conflitto è con un’altra attività o se in realtà non c’era.

## Preparati per le riunioni

Prima di una riunione con persone esterne alla tua azienda, The Machine crea un’attività: **Preparati per** la riunione. È un breve riepilogo:

- **Chi:** chi sono, secondo The Machine, con informazioni sul loro percorso se disponibili.
- **Organizzazione:** di cosa si occupa la loro azienda, per chi e a quale prezzo, se è rilevante per la riunione.
- **Finora:** cosa avete discusso, chiesto e offerto, e a che punto siete. Dopo la riunione, questi messaggi diventano le fonti dell’attività.
- **Concordato in precedenza:**, **Modificato da allora:** e **Ancora aperto:** cosa è emerso nelle riunioni precedenti con le stesse persone, con ogni riga collegata alla riunione o al messaggio da cui proviene.
- **Promesse aperte:** ciò che tu o loro dovete ancora fare, secondo le promesse sulla tua Machine.
- **Questioni aperte:** ciò che è ancora senza risposta.
- **Da decidere o portare:** cosa definire o portare con te e cosa probabilmente interesserà loro.

Quando arrivano altri messaggi sulla riunione, le novità vengono aggiunte in cima sotto **Modificato da allora:**; il resto del riepilogo rimane invariato.

L’attività arriva la mattina di un giorno lavorativo: il giorno stesso se la riunione è nel pomeriggio, altrimenti il giorno lavorativo precedente. È da leggere: seleziona **Fatto** quando l’hai letta. Se nel riepilogo c’è una promessa o una questione da gestire, ha una propria attività.

Fai domande sulla riunione nella sua chat o aggiungi ciò che sai: The Machine risponde oppure integra la tua nota nel riepilogo, per esempio in **Da decidere o portare**, e ne tiene conto. Dal riepilogo non viene inviato nulla.

Le riunioni precedenti vengono considerate se una persona esterna è presente in entrambe, a prescindere dal titolo della riunione o dall’indirizzo usato. The Machine legge le note che la tua Machine ha a disposizione: le tue, quelle dell’app per riunioni o quelle ricevute via email; se non ci sono, usa la trascrizione o le note nell’evento di calendario. Le note più recenti hanno più peso e un punto risolto in seguito non viene mostrato come aperto.

Vengono considerate anche note e messaggi della [Storico](history.md), così il riepilogo include le riunioni precedenti al tuo inizio.

Un riepilogo di lavoro non legge note personali né informazioni dalla Machine di un’altra persona. Potresti leggerlo su uno schermo condiviso, quindi esclude anche le email nella casella di lavoro che hanno generato solo attività Personali, per esempio una domanda sulle foto di una festa. Il testo resta a tua disposizione: non viene incluso in un passaggio e non può essere inviato per una revisione. Se non ci sono note, quelle sezioni non vengono mostrate.

Usa le informazioni già presenti sulla tua Machine. Per una prima riunione con una persona di un’azienda, legge anche la pagina iniziale del sito dell’azienda.

Fa anche una breve ricerca sul web per il nome della persona e dell’azienda. Usa il tuo account ChatGPT o Claude, consumando una piccola parte del relativo piano. Se hai configurato un provider di ricerca in OpenClaw, usa quello. Se usi una chiave API OpenAI o un altro modello senza aver configurato un provider, non viene effettuata alcuna ricerca. Per disattivare solo la ricerca con l’account, imposta `meeting_prep_signin_search` su `false` in `config.json`.

Alla ricerca vengono inviati solo il nome pubblico della persona, il nome dell’azienda e il sito web, mai i tuoi messaggi. I risultati includono un link e vengono riutilizzati per 30 giorni. Con ChatGPT, il modello indica il link ma non ne verifica il contenuto: aprilo prima di fidarti di ciò che dice. Nella chat dell’attività compare **Ha cercato sul web**.

Così, una prima riunione a cui hai accettato di partecipare può avere un riepilogo prima ancora che vi siate scambiati una parola: cosa fa l’azienda, cosa significa per te e, se disponibile, chi è la persona. Se hai solo un nome, vengono conservate le informazioni trovate dalla ricerca solo se indicano una sola persona. Se **Cerca i contatti di lavoro** è disattivato in Impostazioni, Sicurezza, non vengono cercate informazioni né effettuate ricerche.

Una riunione ricorrente genera un riepilogo solo se ci sono novità dall’ultima volta: un messaggio, delle note o una promessa. Indica cosa c’è di nuovo, non quanto riportato nell’ultimo riepilogo. Viene creato dopo la riunione precedente, al massimo per due riunioni ricorrenti al giorno.

Una riunione con solo persone del tuo team ha un riepilogo solo se le note precedenti della stessa serie (o con lo stesso titolo e una persona in comune) contengono un punto che ti riguarda: un tuo passaggio ancora da completare, una domanda per te, una decisione ancora da prendere o una promessa che hai fatto. I passaggi che spettano solo ai colleghi non generano un riepilogo. Non vengono cercate informazioni sui colleghi e, quando possibile, il riepilogo arriva la mattina stessa della riunione.

Se non c’è nulla di utile da segnalare, non viene creata un’attività. Le riunioni personali e quelle rifiutate non ne generano. Se una riunione viene spostata, mantiene la stessa attività al nuovo orario. Un’attività scartata non ricompare e quella di una riunione annullata si chiude automaticamente.

Se un aggiornamento modifica il contenuto di un riepilogo, i riepiloghi aperti delle riunioni future vengono riscritti una volta nella nuova versione. Mantengono titolo, fonti e posizione nell’elenco. Quelli che hai modificato, posticipato o chiuso restano invariati, così come quelli delle riunioni che iniziano tra pochi minuti.

I dettagli della riunione mostrano la relativa attività sotto **Attività**; puoi aprirla con un tocco dalla chat della riunione.
