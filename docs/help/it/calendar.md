---
title: Calendario
area: calendar
summary: La settimana che ti aspetta, in un unico posto: riunioni, attività in scadenza, attività posticipate e promesse.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: a3896a015dc23327
---
## Cosa mostra

I tuoi giorni da oggi in poi, con:

- le riunioni dei calendari che hai collegato,
- le attività in scadenza quel giorno e quelle posticipate, nel giorno in cui tornano,
- gli aggiornamenti sulle attività che hai passato ad altri,
- le promesse con una data,
- [viaggi ed eventi](calendar.md#trips-and-events) dai messaggi di prenotazione e dei biglietti.

Una riunione presente in due calendari compare una sola volta. Un calendario condiviso con te mostra gli eventi di chi lo ha condiviso in tono attenuato, con il suo nome; da questi eventi non vengono mai create attività. Gli eventi di un’intera giornata e quelli di più giorni sono mostrati come eventi di un’intera giornata, in ciascun giorno interessato. In Agenda, un viaggio compare per primo in ognuno dei suoi giorni; in Settimana e Mese, appare come un’unica fascia che copre tutti i giorni, per esempio «Viaggio a Lisbona».

Un piano fatto insieme è una sola promessa, contrassegnata da «Con» e dal nome dell’altra persona. Se una promessa riguarda una riunione di quel giorno con la stessa persona, compare sulla riga della riunione.

**In ritardo** compare per primo. Una riunione con un’attività ancora aperta mostra il relativo stato: **Preparazione pronta**, **In preparazione** o **Attività**. Un’attività che sembra completata, perché hai già risposto o perché l’esecuzione ha rilevato che è stata completata, non viene mostrata come **Scadenza**.

## Agenda, settimana o mese

- **Agenda** mostra un giorno alla volta. Scorri verso il basso per vedere i giorni successivi, oppure verso l’alto (o tocca **Mostra giorni precedenti**) per quelli passati. Puoi tornare indietro fino a una settimana prima di aver collegato il calendario; in alto trovi una riga che indica da quale giorno. Una volta caricata la [cronologia](history.md), puoi tornare indietro di circa un anno.
- **Settimana** mostra una griglia da lunedì a domenica. Sul telefono mostra tre giorni.
- **Mese** mostra l’intero mese. Sul computer mostra fino a tre elementi al giorno; sul telefono mostra dei puntini. Toccali per vedere l’elenco degli elementi di quel giorno.

**Oggi**, ‹ e › in alto ti permettono di spostarti tra le settimane o i mesi. La vista scelta viene ricordata su quel dispositivo.

Nella griglia settimanale, gli eventi che si svolgono nello stesso orario sono affiancati, ma restano leggibili. Gli altri sono indicati con **+N**; toccandolo, si apre quel giorno nell’Agenda.

## Apri un elemento

Fai clic su una riga per aprire la chat dell’attività, la promessa, il viaggio o l’evento, oppure la riunione. Una riunione che non puoi modificare qui, per esempio perché appartiene a un’altra persona o ha invitati, mostra i dettagli: quando, dove e chi. Le persone che il tuo Graph conosce, le organizzazioni e i progetti a cui è associata la riunione sono link alle rispettive pagine. Se l’invito non riporta il nome di una persona, viene mostrato il nome che il tuo Graph le ha assegnato, oppure il suo indirizzo.

**Apri in Google Calendar** (o **Apri in Outlook**) nel menu **⋮** in alto a destra apre l’evento nel relativo servizio. La visualizzazione non apporta modifiche.

Una sala prenotata per una riunione compare sotto «Dove», mai come persona o nel tuo Graph.

Il link a una riunione mostra il servizio corrispondente, per esempio Zoom, Google Meet o Teams, oppure **Videochiamata**. Apri la riunione per partecipare.

I file allegati a un invito di Google Calendar compaiono sotto **File**; ognuno rimanda al file originale. La tua Machine conserva solo il titolo e il link, mai il file.

## Viaggi ed eventi

Quando ricevi un messaggio con una prenotazione di volo, hotel, casa vacanze, treno, autobus, traghetto, auto a noleggio, taxi o parcheggio in aeroporto, la tua Machine la aggiunge a un viaggio. Le prenotazioni dello stesso itinerario, da una qualsiasi delle tue caselle di posta, vengono raggruppate in un unico viaggio: il treno per l’aeroporto, i voli, l’auto, il soggiorno e il viaggio di ritorno. Le prenotazioni vengono raggruppate quando i loro giorni si sovrappongono o una inizia nel giorno in cui finisce l’altra.

Il viaggio appare come un’unica fascia che copre tutti i suoi giorni. Aprilo per vedere ogni prenotazione in ordine cronologico, con orari, indirizzo, codice di prenotazione e posto.

I biglietti per un concerto, una partita, un festival o una conferenza creano un evento, uno per ogni evento, con luogo, codice di prenotazione, posto e numero di biglietti. Un secondo ordine per lo stesso evento viene aggiunto allo stesso evento. Un evento prenotato nella casella di posta di lavoro è Lavoro, altrimenti è Personale. I biglietti per un evento che si svolge durante un viaggio vengono aggiunti al viaggio.

Per un viaggio futuro, la tua Machine segnala cosa manca, per esempio **Nessun alloggio prenotato per 2 notti**, oppure che non hai prenotato il trasporto dall’aeroporto all’hotel. Queste righe sono mostrate in tono attenuato e contrassegnate con **Nessuna prenotazione**. Se il viaggio non prevede pernottamenti, non viene mostrato alcun avviso sulle notti.

- Ogni riga indica da chi proviene la prenotazione, per esempio **Da Example Tickets**, e apre il relativo messaggio.
- Se dal messaggio è stata creata un’attività, per esempio per pagare i biglietti, **Apri l’attività** la mostra.
- Se una prenotazione cambia, la relativa riga viene aggiornata; se viene annullata, la riga scompare. Quando tutte le prenotazioni sono annullate, scompare anche il viaggio o l’evento.
- Le prenotazioni di altre persone, per esempio il volo di un collega che ti è stato inoltrato, non vengono aggiunte ai tuoi viaggi.

La maggior parte delle conferme include i dettagli in un formato che la tua Machine può leggere senza IA. Se non è così, per esempio per un messaggio inoltrato o un piccolo sito di prenotazioni, il tuo [modello](model.md) legge il messaggio in background, pochi alla volta, e si ferma quando ti avvicini al limite di utilizzo. Dopo aver caricato la [cronologia](history.md), in background vengono letti anche i messaggi di prenotazione dell’anno incluso nella cronologia che la tua Machine conserva.

## Note e trascrizione della riunione

I dettagli di una riunione hanno due parti. **Note** contiene il riepilogo: decisioni e attività da svolgere. **Trascrizione** riporta parola per parola quello che è stato detto. All’inizio è chiusa e ne viene mostrata la durata; **Mostra** la apre.

Se non si caricano, la riunione riprova automaticamente per circa mezzo minuto. Dopo, tocca **Riprova**.

Per ciascuna parte puoi usare **Aggiungi note** o **Aggiungi trascrizione**, **Carica file** per caricare un file Markdown o di testo, **Modifica** e **Rimuovi** (tocca due volte). I contenuti aggiunti a una parte restano lì. In una riunione che puoi modificare, la voce **Note** sotto il modulo apre le note.

Se hai collegato [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), le relative note compaiono in Note e la trascrizione in Trascrizione, contrassegnate con **Da Zoom**, **Da Google Meet**, **Da Teams**, **Da Granola**, **Da Fireflies** o **Da Notion**. Non sostituiscono mai ciò che hai aggiunto tu: se sono presenti entrambi, vengono mostrati entrambi.

Le note possono anche essere aggiunte all’evento della riunione nel calendario, dopo l’inizio, oppure inviate via email da Zoom o Gemini. Dopo la riunione, The Machine crea attività a partire da queste note solo se contengono azioni chiare da svolgere. Se le stesse note arrivano da due fonti, viene creata una sola attività, con la riunione come origine: «Origine: note di» seguito dalla riunione.

Anche le promesse fatte per te durante una riunione vengono considerate, incluse quelle contenute nelle note che ti inoltra un collega. Vengono verificate due situazioni: qualcuno con cui non hai mai avuto a che fare afferma che hai accettato di lavorare gratis, un prezzo più basso o un pagamento; oppure ti viene chiesto di inviare qualcosa a un indirizzo che non hai mai usato.

Quando arrivano le note o la trascrizione di una riunione, The Machine scrive automaticamente le proprie note, contrassegnate con **The Machine, con contesto**. Compaiono accanto alle tue e a quelle dell’app, senza sostituirle.

Includono un breve riepilogo, le decisioni e le azioni da svolgere con il nome di chi se ne occupa, nella lingua della riunione, oltre a una o due sezioni adatte al tipo di riunione, come le obiezioni emerse durante una chiamata di vendita. Per identificare correttamente nomi e ruoli, legge la trascrizione (o, se manca, le note dell’app), chi è stato invitato secondo il tuo Graph, le riunioni precedenti con quelle persone e le promesse ancora aperte.

I nomi trascritti in modo errato vengono riportati come sono nel tuo Graph. Se non ne è sicura, lo indica: «Dentrion (probabilmente Deltrian)». Ai partecipanti non identificati viene assegnato un nome solo quando è chiaro chi sono. Il ruolo o l’organizzazione di una persona, se citati durante la riunione, compaiono sotto **Persone** e vengono aggiunti al tuo Graph.

**Verificato rispetto alla presentazione** elenca numeri, nomi o fatti detti durante la riunione che non corrispondono a un file condiviso. Controlla i file inviati via email agli invitati in prossimità della riunione e i tuoi documenti pertinenti, da [Documenti](docs.md), [Notion](notion.md) o [Obsidian](obsidian.md). Indica i file controllati.

L’operazione viene eseguita una volta per riunione, con il modello in background meno costoso e nel rispetto dei limiti di utilizzo. Mentre scrive, la riunione mostra **Sto scrivendo le note…**. Se non è riuscita, è disponibile **Riprova**.

Puoi anche chiedere alla tua Machine di aggiungere note o trascrizioni. Scrivile in un’attività, per esempio «aggiungi la trascrizione alla riunione di oggi del consiglio». La trascrizione viene aggiunta a Trascrizione, il riepilogo a Note. Una riunione con queste informazioni mostra **Note** o **Trascrizione** nel Calendario.

La tua Machine legge entrambe per gestire le attività successive alla riunione. Sono Lavoro o Personale, come la riunione, e vengono condivise con il team solo se lo è anche la riunione.

Puoi aprire una riunione con questi dettagli da qualsiasi punto in cui la trovi: nella cronologia, nei risultati di una ricerca nei messaggi o come origine di un’attività. **Invito originale** nel menu **⋮** in alto a destra mostra l’invito così come è arrivato. Sul telefono si apre in una schermata dedicata: tocca **Indietro** in alto a sinistra o usa il tasto Indietro del telefono per tornare alla schermata precedente.

## Aggiungi o modifica un evento

Da qui puoi modificare il tuo calendario Google. Outlook e gli altri calendari sono di sola lettura. **Nuovo evento** ne aggiunge uno (sul telefono si trova sotto **+** nella barra superiore): scegli il calendario, un titolo e l’orario. Fai clic su un evento senza invitati in quel calendario per modificarlo o **Elimina**rlo (tocca due volte).

**Dove** suggerisce dei luoghi mentre scrivi: prima quelli che hai già usato e le tue organizzazioni, poi gli indirizzi di [OpenStreetMap](https://www.openstreetmap.org), una mappa gratuita. Per cercarli vengono inviate solo le parole che scrivi. Scegli un suggerimento oppure lascia il testo che hai inserito.

**Invita** aggiunge persone dal tuo Graph o qualsiasi indirizzo email. È disponibile solo nel tuo calendario. Le persone invitate sono elencate sopra il pulsante, che indica anche quante sono: **Aggiungi e invita 2**. Google invia gli inviti quando tocchi il pulsante, non prima. Se non ci sono invitati, nessuno riceve un invito o un aggiornamento.

Un’attività può anche proporti di modificare il calendario, per esempio aggiungendo un ritiro. Ti mostra esattamente cosa cambierà; la modifica viene effettuata solo se tocchi **Aggiungi**, **Salva** o **Elimina**.

Non vedi ancora riunioni? Se non hai un calendario, **Collega il tuo calendario** apre Connessioni: puoi collegare [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) o [un altro calendario](other-calendars.md).

## Conflitti con l’altro calendario

Se una riunione di lavoro si sovrappone a un evento nel calendario personale, o viceversa, The Machine crea un’attività relativa all’evento più recente. Può preparare un breve messaggio per spostarlo oppure proporti di rifiutarlo. Non viene inviato nulla finché non approvi.

Se un evento si sovrappone a più eventi, viene creata una sola attività relativa a quell’evento. Se durante la sua apertura si verifica una nuova sovrapposizione, viene aggiunta alla stessa attività. Una volta completata o scartata, l’attività viene ricreata solo se in seguito viene creata o modificata una riunione.

Gli eventi di un’intera giornata, liberi o provvisori non vengono considerati; ogni conflitto viene segnalato una sola volta. Non vengono considerati nemmeno il luogo di lavoro, il tempo di concentrazione e l’assenza dall’ufficio impostati in Google. Sono esclusi anche i blocchi del calendario creati da te che contengono altre riunioni, per esempio una giornata in ufficio: possono creare conflitti solo le riunioni al loro interno. Un blocco senza altre persone e senza riunioni, per esempio un volo, può comunque entrare in conflitto con un evento che coinvolge altre persone.

Un’attività di Lavoro segnala solo che c’è un conflitto, così il team non vede mai l’evento personale. Solo tu puoi vedere con cosa si sovrappone: i primi due eventi e poi il numero di quelli rimanenti. Un’attività su cui non hai fatto nulla si chiude automaticamente se il conflitto riguarda un’altra attività o se in realtà non c’era.

## Preparazione per le riunioni

Prima di una riunione con persone esterne alla tua azienda, The Machine crea un’attività: **Preparazione per** la riunione. È un breve briefing:

- **Chi:** chi sono, secondo il tuo Graph, con informazioni sul loro percorso se disponibili.
- **Organizzazione:** di cosa si occupa la loro azienda, per chi e a quale prezzo, se pertinente alla riunione.
- **Finora:** cosa avete discusso, chiesto e proposto, e a che punto siete. Dopo la riunione, questi messaggi diventano le fonti dell’attività.
- **Concordato in precedenza:**, **Modificato da allora:** e **Ancora aperto:** cosa è emerso nelle riunioni precedenti con le stesse persone; ogni riga indica la riunione o il messaggio da cui proviene.
- **Promesse aperte:** cosa resta da fare a te o a loro, in base alle promesse sulla tua Machine.
- **Domande aperte:** cosa è ancora senza risposta.
- **Da decidere o portare:** cosa va deciso o portato e a cosa probabilmente terranno.

Il briefing arriva la mattina di un giorno lavorativo: il giorno stesso se la riunione è nel pomeriggio, altrimenti il giorno lavorativo precedente. È da leggere: quando l’hai letto, tocca **Fatto**. Le promesse o le domande che richiedono un’azione hanno una propria attività.

Puoi fare domande sulla riunione nella relativa chat o aggiungere ciò che sai: The Machine risponde o integra la tua nota nel briefing, per esempio in **Da decidere o portare**, e ne tiene conto. Dal briefing non viene inviato nulla.

Le riunioni precedenti vengono considerate se hanno in comune almeno una persona esterna, a prescindere dal titolo della riunione e dall’indirizzo usato. La tua Machine legge le note disponibili: le tue, quelle dell’app per le riunioni o quelle che ti sono state inviate via email; in mancanza di queste, legge la trascrizione o le note nell’evento di calendario. Le più recenti hanno più peso e un punto risolto in seguito non viene mostrato come ancora aperto.

Vengono considerate anche le note e i messaggi di [Storico](history.md), così il briefing include le riunioni precedenti a quando hai iniziato a usare la tua Machine.

Un briefing di lavoro non legge note personali né contenuti provenienti dalla Machine di un’altra persona. Il testo resta privato: non viene incluso in un passaggio e non può essere inviato per una revisione. Se non ci sono note, queste sezioni non compaiono.

Il briefing usa le informazioni già presenti sulla tua Machine. Per una prima riunione con una persona che lavora in un’azienda, legge anche la home page del sito dell’azienda.

Inoltre, cerca brevemente sul web il nome della persona e dell’azienda. Usa il provider di ricerca che hai configurato in OpenClaw oppure, in sua assenza, il tuo accesso a ChatGPT o Claude, consumando una piccola parte del relativo piano. Se usi una chiave API OpenAI o un altro modello e non hai configurato un provider, non viene effettuata alcuna ricerca. Per disattivare solo la ricerca tramite accesso, imposta `meeting_prep_signin_search` su `false` in `config.json`.

Alla ricerca vengono inviati solo il nome pubblico della persona, il nome dell’azienda e il sito web, mai i tuoi messaggi. I risultati includono un link e vengono riutilizzati per 30 giorni. Con ChatGPT, il modello indica il link, ma nessuno ne verifica il contenuto: aprilo prima di fare affidamento su ciò che dice. La chat dell’attività mostra **Ha cercato sul web**.

Così, anche una prima riunione a cui hai dato conferma può avere un briefing prima ancora che vi siate scambiati una parola: cosa fa l’azienda, cosa significa per te e, se disponibile, chi è la persona. Se hai solo il nome di battesimo, vengono conservati i risultati della ricerca solo se rimandano a una sola persona. Se l’opzione **Cerca i contatti di lavoro** è disattivata in Impostazioni, Sicurezza, non viene effettuata alcuna ricerca.

Una riunione ricorrente riceve un briefing solo se c’è qualcosa di nuovo dall’ultima volta: un messaggio, delle note o una promessa. Il briefing indica le novità, non ripete quello precedente. Arriva dopo la fine della riunione precedente, per un massimo di due riunioni ricorrenti al giorno.

Una riunione con il solo team riceve un briefing solo se le note precedenti della stessa serie (o con lo stesso titolo, con almeno una persona in comune) contengono un punto che ti riguarda: un’attività che devi svolgere, una domanda per te, una decisione ancora da prendere o una promessa che hai fatto. Le attività assegnate solo ai colleghi non bastano. La tua Machine non cerca informazioni sui colleghi; se possibile, il briefing arriva la mattina della riunione.

Se non c’è niente di utile da segnalare, non viene creata alcuna attività. Le riunioni personali o rifiutate non ne ricevono. Se una riunione viene spostata, mantiene la stessa attività, aggiornata al nuovo orario. Un’attività scartata non viene ricreata e quella di una riunione annullata si chiude automaticamente.

Se un aggiornamento cambia il contenuto di un briefing, quelli aperti per le riunioni future vengono riscritti una volta, con i nuovi dettagli. Titolo, fonti e posizione nell’elenco restano invariati. I briefing che hai modificato, posticipato o chiuso non cambiano; lo stesso vale per quelli relativi a riunioni che iniziano tra pochi minuti.

Nei dettagli della riunione, trovi la relativa attività sotto **Attività**; basta un tocco per aprirne la chat.
