---
title: Calendario
area: calendar
summary: La settimana che ti aspetta, tutto in un unico posto: riunioni, attività in scadenza, attività posticipate e promesse.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: f5880a11037237d0
---
## Cosa mostra

I tuoi giorni da oggi in poi, con:

- le riunioni dei calendari che hai collegato,
- le attività in scadenza quel giorno e quelle posticipate, nel giorno in cui tornano,
- i promemoria sulle attività che hai passato ad altri,
- le promesse con una data,
- [viaggi ed eventi](calendar.md#trips-and-events) dalle prenotazioni e dai biglietti che ricevi via email.

Una riunione presente su due calendari compare una sola volta. Un calendario condiviso con te mostra gli eventi di chi l’ha condiviso in tono attenuato, con il suo nome; non genera mai un’attività. Gli eventi di tutto il giorno e quelli di più giorni sono mostrati come eventi di tutto il giorno in ciascun giorno interessato. In Agenda, un viaggio compare per primo in ognuno dei suoi giorni; in Settimana e Mese appare come un’unica barra che li attraversa, per esempio «Viaggio a Lisbona».

Un piano concordato insieme è una sola promessa, contrassegnata da «Con» e dal nome dell’altra persona. Una promessa relativa a una riunione di quel giorno con la stessa persona compare nella riga della riunione.

**In ritardo** viene prima. Se una riunione ha un’attività ancora aperta, la riga lo indica: **Preparazione pronta**, **In preparazione** mentre The Machine ci lavora, oppure **Attività**. Un’attività che risulta completata (hai già risposto oppure l’esecuzione l’ha trovata completata) non compare come **Scadenza**.

## Agenda, settimana o mese

- **Agenda** mostra un elenco di ogni giorno. Scorri verso il basso per i giorni successivi o verso l’alto (oppure tocca **Mostra giorni precedenti**) per quelli precedenti. Torna indietro fino a una settimana prima che tu collegassi il calendario e mostra in alto una riga con il primo giorno. Quando è disponibile la [cronologia](history.md), torna indietro di circa un anno.
- **Settimana** mostra una griglia da lunedì a domenica. Sul telefono mostra tre giorni.
- **Mese** mostra il mese intero. Sul computer mostra fino a tre elementi al giorno; sul telefono mostra dei punti. Tocca un giorno per vedere l’elenco dei suoi eventi.

**Oggi**, ‹ e › in alto ti permettono di spostarti tra le settimane o i mesi. La vista che scegli viene ricordata su quel dispositivo.

Nella griglia settimanale, gli eventi che si svolgono nello stesso orario sono affiancati e restano leggibili. Gli altri sono indicati con **+N**. Toccandolo, si apre quel giorno in Agenda.

## Aprire un elemento

Fai clic su una riga per aprire la chat dell’attività, la promessa, il viaggio o l’evento, oppure la riunione. Se non puoi modificare una riunione da qui, per esempio perché appartiene a un’altra persona o ha degli invitati, ne vedrai i dettagli: quando e dove si svolge e chi partecipa. Le persone che il tuo Graph conosce, le organizzazioni e i progetti a cui è associata la riunione sono link alle rispettive pagine. Se l’invito non riporta il nome di una persona, viene mostrato il nome con cui il tuo Graph la conosce, se disponibile, oppure il suo indirizzo.

Se una riunione ha un’attività, la riga apre la riunione e la relativa etichetta (**Attività**, **Preparazione pronta**) apre l’attività. Sul telefono, apri la riunione e tocca l’attività sotto **Attività**.

Nel menu **⋮** in alto a destra, **Apri in Google Calendar** (o **Apri in Outlook**) apre la riunione nel relativo servizio. La visualizzazione non apporta modifiche.

Una sala riunioni prenotata per una riunione compare sotto il luogo, mai come persona o nel tuo Graph.

Il link a una riunione mostra il nome del servizio, per esempio Zoom, Google Meet o Teams, oppure **Videochiamata**. Apri la riunione per partecipare.

I file allegati a un invito di Google Calendar compaiono sotto **File**. Ognuno è un link al file originale. La tua Machine conserva solo il titolo e il link, mai il file.

## Viaggi ed eventi

Quando ricevi via email una prenotazione di volo, hotel, casa vacanze, treno, autobus, traghetto, auto a noleggio, taxi o parcheggio in aeroporto, la tua Machine la aggiunge a un viaggio. Le prenotazioni dello stesso viaggio vengono raccolte in un unico elemento, da qualsiasi casella email: il treno per l’aeroporto, i voli, l’auto, il soggiorno e il viaggio di ritorno. Le prenotazioni vengono raggruppate quando le date si sovrappongono o quando una inizia alla fine dell’altra.

Il viaggio appare come un’unica barra che attraversa i suoi giorni. Aprilo per vedere le prenotazioni in ordine cronologico, con orari, indirizzo, codice di prenotazione e posto.

I biglietti per un concerto, una partita, un festival o una conferenza creano un evento, uno per ciascun evento, con il luogo, il codice di prenotazione, il posto e il numero di biglietti. Un secondo ordine per lo stesso evento viene aggiunto allo stesso elemento. Un evento prenotato con la tua casella di lavoro è di lavoro, altrimenti è personale. I biglietti per un evento che si svolge durante un viaggio vengono aggiunti al viaggio.

Se un viaggio è ancora da fare, la tua Machine ti segnala cosa manca, per esempio **Nessun alloggio prenotato per 2 notti** oppure nessuna prenotazione dall’aeroporto al tuo hotel. Queste righe sono attenuate e contrassegnate con **Nessuna prenotazione**. Se un viaggio non prevede soggiorni, non mostra informazioni sulle notti.

- Ogni riga indica da chi proviene la prenotazione, per esempio **Da Example Tickets**, e apre l’email corrispondente.
- Se dall’email è stata creata un’attività, per esempio per pagare i biglietti, **Apri l’attività** la mostra.
- Se una prenotazione cambia, la sua riga viene aggiornata; se viene annullata, la riga scompare. Quando tutte le prenotazioni sono annullate, scompare anche il viaggio o l’evento.
- Le prenotazioni di altre persone, come il volo di un collega inoltrato a te, non vengono aggiunte ai tuoi viaggi.

La maggior parte delle conferme contiene i dettagli in un formato che la tua Machine può leggere senza IA. Per le conferme che non lo usano, per esempio un’email inoltrata o una prenotazione su un piccolo sito, il tuo [modello](model.md) legge l’email in background, poche alla volta, e mette in pausa quando ti avvicini al limite di utilizzo. Le email di prenotazione dell’anno coperto dalla [cronologia](history.md) vengono lette in background quando la cronologia è disponibile.

## Note e trascrizione della riunione

I dettagli di una riunione hanno due parti. **Note** è il riepilogo, con decisioni e attività da svolgere. **Trascrizione** riporta parola per parola ciò che è stato detto. All’inizio è chiusa e ne viene mostrata la durata; tocca **Mostra** per aprirla.

Se non si caricano, la riunione riprova automaticamente per circa mezzo minuto. Poi tocca **Riprova**.

Puoi aggiungere note e trascrizione separatamente con **Aggiungi note** o **Aggiungi trascrizione**, caricare un file Markdown o di testo con **Carica file**, oppure usare **Modifica** e **Rimuovi** (tocca due volte). I contenuti aggiunti a una parte restano lì. In una riunione che puoi modificare, **Note** sotto al modulo le apre.

Se hai collegato [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), le note del servizio compaiono in Note e la trascrizione in Trascrizione, con l’etichetta **Da Zoom**, **Da Google Meet**, **Da Teams**, **Da Granola**, **Da Fireflies** o **Da Notion**. Non sostituiscono mai ciò che hai aggiunto: se sono presenti entrambi, li vedrai entrambi.

Le note possono arrivare anche dall’evento nel calendario della riunione, essere aggiunte dopo il suo inizio oppure arrivare via email da Zoom o Gemini. Al termine della riunione, The Machine crea attività a partire dalle note solo quando indicano chiaramente i prossimi passi. Se le stesse note arrivano da due fonti, viene creata una sola attività, con la riunione come fonte: «Fonte: note di» seguito dalla riunione.

Anche le promesse fatte per te durante una riunione contano, comprese quelle contenute in note inoltrate da un collega. Vengono verificate in particolare due situazioni: qualcuno con cui non hai mai avuto a che fare dice che hai accettato un lavoro gratuito, un prezzo più basso o un pagamento; oppure qualcuno chiede di inviare qualcosa a un indirizzo che non hai mai usato.

Quando arrivano le note o la trascrizione di una riunione, The Machine scrive automaticamente le proprie note, contrassegnate con **The Machine, con contesto**. Compaiono accanto alle tue e a quelle dell’app, senza sostituirle.

Le note contengono un breve riepilogo, le decisioni e le attività con i rispettivi responsabili, nella lingua della riunione, oltre a una o due sezioni adatte al tipo di riunione, come le obiezioni durante una chiamata di vendita. Per identificare correttamente nomi e ruoli, The Machine legge la trascrizione (o le note dell’app, se non c’è una trascrizione), chi è stato invitato secondo il tuo Graph, le riunioni precedenti con queste persone e le promesse ancora aperte.

I nomi fraintesi nella trascrizione vengono riportati come compaiono nel tuo Graph. Se non è sicura, lo dice: «Dentrion (probabilmente Deltrian)». Gli interlocutori non identificati ricevono un nome solo quando la loro identità è chiara. Il ruolo o l’organizzazione di una persona, se menzionati durante la riunione, compaiono sotto **Persone** e vengono aggiunti al tuo Graph.

**Verificato rispetto alla presentazione** elenca numeri, nomi o fatti citati durante la riunione che non corrispondono a un file condiviso. Vengono controllati i file inviati via email agli invitati in prossimità della riunione e i tuoi documenti pertinenti in [Docs](docs.md), [Notion](notion.md) o [Obsidian](obsidian.md). Sono indicati i file verificati.

La verifica viene eseguita una volta per riunione, con il modello in background più economico, entro i limiti di utilizzo. Mentre scrive, la riunione mostra **Sto scrivendo le note…**. Se non riesce a completare l’operazione, compare **Riprova**.

Puoi anche chiedere a The Machine di aggiungere note o trascrizioni. Chiedilo in un’attività, per esempio: «aggiungi questa trascrizione alla riunione del consiglio di oggi». Una trascrizione viene aggiunta in Trascrizione, un riepilogo in Note. Nel Calendario, una riunione con note o trascrizione mostra **Note** o **Trascrizione**.

The Machine legge entrambe per trovare le attività successive alla riunione. Sono di lavoro o personali come la riunione e vengono condivise con il tuo team solo se lo è anche la riunione.

Puoi aprire i dettagli di una riunione ovunque la trovi: nella cronologia, nei risultati di una ricerca nei messaggi o come fonte di un’attività. **Invito originale**, nel menu **⋮** in alto a destra, mostra l’invito così come è arrivato. Sul telefono si apre in una schermata dedicata: tocca **Indietro** in alto a sinistra o usa il pulsante Indietro del telefono per tornare alla schermata precedente.

## Aggiungere o modificare un evento

Da qui puoi modificare il tuo calendario Google. Outlook e gli altri calendari sono di sola visualizzazione. **Nuovo evento** ne aggiunge uno (sul telefono si trova sotto **+** nella barra in alto): scegli il calendario, un titolo e un orario. Fai clic su un evento senza invitati in quel calendario per modificarlo oppure per **Elimina** (tocca due volte).

Mentre digiti, **Dove** suggerisce i luoghi che hai usato in precedenza e le tue organizzazioni, poi gli indirizzi di [OpenStreetMap](https://www.openstreetmap.org), una mappa gratuita. Per cercarli vengono inviate solo le parole che digiti. Scegli un suggerimento o lascia il testo che hai scritto.

Con una Machine self-hosted puoi anche scegliere il tuo servizio Photon per cercare indirizzi oppure disattivare la ricerca: `place_search` in `config.json`.

**Invita** aggiunge persone dal tuo Graph o qualsiasi indirizzo email. Questa opzione è disponibile solo nel tuo calendario. Gli invitati sono elencati sopra il pulsante, che indica anche quanti sono: **Aggiungi e invita 2**. Google invia gli inviti quando tocchi il pulsante, non prima. Se non ci sono invitati, nessuno riceve un invito o un aggiornamento.

Un’attività può suggerire una modifica, per esempio aggiungere un ritiro. Vedrai esattamente cosa cambierà. La modifica viene applicata solo se tocchi **Aggiungi**, **Salva** o **Elimina**.

Non vedi ancora riunioni? Se non hai collegato un calendario, **Collega il tuo calendario** apre Connessioni: collega [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) o [un altro calendario](other-calendars.md).

## Conflitti con il tuo altro calendario

Quando una riunione di lavoro si sovrappone a un evento del tuo calendario personale, o viceversa, The Machine crea un’attività relativa all’evento più recente. Può preparare una breve nota per spostarlo oppure proporti di rifiutarlo. Non viene inviato nulla finché non approvi.

Se un evento si sovrappone a più elementi, viene creata una sola attività relativa a quell’evento. Se si verifica una nuova sovrapposizione mentre l’attività è aperta, viene aggiunta alla stessa attività. Una volta completata o scartata, l’attività ricompare solo se in seguito viene creata o modificata una riunione.

Gli eventi di tutto il giorno, quelli con stato libero e quelli provvisori non vengono considerati. Ogni conflitto viene segnalato una sola volta. Non vengono considerati nemmeno il luogo di lavoro, il tempo dedicato alla concentrazione e lo stato Fuori sede di Google. Lo stesso vale per un blocco creato da te che contiene altre riunioni, come una giornata in ufficio: possono entrare in conflitto solo le riunioni al suo interno. Un blocco senza altre persone e senza riunioni, come un volo, può invece entrare in conflitto con un evento a cui partecipano altre persone.

Un’attività di lavoro segnala solo la presenza di un conflitto, così il tuo team non vede mai l’evento personale. Solo tu puoi vedere con cosa entra in conflitto: i primi due elementi e il numero degli altri. Un’attività su cui non hai fatto nulla si chiude automaticamente se il conflitto riguarda un’altra attività o se si scopre che non c’era un conflitto.

## Prepararsi alle riunioni

Prima di una riunione con persone esterne alla tua azienda, The Machine crea un’attività: **Preparati per** la riunione. È un breve riepilogo:

- **Chi:** chi sono, secondo il tuo Graph, e alcune informazioni sul loro percorso, se disponibili.
- **Organizzazione:** di cosa si occupa la loro azienda, per chi e a quale prezzo, se è rilevante per la riunione.
- **Finora:** di cosa avete parlato, cosa avete chiesto e proposto e a che punto siete. Dopo la riunione, quei messaggi diventano fonti dell’attività.
- **Concordato in precedenza:**, **Modificato da allora:** e **Ancora aperto:** cosa è emerso dalle riunioni precedenti con le stesse persone. Ogni riga indica la riunione o il messaggio da cui proviene.
- **Promesse aperte:** cosa tu o le altre persone dovete ancora fare, in base alle promesse sulla tua Machine.
- **Domande aperte:** cosa non ha ancora ricevuto risposta.
- **Da decidere o portare:** cosa definire o portare con te e cosa probabilmente sarà importante per le altre persone.

L’attività arriva la mattina di un giorno lavorativo: il giorno stesso se la riunione è nel pomeriggio, altrimenti il giorno lavorativo precedente. È da leggere: quando l’hai letta, tocca **Fatto**. Le promesse o le domande che richiedono un’azione hanno una propria attività.

Puoi chiedere informazioni sulla riunione nella sua chat o aggiungere quello che sai. The Machine risponde o integra la tua nota nel riepilogo, per esempio in **Da decidere o portare**, e impara da ciò che aggiungi. Dal riepilogo non viene inviato nulla.

**Esercitati con questa riunione** è una versione preliminare, disattivata finché non la attivi con `meeting_practice` nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Quando è attiva, se un riepilogo di lavoro contiene informazioni precedenti e qualcosa da definire, scegli **Esercitati con questa riunione**. Se vuoi, aggiungi un obiettivo. Digita o usa il microfono, controlla il testo e tocca **Rispondi**. Una simulazione ti pone fino a tre domande basate sul riepilogo e sulle tue risposte. Non sa cosa pensa nessuno. Se è disponibile una voce locale, dopo aver usato il microfono può leggere le domande ad alta voce.

Quando [Conversazione dal vivo](talk-live.md) è configurato, scegli **Esercitati a voce** per fare le prove a voce. La parte simulata parla per prima e reagisce a quello che dici, per un massimo di 10 minuti. Le sue battute sono contrassegnate come **Simulazione**. Ciò che dici non viene salvato nella chat dell’attività.

Dopo una risposta, scegli **Ricevi feedback** per scoprire un’occasione mancata e ricevere una risposta migliore, se il riepilogo contiene informazioni sufficienti. Le prove usano le impostazioni del modello e dell’input vocale. Non possono approvare nulla, inviare messaggi, fare promesse o insegnare a The Machine. Chiudi per scartare la prova. Per le modifiche che vuoi conservare, usa la chat normale.

Vengono considerate le riunioni precedenti a cui ha partecipato la stessa persona esterna, anche se avevano un altro titolo o se ha usato un altro indirizzo. The Machine legge le note disponibili sulla tua Machine: le tue, quelle dell’app per le riunioni o quelle che ti sono state inviate via email; in mancanza di queste, legge la trascrizione o le note dell’evento nel calendario. Le informazioni più recenti hanno più peso e un punto già risolto in seguito non viene mostrato come ancora aperto.

Vengono considerate anche le note e i messaggi di [Storico](history.md), così il riepilogo può includere riunioni precedenti al tuo inizio.

Un riepilogo di lavoro non legge note personali né informazioni dalla Machine di altre persone. Il testo resta privato: non viene incluso in un passaggio e non può essere inviato per la revisione. Se non ci sono note, queste sezioni non compaiono.

Il riepilogo usa le informazioni già presenti sulla tua Machine. Per una prima riunione con una persona di un’azienda, legge anche la pagina iniziale del sito dell’azienda.

Fa anche una breve ricerca sul web usando il nome della persona e dell’azienda. Usa il provider di ricerca configurato in OpenClaw oppure, in mancanza, il tuo account ChatGPT o Claude, consumando una piccola parte del relativo piano. Se usi una chiave API di OpenAI o un altro modello e non hai configurato un provider, non viene fatta alcuna ricerca. Per disattivare solo la ricerca tramite account, imposta `meeting_prep_signin_search` su `false` in `config.json`.

La ricerca usa solo il nome pubblico della persona, il nome dell’azienda e il sito web, mai i tuoi messaggi. I risultati includono un link e vengono riutilizzati per 30 giorni. Con ChatGPT, il modello indica la fonte senza verificarla: apri il link prima di fare affidamento sulle informazioni. Nella chat dell’attività compare **Ha cercato sul web**.

Così, anche una prima riunione che hai accettato può avere un riepilogo prima ancora che tu abbia scambiato una parola con l’altra persona: di cosa si occupa l’azienda, cosa significa per te e, se disponibile, chi è la persona. Se hai solo un nome, vengono conservate le informazioni trovate dalla ricerca solo quando rimandano a una sola persona. Se **Cerca i contatti di lavoro** è disattivato (Impostazioni, Sicurezza), non viene cercato nulla.

Una riunione ricorrente genera un riepilogo solo se dall’ultima volta è successo qualcosa: un messaggio, delle note o una promessa. Il riepilogo indica le novità, non ripete quello precedente. Arriva dopo la riunione precedente, per un massimo di due riunioni ricorrenti al giorno.

Una riunione con il solo team genera un riepilogo solo se le note precedenti della stessa serie (o con lo stesso titolo, se riguardano una riunione della serie) indicano qualcosa che ti riguarda: un’attività ancora da fare, una domanda per te, una decisione da prendere o una promessa che hai fatto. Le attività che spettano solo ai colleghi non generano un riepilogo. The Machine non cerca informazioni sui tuoi colleghi e, quando possibile, il riepilogo arriva la mattina stessa della riunione.

Se non c’è nulla di utile da dire, non viene creata un’attività. Le riunioni personali o rifiutate non ne generano. Se una riunione viene spostata, la sua attività resta la stessa e mostra il nuovo orario. Un’attività scartata non ricompare e quella di una riunione annullata si chiude automaticamente.

Se un aggiornamento modifica le informazioni del riepilogo, quelli delle riunioni ancora da svolgere vengono riscritti una sola volta con i nuovi dettagli. Titolo, fonti e posizione nell’elenco restano invariati. Un riepilogo che hai modificato, posticipato o chiuso non cambia; lo stesso vale per una riunione che inizia tra pochi minuti.

I dettagli della riunione mostrano la relativa attività sotto **Attività**, a un tocco dalla chat.
