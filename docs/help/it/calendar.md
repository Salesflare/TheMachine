---
title: Calendario
area: calendar
summary: La settimana in un unico posto: riunioni, attività in scadenza, attività posticipate e promesse.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 907fe573ce632e69
---
## Cosa mostra

I tuoi giorni a partire da oggi, con:

- le riunioni dei calendari che hai collegato,
- le attività in scadenza quel giorno e quelle posticipate, nel giorno in cui tornano,
- i punti da verificare sul lavoro che hai passato ad altri,
- le promesse con una data,
- [viaggi ed eventi](calendar.md#trips-and-events) che trovi nelle email di prenotazioni e biglietti.

Una riunione presente in due calendari compare una sola volta. Un calendario condiviso da qualcuno mostra i suoi eventi con colori attenuati e il suo nome; questi eventi non generano mai un’attività. Gli eventi che durano tutto il giorno o più giorni sono mostrati come eventi di un’intera giornata, per ciascun giorno interessato. In Agenda, un viaggio è in cima a ciascuno dei suoi giorni; in Settimana e Mese, è mostrato come una fascia che li attraversa, per esempio «Viaggio a Lisbona».

Un programma concordato insieme è una sola promessa, contrassegnata da «Con» e dal nome dell’altra persona. Una promessa relativa a una riunione di quel giorno con la stessa persona compare nella riga della riunione.

**In ritardo** viene mostrato per primo. Una riunione con un’attività ancora aperta mostra il relativo stato: **Preparazione pronta**, **In preparazione** o **Attività**. Un’attività che sembra completata, perché hai già risposto o perché la sua esecuzione l’ha trovata completata, non viene mostrata come **Scadenza**.

## Agenda, settimana o mese

- **Agenda** elenca i giorni uno per uno. Scorri verso il basso per vedere i giorni successivi, oppure verso l’alto (o tocca **Mostra giorni precedenti**) per quelli precedenti. Torna indietro fino a una settimana prima di quando hai collegato il calendario e mostra in alto da quale giorno parte. Una volta caricata la [cronologia](history.md), torna indietro di circa un anno.
- **Settimana** mostra una griglia da lunedì a domenica. Sul telefono mostra tre giorni.
- **Mese** mostra tutto il mese. Sul computer mostra fino a tre elementi al giorno; sul telefono mostra dei punti. Tocca un giorno per vedere l’elenco degli elementi.

**Oggi**, ‹ e › in alto ti permettono di passare da una settimana o da un mese all’altro. La visualizzazione scelta viene ricordata su quel dispositivo.

Nella griglia settimanale, gli eventi che si svolgono alla stessa ora sono affiancati, ma restano leggibili. Gli altri sono indicati con **+N**: toccalo per aprire quel giorno nell’Agenda.

## Aprire un elemento

Fai clic su una riga per aprire la chat dell’attività, la promessa, il viaggio o l’evento oppure la riunione. Se non puoi modificare una riunione da qui, per esempio perché è di un’altra persona o ha partecipanti, ne vedrai i dettagli: quando, dove e chi partecipa. Le persone che il tuo Graph riconosce, le organizzazioni e i progetti a cui è associata la riunione rimandano alle rispettive pagine. **Apri in Google Calendar** (o **Apri in Outlook**) sotto questi dettagli apre la riunione nel relativo servizio. La visualizzazione non modifica nulla.

Una sala riunioni prenotata per una riunione compare sotto il luogo, mai come persona o nel tuo Graph.

Il link a una riunione mostra il servizio corrispondente, come Zoom, Google Meet o Teams, oppure **Videochiamata**. Apri la riunione per partecipare.

I file allegati a un invito di Google Calendar sono elencati sotto **File** e ciascuno rimanda alla propria posizione. La tua Machine conserva solo il titolo e il link, mai il file.

## Viaggi ed eventi

Quando ricevi un’email di prenotazione per un volo, un hotel, una casa vacanze, un treno, un autobus, un traghetto, un’auto a noleggio, un taxi o un parcheggio in aeroporto, la tua Machine la aggiunge a un viaggio. Le prenotazioni dello stesso itinerario vengono raggruppate in un unico viaggio, da qualsiasi casella email: il treno per l’aeroporto, i voli, l’auto, il soggiorno e il viaggio di ritorno. Le prenotazioni vengono raggruppate se i loro giorni si sovrappongono o se una inizia quando finisce l’altra.

Il viaggio appare come una fascia che attraversa i suoi giorni. Aprilo per vedere ogni prenotazione in ordine cronologico, con orari, indirizzo, codice di prenotazione e posto.

I biglietti per un concerto, una partita, un festival o una conferenza creano un evento, uno per ciascun evento, con il luogo, il codice di prenotazione, il posto e il numero di biglietti. Un secondo ordine per lo stesso evento viene aggiunto allo stesso evento. Un evento prenotato dalla casella di lavoro è di Lavoro, altrimenti è Personale. I biglietti per un evento durante un viaggio vengono aggiunti al viaggio.

Se un viaggio è ancora da fare, la tua Machine indica cosa manca, per esempio **Nessun alloggio prenotato per 2 notti** oppure nessuna prenotazione dall’aeroporto all’hotel. Queste righe sono mostrate con colori attenuati e contrassegnate come **Nessuna prenotazione**. Se un viaggio non prevede alcun pernottamento, non viene indicato nulla sulle notti.

- Ogni riga indica da chi proviene la prenotazione, per esempio **Da Example Tickets**, e apre l’email corrispondente.
- Se dall’email è stata creata un’attività, per esempio per pagare i biglietti, **Apri l’attività** la mostra.
- Se una prenotazione cambia, la relativa riga viene aggiornata; se viene annullata, viene rimossa. Quando tutte le prenotazioni vengono annullate, viene rimosso anche il viaggio o l’evento.
- Le prenotazioni di altre persone, come il volo di un collega che ti è stato inoltrato, non vengono aggiunte ai tuoi viaggi.

La maggior parte delle conferme contiene i dettagli in un formato che la tua Machine legge senza usare l’IA. Se non è così, per esempio per un’email inoltrata o un piccolo sito di prenotazioni, il tuo [modello](model.md) legge l’email in background, poche alla volta, e aspetta se ti stai avvicinando al limite di utilizzo. Le email di prenotazione dell’anno di [cronologia](history.md) conservato dalla tua Machine vengono lette in background una volta caricata la cronologia.

## Note e trascrizione della riunione

I dettagli di una riunione hanno due parti. **Note** è il riepilogo: decisioni e attività da svolgere. **Trascrizione** riporta parola per parola ciò che è stato detto. All’inizio è chiusa e mostra la sua durata; **Mostra** la apre.

Se non si carica, la riunione riprova automaticamente per circa mezzo minuto. Poi tocca **Riprova**.

Per ciascuna sezione trovi **Aggiungi note** o **Aggiungi trascrizione**, **Carica file** per caricare un file Markdown o di testo, **Modifica** e **Rimuovi** (tocca due volte). Il contenuto di una sezione rimane lì. Nelle riunioni che puoi modificare, la voce **Note** sotto il modulo le apre.

Se hai collegato [Zoom](zoom.md), [Google Meet](google-meet.md) o [Granola](granola.md), le relative note compaiono in Note e la trascrizione in Trascrizione, contrassegnate rispettivamente con **Da Zoom**, **Da Google Meet** o **Da Granola**. Non sostituiscono mai ciò che hai aggiunto: se sono presenti entrambi, vengono mostrati entrambi.

Le note possono arrivare anche dall’evento della riunione nel calendario, se aggiunte dopo il suo inizio, oppure via email da Zoom o Gemini. Al termine della riunione, The Machine crea attività da queste note solo per i passaggi successivi più chiari. Se le stesse note arrivano in due modi, viene creata una sola attività, con la riunione come fonte: «Fonte: note di» seguita dalla riunione.

Una riunione con una trascrizione ma senza note mostra **Genera note**. The Machine le crea a partire dalla trascrizione: un breve riepilogo, le decisioni e le attività da svolgere con i relativi responsabili, nella lingua della riunione.

Viene mostrato **Sto scrivendo le note…** e la scrittura continua anche se chiudi la riunione. Per una riunione lunga possono servire alcuni minuti e viene usato il tuo modello. Le note indicano **Scritto da The Machine** e non sostituiscono mai quelle che hai aggiunto.

Anche la tua Machine può aggiungerle. Chiedilo nella chat di un’attività, per esempio «aggiungi la trascrizione alla riunione di oggi con il team». Una trascrizione viene aggiunta in Trascrizione, un riepilogo in Note. Nel Calendario, le riunioni che le contengono mostrano **Note** o **Trascrizione**.

La tua Machine legge entrambe le sezioni per trovare le attività successive alla riunione. Sono di Lavoro o Personali, come la riunione, e vengono condivise con il team solo se lo è anche la riunione.

Una riunione si apre con questi dettagli ovunque la trovi: nella cronologia, nei risultati di una ricerca di messaggi o come fonte di un’attività. **Invito originale** in fondo mostra l’invito così come è arrivato.

## Aggiungere o modificare un evento

Da qui puoi modificare il tuo calendario Google. Outlook e gli altri calendari sono di sola visualizzazione. **Nuovo evento** ne aggiunge uno (sul telefono si trova sotto **+** nella barra superiore): scegli il calendario, un titolo e l’orario. Fai clic su un evento senza partecipanti in quel calendario per modificarlo o **Elimina** per rimuoverlo (tocca due volte).

**Dove** suggerisce luoghi mentre scrivi: prima quelli che hai già usato e le tue organizzazioni, poi gli indirizzi di [OpenStreetMap](https://www.openstreetmap.org), una mappa gratuita. Per cercare vengono inviate solo le parole che scrivi. Scegli un suggerimento o lascia il testo che hai inserito.

**Invita** aggiunge persone dal tuo Graph o qualsiasi indirizzo email. Questa opzione è disponibile solo nel tuo calendario. Le persone invitate sono elencate sopra il pulsante, che indica quante sono: **Aggiungi e invita 2**. Google invia gli inviti quando tocchi il pulsante, non prima. Se non ci sono partecipanti, nessuno riceve un invito o un aggiornamento.

Un’attività può proporre anche una modifica, per esempio aggiungere un ritiro. Mostra esattamente cosa cambierà, e la modifica avviene solo se tocchi **Aggiungi**, **Salva** o **Elimina**.

Non hai ancora riunioni? Se non hai un calendario, **Collega il tuo calendario** apre Connessioni: collega [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) o [un altro calendario](other-calendars.md).

## Conflitti con l’altro calendario

Quando una riunione di lavoro si sovrappone a un impegno nel calendario personale, o viceversa, The Machine crea un’attività relativa all’evento più recente. Può preparare un breve messaggio per spostarlo oppure proporti di rifiutare l’invito. Non viene inviato nulla finché non approvi.

Se un evento si sovrappone a più impegni, viene creata una sola attività relativa a quell’evento. Una nuova sovrapposizione viene aggiunta finché l’attività è aperta. Una volta completata o scartata, può ricomparire solo se in seguito viene creata o modificata una riunione.

Gli eventi di un’intera giornata, liberi o provvisori non vengono considerati, e ogni conflitto viene segnalato una sola volta. Non vengono considerati nemmeno il luogo di lavoro, il tempo per concentrarsi e l’assenza dall’ufficio impostati in Google. Lo stesso vale per un blocco creato da te che contiene altre riunioni, per esempio una giornata in ufficio: possono esserci conflitti solo con le riunioni al suo interno. Un blocco senza altri partecipanti e senza riunioni, come un volo, può invece entrare in conflitto con un evento a cui partecipano altre persone.

Un’attività di Lavoro indica solo la presenza di un conflitto, così il team non vede mai l’evento personale. Solo tu puoi vedere con cosa è in conflitto: prima i due eventi, poi il numero di quelli successivi. Un’attività su cui non hai fatto nulla si chiude automaticamente se il conflitto riguarda un’altra attività o se in realtà non c’era alcun conflitto.

## Preparazione alle riunioni

Prima di una riunione con persone esterne alla tua azienda, The Machine crea un’attività: **Preparati per** la riunione. È un breve briefing:

- **Chi:** chi sono, in base al tuo Graph, con qualche dettaglio sulla loro esperienza, se disponibile.
- **Organizzazione:** cosa fa la loro azienda, per chi e a quale prezzo, se è rilevante per la riunione.
- **Finora:** cosa avete discusso, chiesto e proposto, e a che punto siete. Dopo la riunione, questi messaggi diventano le fonti dell’attività.
- **Concordato in precedenza:**, **Modificato da allora:** e **Ancora aperto:** cosa è emerso nelle riunioni precedenti con le stesse persone; ogni punto indica la riunione o il messaggio da cui proviene.
- **Promesse aperte:** cosa resta da fare a te o agli altri, in base alle promesse sulla tua Machine.
- **Domande aperte:** quali domande sono ancora senza risposta.
- **Decisioni o cose da portare:** cosa decidere o portare e cosa probabilmente interesserà agli altri.

Arriva la mattina di un giorno lavorativo: il giorno stesso della riunione se è nel pomeriggio, altrimenti il giorno lavorativo precedente. È da leggere: quando l’hai letta, tocca **Fatto**. Una promessa o una domanda che richiede un’azione genera un’attività a parte.

Fai domande sulla riunione nella sua chat o aggiungi ciò che sai: la tua Machine risponde o integra la tua nota nel briefing, per esempio in **Decisioni o cose da portare**, e ne tiene conto. Dal briefing non viene inviato nulla.

Le riunioni precedenti vengono considerate se hanno in comune una persona esterna, a prescindere dal titolo della riunione e dall’indirizzo usato da quella persona. La tua Machine legge le note disponibili: le tue, quelle dell’app per riunioni o quelle che ti sono arrivate via email; in mancanza di queste, legge la trascrizione o le note nell’evento del calendario. Le note più recenti hanno più peso e un punto risolto in seguito non viene mostrato come ancora aperto.

Vengono considerate anche le note e i messaggi della [Storico](history.md), così il briefing include le riunioni precedenti a quando hai iniziato a usare la tua Machine.

Un briefing di Lavoro non legge note personali né contenuti della Machine di altre persone. Il testo resta privato: un passaggio di consegne non lo include e non può essere inviato per una revisione. Se non ci sono note, le relative sezioni non vengono mostrate.

La tua Machine usa ciò che è già disponibile. Per una prima riunione con una persona di un’azienda, legge anche la pagina iniziale del sito dell’azienda.

In più, fa una breve ricerca sul web relativa al nome della persona e all’azienda. Usa il provider di ricerca che hai configurato in OpenClaw o, in alternativa, il tuo accesso a ChatGPT o Claude, che consuma una piccola parte del piano. Se non hai un provider e usi una chiave API OpenAI o un altro modello, non viene fatta alcuna ricerca. Per disattivare solo la ricerca con accesso, imposta `meeting_prep_signin_search` su `false` in `config.json`.

Alla ricerca vengono inviati solo il nome pubblico della persona, il nome dell’azienda e il sito web, mai i tuoi messaggi. I risultati includono un link e vengono riutilizzati per 30 giorni. Con ChatGPT, il modello indica il link ma non ne verifica i contenuti: aprilo prima di fidarti di ciò che dice. La chat dell’attività mostra **Ha cercato sul web**.

Così, anche per una prima riunione a cui hai dato conferma, può arrivare un briefing prima che abbiate scambiato una parola: cosa fa l’azienda, cosa significa per te e, se disponibile, chi è la persona. Se hai solo il nome, la ricerca viene usata solo se porta a una sola persona. Se **Cerca i contatti di lavoro** è disattivato (Impostazioni, Sicurezza), non vengono cercate informazioni né contatti.

Le riunioni ricorrenti ricevono un briefing solo se c’è qualcosa di nuovo dall’ultima volta: un messaggio, delle note o una promessa. Il briefing spiega cosa c’è di nuovo, non ripete quello precedente. Arriva dopo la fine della riunione precedente, per un massimo di due riunioni ricorrenti al giorno.

Una riunione con solo il tuo team riceve un briefing solo se le note precedenti della stessa serie (o dello stesso titolo, se almeno una persona partecipa a entrambe) contengono un punto che ti riguarda: un’attività che devi svolgere, una domanda per te, una decisione ancora da prendere o una promessa che hai fatto. Le attività assegnate solo ai colleghi non generano un briefing. La tua Machine non cerca informazioni sui colleghi e, quando possibile, il briefing arriva la mattina stessa della riunione.

Se non c’è nulla di utile da dire, non viene creata alcuna attività. Le riunioni personali o rifiutate non ne ricevono una. Se una riunione viene spostata, mantiene la stessa attività, aggiornata al nuovo orario. Un’attività scartata non ricompare; quella di una riunione annullata si chiude automaticamente.

Se un aggiornamento modifica il contenuto di un briefing, quelli aperti per le riunioni future vengono riscritti una sola volta nella nuova versione. Titolo, fonti e posizione nell’elenco restano invariati. Un briefing che hai modificato, posticipato o chiuso non cambia; lo stesso vale per quello di una riunione che inizia nei prossimi minuti.

I dettagli della riunione mostrano la relativa attività sotto **Attività**: basta un tocco per aprirne la chat.
