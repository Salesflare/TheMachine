---
title: Calendario
area: calendar
summary: La settimana che ti aspetta, in un unico posto: riunioni, attività in scadenza, attività posticipate e promesse.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: fb0b3b6b5cf171be
---
## Cosa mostra

I tuoi giorni a partire da oggi, con:

- le riunioni dei calendari che hai collegato,
- le attività in scadenza quel giorno e quelle posticipate nel giorno in cui tornano,
- i controlli sulle attività che hai passato ad altri,
- le promesse con una data,
- [viaggi ed eventi](calendar.md#trips-and-events) ricavati dalle email di prenotazioni e biglietti.

Una riunione presente in due calendari viene mostrata una sola volta. Un calendario che qualcuno ha condiviso con te mostra gli eventi di quella persona in tono attenuato, con il suo nome, e non genera mai un’attività. Gli eventi di un’intera giornata e quelli che durano più giorni sono mostrati come eventi di un’intera giornata, in ogni giorno interessato. In Agenda, un viaggio appare per primo in ciascuno dei suoi giorni; in Settimana e Mese appare come un’unica fascia su tutti i giorni, per esempio «Viaggio a Lisbona».

Un piano concordato insieme è un’unica promessa, contrassegnata da «Con» e dal nome dell’altra persona. Se riguarda una riunione con quella stessa persona, quel giorno, appare nella riga della riunione.

**In ritardo** appare per primo. Se una riunione ha un’attività aperta, viene indicata come **Preparazione pronta**, **In preparazione** oppure **Attività**. Un’attività che sembra completata, perché hai già risposto o perché l’esecuzione l’ha contrassegnata come completata, non appare come **Scadenza**.

## Agenda, settimana o mese

- **Agenda** mostra ogni giorno. Scorri verso il basso per i giorni successivi oppure verso l’alto, o tocca **Mostra giorni precedenti**, per vedere quelli precedenti. Arriva fino a una settimana prima che tu collegassi il calendario e una riga in alto indica da quale giorno inizia. Una volta caricata la [cronologia](history.md), arriva a circa un anno fa.
- **Settimana** mostra una griglia dal lunedì alla domenica. Sul telefono mostra tre giorni.
- **Mese** mostra il mese intero. Su un computer mostra fino a tre elementi al giorno; sul telefono mostra dei punti e, toccandone uno, elenca gli elementi di quel giorno.

**Oggi**, ‹ e › in alto ti permettono di spostarti tra le settimane o i mesi. La visualizzazione scelta viene ricordata su quel dispositivo.

Nella griglia settimanale, gli eventi che si svolgono allo stesso orario sono affiancati e restano leggibili. Gli altri sono raccolti sotto **+N**: toccandolo, si apre quel giorno nell’agenda.

## Aprire un elemento

Seleziona una riga per aprire la chat dell’attività, la promessa, il viaggio o l’evento, oppure la riunione. Se non puoi modificare una riunione da qui, per esempio perché è di un’altra persona o ha degli invitati, ne puoi vedere i dettagli: quando, dove e chi partecipa. Le persone che il tuo Graph conosce, così come le organizzazioni e i progetti a cui è associata la riunione, rimandano alle rispettive pagine. Se nell’invito non è indicato il nome di una persona, viene mostrato quello che il tuo Graph le ha assegnato, oppure il suo indirizzo.

**Apri in Google Calendar** (o **Apri in Outlook**) nel menu **⋮** in alto a destra apre l’evento nel relativo calendario. Consultarlo non modifica nulla.

La sala prenotata per una riunione appare sotto «Dove», mai come persona o nel tuo Graph.

Il link a una riunione viene mostrato con il nome del servizio, per esempio Zoom, Google Meet o Teams, oppure come **Videochiamata**. Apri la riunione per partecipare.

I file allegati a un invito di Google Calendar appaiono sotto **File** e ognuno rimanda al file originale. La tua Machine conserva solo il titolo e il link, mai il file.

## Viaggi ed eventi

Quando ricevi un’email di prenotazione per un volo, un hotel, una casa vacanze, un treno, un autobus, un traghetto, un’auto a noleggio, un taxi o un parcheggio in aeroporto, la tua Machine la aggiunge a un viaggio. Le prenotazioni dello stesso viaggio vengono raccolte in un unico viaggio, da una qualsiasi delle tue caselle email: il treno per l’aeroporto, i voli, l’auto, il soggiorno e il viaggio di ritorno. Le prenotazioni vengono raggruppate se i loro giorni si sovrappongono o se una termina dove inizia l’altra.

Il viaggio appare come un’unica fascia su tutti i suoi giorni. Aprilo per vedere ogni prenotazione in ordine cronologico, con orari, indirizzo, codice di prenotazione e posto.

I biglietti per un concerto, una partita, un festival o una conferenza creano un evento, uno per ciascun evento, con il luogo, il codice di prenotazione, il posto e il numero di biglietti. Un secondo ordine per lo stesso evento viene aggiunto a quello esistente. Un biglietto prenotato dalla tua casella di lavoro è contrassegnato come Lavoro, altrimenti come Personale. I biglietti per un evento che si svolge durante un viaggio vengono aggiunti al viaggio.

Se un viaggio è ancora da fare, la tua Machine segnala ciò che manca, per esempio **Nessun alloggio prenotato per 2 notti** o l’assenza di una prenotazione dall’aeroporto all’hotel. Queste righe sono in tono attenuato e contrassegnate come **Nessuna prenotazione**. Se per un viaggio non è stato prenotato alcun alloggio, non viene indicato nulla sulle notti.

- Ogni riga indica da chi proviene la prenotazione, per esempio **Da Example Tickets**, e apre l’email corrispondente.
- Se dall’email è stata creata un’attività, per esempio per pagare i biglietti, **Apri l’attività** la mostra.
- Se una prenotazione cambia, la relativa riga viene aggiornata; se viene annullata, la riga scompare. Quando tutte le prenotazioni sono annullate, scompare anche il viaggio o l’evento.
- Una prenotazione per un’altra persona, per esempio il volo di un collega inoltrato a te, non viene aggiunta ai tuoi viaggi.

La maggior parte delle email di conferma contiene i dettagli in un formato che la tua Machine può leggere senza IA. Se il formato non è supportato, per esempio perché si tratta di un’email inoltrata o di un piccolo sito di prenotazioni, il tuo [modello](model.md) legge l’email in background, poche alla volta, e aspetta se ti stai avvicinando al limite di utilizzo. Una volta caricata la [cronologia](history.md), in background vengono lette anche le email di prenotazione dell’anno coperto dalla cronologia conservata dalla tua Machine.

## Note e trascrizione della riunione

I dettagli di una riunione hanno due parti. **Note** è il riepilogo, con decisioni e azioni da svolgere. **Trascrizione** riporta parola per parola ciò che è stato detto. All’inizio è chiusa e ne viene mostrata la durata; **Mostra** la apre.

Se non vengono caricate, la riunione riprova automaticamente per circa mezzo minuto. Dopo, tocca **Riprova**.

Per ciascuna sezione puoi usare **Aggiungi note** o **Aggiungi trascrizione**, **Carica file** per un file Markdown o di testo, **Modifica** e **Rimuovi** (tocca due volte). Il contenuto aggiunto a una sezione resta lì. In una riunione che puoi modificare, **Note** sotto il modulo permette di aprirle.

Se hai collegato [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md) o [Notion](notion.md), le note del servizio appaiono in Note e la trascrizione in Trascrizione, contrassegnate rispettivamente come **Da Zoom**, **Da Google Meet**, **Da Teams**, **Da Granola** o **Da Notion**. Non sostituiscono mai ciò che hai aggiunto tu: se sono presenti entrambe, vengono mostrate entrambe.

Le note possono anche essere aggiunte all’evento della riunione nel calendario dopo il suo inizio, oppure arrivare via email da Zoom o Gemini. Dopo la riunione, The Machine crea attività dalle note solo per i passaggi successivi chiaramente indicati. Se le stesse note arrivano in due modi, viene creata un’unica attività, con la riunione come fonte: «Fonte: note della» riunione.

Se una riunione ha una trascrizione ma non delle note, appare **Genera note**. The Machine le ricava dalla trascrizione: un breve riepilogo, le decisioni e le azioni da svolgere con l’indicazione di chi se ne occupa, nella lingua della riunione.

Appare **Sto scrivendo le note…** e l’elaborazione continua anche se chiudi la riunione. Per una riunione lunga possono volerci alcuni minuti e viene usato il tuo modello. Le note sono contrassegnate come **Scritto da The Machine** e non sostituiscono mai quelle che hai aggiunto tu.

Puoi anche chiedere alla tua Machine di aggiungerle. Per esempio, chiedi in un’attività: «Aggiungi questa trascrizione alla riunione di oggi sul piano». La trascrizione viene aggiunta in Trascrizione, il riepilogo in Note. Nel Calendario, una riunione che contiene note o trascrizione mostra **Note** o **Trascrizione**.

La tua Machine legge entrambe per individuare le attività successive alla riunione. Sono contrassegnate come Lavoro o Personale, come la riunione, e vengono condivise con il tuo team solo se la riunione è di lavoro.

La riunione si apre con questi dettagli ovunque tu la trovi: nella cronologia, nei risultati di una ricerca nei messaggi o come fonte di un’attività. **Invito originale** nel menu **⋮** in alto a destra mostra l’invito così come è stato ricevuto. Sul telefono si apre in una schermata dedicata: tocca **Indietro** in alto a sinistra o il pulsante Indietro del telefono per tornare alla schermata precedente.

## Aggiungere o modificare un evento

Puoi modificare da qui il tuo calendario Google. Outlook e gli altri calendari sono di sola lettura. **Nuovo evento** ne aggiunge uno (sul telefono, è disponibile sotto **+** nella barra in alto): scegli il calendario, il titolo e l’orario. Seleziona un evento senza invitati in quel calendario per modificarlo oppure **Elimina** per cancellarlo (tocca due volte).

**Dove** suggerisce dei luoghi mentre scrivi: prima quelli che hai già usato e le tue organizzazioni, poi gli indirizzi di [OpenStreetMap](https://www.openstreetmap.org), una mappa gratuita. Per cercarli vengono inviate solo le parole che digiti. Seleziona un suggerimento oppure lascia il testo che hai inserito.

**Invita** aggiunge persone dal tuo Graph o qualsiasi indirizzo email. È disponibile solo sul tuo calendario. Sopra il pulsante sono elencate le persone invitate e sul pulsante appare il loro numero: **Aggiungi e invita 2**. Google invia gli inviti quando tocchi il pulsante, non prima. Se non ci sono invitati, nessuno riceve un invito o un aggiornamento.

Anche un’attività può proporre una modifica, per esempio aggiungere un ritiro. Mostra esattamente cosa cambierà e la modifica viene effettuata solo se selezioni **Aggiungi**, **Salva** o **Elimina**.

Non hai ancora riunioni? Se non hai collegato un calendario, **Collega il tuo calendario** apre Connessioni: collega [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) o [un altro calendario](other-calendars.md).

## Conflitti con l’altro calendario

Quando una riunione di lavoro si sovrappone a qualcosa nel tuo calendario personale, o viceversa, The Machine crea un’attività per l’evento più recente. Può preparare una breve nota per spostarlo oppure proporti di rifiutare l’invito. Non viene inviato nulla finché non lo approvi.

Se un evento si sovrappone a più impegni, viene creata un’unica attività per quell’evento. Se la sovrapposizione riguarda altri impegni mentre l’attività è ancora aperta, vengono aggiunti anche quelli. Quando l’attività è completata o scartata, viene creata di nuovo solo se una riunione viene creata o modificata in seguito.

Gli eventi di un’intera giornata, gli eventi in cui risulti disponibile e quelli provvisori non vengono considerati. Ogni conflitto viene segnalato una sola volta. Non vengono considerati nemmeno il luogo di lavoro, il tempo di concentrazione e l’assenza dall’ufficio impostati in Google. Lo stesso vale per un blocco creato da te che contiene altre riunioni, come una giornata in ufficio: possono generare conflitti solo le riunioni al suo interno. Un blocco senza altre persone né riunioni, come un volo, può comunque entrare in conflitto con un evento a cui partecipano altre persone.

Un’attività di lavoro indica solo che c’è un conflitto, quindi il tuo team non vede mai l’evento personale. Solo tu puoi vedere con cosa si sovrappone: vengono mostrati i primi due impegni e poi il numero degli altri. Un’attività su cui non hai fatto nulla si chiude automaticamente se il conflitto riguarda un altro impegno già rappresentato da un’attività o se in realtà non c’era alcun conflitto.

## Preparazione per le riunioni

Prima di una riunione con persone esterne alla tua azienda, The Machine crea un’attività: **Preparazione per** la riunione. È un breve riepilogo:

- **Chi:** chi sono, in base al tuo Graph, con informazioni sul loro percorso quando disponibili.
- **Organizzazione:** di cosa si occupa la loro azienda, a chi si rivolge e a quale prezzo, se è utile per la riunione.
- **Finora:** di cosa avete parlato, cosa avete chiesto e proposto e a che punto siete. Dopo la riunione, questi messaggi diventano fonti dell’attività.
- **Concordato in precedenza:**, **Modificato da allora:** e **Ancora aperto:** cosa è emerso dalle riunioni precedenti con le stesse persone. Ogni riga indica la riunione o il messaggio da cui proviene.
- **Promesse aperte:** cosa resta da fare a te o agli altri, in base alle promesse sulla tua Machine.
- **Domande aperte:** ciò a cui non è ancora stata data una risposta.
- **Da decidere o portare:** cosa resta da decidere o portare e a cosa probabilmente daranno importanza.

L’attività arriva la mattina di un giorno lavorativo: il giorno stesso se la riunione è nel pomeriggio, altrimenti il giorno lavorativo precedente. Serve solo per consultarla e viene contrassegnata come **Fatto** dopo che l’hai letta. Se contiene una promessa o una domanda che richiede un’azione, questa ha una sua attività.

Chiedi informazioni sulla riunione nella relativa chat oppure aggiungi ciò che sai. The Machine risponde o integra la tua nota nel riepilogo, per esempio in **Da decidere o portare**, e ne tiene conto. Dal riepilogo non viene inviato nulla.

Le riunioni precedenti vengono considerate quando hanno in comune qualcuno esterno, indipendentemente dal titolo o dall’indirizzo usato. La tua Machine legge le note che conserva: le tue, quelle dell’app per le riunioni o quelle che ti ha inviato via email; se non ci sono, legge la trascrizione o le note nell’evento del calendario. Le note più recenti hanno più peso e un punto risolto in seguito non viene mostrato come ancora aperto.

Vengono considerate anche le note e i messaggi della [Storico](history.md), così il riepilogo può includere le riunioni precedenti al tuo arrivo.

Un riepilogo di lavoro non legge le note personali né quelle conservate sulla Machine di un’altra persona. Il testo resta a tua disposizione: non viene incluso in un passaggio e non può essere inviato per una revisione. Se non ci sono note, queste sezioni non vengono mostrate.

La tua Machine usa le informazioni già presenti sulla tua Machine. Per una prima riunione con qualcuno che lavora per un’azienda, consulta anche la home page del sito dell’azienda.

Inoltre, cerca brevemente sul web il nome della persona e dell’azienda. Usa il provider di ricerca che hai configurato in OpenClaw oppure, in sua assenza, il tuo accesso a ChatGPT o Claude, che utilizza una piccola parte del relativo piano. Se non hai un provider e usi una chiave API di OpenAI o un altro modello, non viene effettuata alcuna ricerca. Per disattivare solo la ricerca tramite accesso, imposta `meeting_prep_signin_search` su `false` in `config.json`.

Nella ricerca vengono inviati solo il nome pubblico, il nome dell’azienda e il sito web, mai i tuoi messaggi. I risultati includono un link e vengono riutilizzati per 30 giorni. Con ChatGPT, è il modello a indicare il link e nessuno lo verifica: aprilo prima di fidarti delle informazioni. Nella chat dell’attività appare **Ha cercato sul web**.

Così, una riunione a cui hai appena accettato di partecipare può avere un riepilogo prima ancora che tu abbia parlato con l’altra persona: di cosa si occupa l’azienda, cosa significa per te e, se disponibile, chi è la persona. Se hai solo il nome, vengono conservate le informazioni trovate dalla ricerca solo quando indicano una sola persona. Se **Cerca i contatti di lavoro** è disattivato (Impostazioni, Sicurezza), non vengono cercate né recuperate informazioni.

Una riunione ricorrente riceve un riepilogo solo se c’è qualcosa di nuovo dall’ultima volta: un messaggio, delle note o una promessa. Il riepilogo indica cosa è cambiato, non ripete quello precedente. Arriva dopo la fine della riunione precedente, per un massimo di due riunioni ricorrenti al giorno.

Una riunione con solo persone del tuo team riceve un riepilogo solo se le note precedenti della stessa serie, o con lo stesso titolo e con almeno una persona in comune, contengono un punto che ti riguarda: un’azione ancora da svolgere, una domanda rivolta a te, una decisione da prendere o una promessa che hai fatto. Le azioni assegnate solo ai colleghi non sono sufficienti. La tua Machine non cerca informazioni sui colleghi e, quando possibile, il riepilogo arriva la mattina della riunione.

Se non c’è nulla di utile da indicare, non viene creata alcuna attività. Le riunioni personali o rifiutate non ne ricevono. Se una riunione viene spostata, la sua attività resta la stessa e viene aggiornata al nuovo orario. Un’attività scartata non ricompare e quella relativa a una riunione annullata si chiude automaticamente.

Se un aggiornamento modifica il contenuto di un riepilogo, quelli delle riunioni future ancora aperti vengono riscritti una sola volta nella nuova versione. Titolo, fonti e posizione nell’elenco non cambiano. Un riepilogo che hai modificato, posticipato o chiuso resta com’è, così come quello di una riunione che inizierà tra pochi minuti.

I dettagli della riunione mostrano la relativa attività sotto **Attività**: basta un tocco per aprirne la chat.
