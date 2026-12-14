---
title: Calendario
area: calendar
summary: La settimana in un unico posto: riunioni, attività in scadenza, attività posticipate e promesse.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 7adc4b04bbed9455
---
## Cosa mostra

I tuoi giorni a partire da oggi, con:

- le riunioni dei calendari che hai collegato,
- le attività in scadenza quel giorno e quelle posticipate nel giorno in cui tornano,
- i punti di controllo sul lavoro che hai affidato ad altri,
- le promesse con una data,
- [viaggi ed eventi](calendar.md#trips-and-events) tratti dalle email di prenotazioni e biglietti.

Una riunione presente in due calendari viene mostrata una sola volta. Un calendario condiviso con te mostra gli eventi di chi l’ha condiviso in tono attenuato, con il suo nome; questi eventi non generano mai un’attività. Gli eventi di un’intera giornata o di più giorni sono mostrati come eventi di un’intera giornata, per ciascun giorno interessato. In Agenda, un viaggio compare per primo in ciascuno dei suoi giorni; in Settimana e Mese, appare come un’unica fascia che copre tutti i giorni, per esempio «Viaggio a Lisbona».

Un programma concordato insieme è una sola promessa, contrassegnata con «Con» e il nome dell’altra persona. Una promessa relativa a una riunione di quel giorno con la stessa persona compare nella riga della riunione.

**In ritardo** compare per primo. Una riunione con un’attività ancora aperta mostra il relativo stato: **Preparazione pronta**, **In preparazione** o **Attività**. Un’attività che sembra completata, perché hai già risposto o perché la sua elaborazione l’ha rilevata come completata, non viene mostrata come **Scadenza**.

## Agenda, settimana o mese

- **Agenda** elenca ogni giorno. Scorri verso il basso per i giorni successivi oppure verso l’alto (o tocca **Mostra giorni precedenti**) per quelli precedenti. Torna indietro fino a una settimana prima di quando hai collegato il calendario; una riga in alto indica da quale giorno. Quando è disponibile la [cronologia](history.md), torna indietro di circa un anno.
- **Settimana** mostra una griglia da lunedì a domenica. Sul telefono mostra tre giorni.
- **Mese** mostra tutto il mese. Su un computer mostra fino a tre elementi al giorno; sul telefono mostra dei punti, e toccandone uno viene elencato quel giorno.

**Oggi**, ‹ e › in alto ti permettono di spostarti tra settimane o mesi. La visualizzazione scelta viene ricordata su quel dispositivo.

Nella griglia settimanale, gli eventi che si svolgono alla stessa ora sono affiancati, ma restano leggibili. Gli altri vengono indicati con **+N**; toccandolo si apre quel giorno in Agenda.

## Aprire un elemento

Fai clic su una riga per aprire la chat dell’attività, la promessa, il viaggio o l’evento, oppure la riunione. Una riunione che non puoi modificare qui, per esempio quella di un’altra persona o una con invitati, mostra i dettagli: quando, dove e chi. Le persone che Graph conosce, e le organizzazioni e i progetti associati alla riunione, rimandano alla rispettiva pagina. Se l’invito non riporta il nome di una persona, viene mostrato il nome che Graph le ha assegnato, se disponibile, altrimenti il suo indirizzo.

**Apri in Google Calendar** (o **Apri in Outlook**) nel menu **⋮** in alto a destra apre la riunione nel relativo servizio. La consultazione non modifica nulla.

Una sala riunioni prenotata per una riunione compare sotto «Dove», mai come persona o in Graph.

Un link alla riunione viene indicato con il nome del servizio, per esempio Zoom, Google Meet o Teams, oppure come **Videochiamata**. Apri la riunione per partecipare.

I file allegati a un invito di Google Calendar compaiono sotto **File**; ognuno rimanda alla posizione originale. La tua Machine conserva solo il titolo e il link, mai il file.

## Viaggi ed eventi

Quando nella tua posta arriva una prenotazione di un volo, hotel, casa vacanze, treno, autobus, traghetto, auto a noleggio, taxi o parcheggio in aeroporto, la tua Machine la aggiunge a un viaggio. Le prenotazioni dello stesso itinerario vengono raggruppate in un unico viaggio, da una qualsiasi delle tue caselle email: il treno per l’aeroporto, i voli, l’auto, il soggiorno e il viaggio di ritorno. Le prenotazioni vengono raggruppate se le date si sovrappongono o se una inizia quando finisce l’altra.

Il viaggio compare come un’unica fascia che copre tutti i suoi giorni. Aprilo per vedere le prenotazioni in ordine cronologico, con orari, indirizzo, codice di prenotazione e posto.

I biglietti per un concerto, una partita, un festival o una conferenza creano un evento, uno per ciascun evento, con il luogo, il codice di prenotazione, il posto e il numero di biglietti. Un secondo ordine per lo stesso evento viene aggiunto a quello esistente. Un evento prenotato con la tua casella di lavoro è di Lavoro, altrimenti è Personale. I biglietti per un evento durante un viaggio vengono aggiunti al viaggio.

Per un viaggio futuro, la tua Machine indica cosa manca, per esempio **Nessun alloggio prenotato per 2 notti**, oppure che non hai prenotato il tragitto dall’aeroporto all’hotel. Queste righe sono attenuate e contrassegnate con **Nessuna prenotazione**. Se un viaggio non include soggiorni, non vengono mostrate informazioni sulle notti.

- Ogni riga indica da chi proviene la prenotazione, per esempio **Da Example Tickets**, e apre l’email.
- Se dall’email è stata creata un’attività, per esempio per pagare i biglietti, **Apri l’attività** la mostra.
- Una prenotazione modificata aggiorna la relativa riga, mentre una annullata viene rimossa. Quando tutte le prenotazioni sono annullate, viene rimosso anche il viaggio o l’evento.
- Una prenotazione per un’altra persona, per esempio il volo di un collega che ti è stato inoltrato, non viene aggiunta ai tuoi viaggi.

La maggior parte delle conferme include i dettagli in un formato che la tua Machine può leggere senza IA. Per quelle che non lo fanno, come un’email inoltrata o una prenotazione da un piccolo sito, il tuo [modello](model.md) legge l’email in background, poche alla volta, e si mette in attesa quando ti avvicini al limite di utilizzo. Le email di prenotazione dell’anno di [cronologia](history.md) conservato dalla tua Machine vengono lette in background quando la cronologia è disponibile.

## Note e trascrizione della riunione

I dettagli di una riunione sono divisi in due parti. **Note** è il riepilogo, con decisioni e attività da svolgere. **Trascrizione** riporta parola per parola ciò che è stato detto. All’inizio è chiusa e mostra la sua durata; **Mostra** la apre.

Se non si caricano, la riunione riprova automaticamente per circa mezzo minuto. Dopodiché, tocca **Riprova**.

Ognuna ha le proprie opzioni **Aggiungi note** o **Aggiungi trascrizione**, **Carica file** per un file Markdown o di testo, **Modifica** e **Rimuovi** (tocca due volte). Il contenuto aggiunto a una sezione resta lì. In una riunione che puoi modificare, **Note** sotto il modulo le apre.

Se hai collegato [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md) o [Notion](notion.md), le relative note compaiono in Note e la trascrizione in Trascrizione, contrassegnate con **Da Zoom**, **Da Google Meet**, **Da Teams**, **Da Granola** o **Da Notion**. Non sostituiscono mai ciò che hai aggiunto: se sono presenti entrambe, vengono mostrate entrambe.

Le note possono anche arrivare dall’evento della riunione nel calendario, dopo che è iniziata, oppure via email da Zoom o Gemini. Al termine della riunione, The Machine crea attività solo per i passaggi successivi chiaramente individuati. Se le stesse note arrivano da due fonti, viene creata una sola attività, con la riunione come origine: «Origine: note di» seguito dalla riunione.

Anche le promesse fatte per te durante una riunione vengono conteggiate, incluse quelle contenute nelle note che un collega ti inoltra. Prima vengono verificate due situazioni: una persona con cui non hai mai avuto a che fare sostiene che tu abbia accettato un lavoro gratuito, uno sconto o un pagamento; oppure viene chiesto di inviare qualcosa a un indirizzo che non hai mai usato.

Quando arrivano le note o la trascrizione di una riunione, The Machine scrive automaticamente le proprie note, contrassegnate con **The Machine, con contesto**. Vengono mostrate accanto alle tue e a quelle dell’app, senza sostituirle.

Includono un breve riepilogo, le decisioni e le attività da svolgere con l’indicazione di chi se ne occupa, nella lingua della riunione, oltre a una o due sezioni specifiche per il tipo di riunione, come le obiezioni emerse durante una chiamata di vendita. Per indicare correttamente nomi e ruoli, legge la trascrizione (o le note dell’app, se non c’è), gli invitati secondo Graph, le riunioni precedenti con loro e le promesse ancora aperte.

I nomi trascritti in modo errato vengono riportati come li conosce Graph. Quando non è sicura, la tua Machine lo dice: «Dentrion (probabilmente Deltrian)». A chi parla senza essere identificato viene assegnato un nome solo quando è chiaro di chi si tratta. Il ruolo o l’organizzazione di una persona, se citati durante la riunione, compaiono sotto **Persone** e vengono aggiunti a Graph.

**Verificato rispetto alla presentazione** elenca numeri, nomi o fatti citati durante la riunione che non corrispondono a un file condiviso. La verifica riguarda i file inviati via email agli invitati prima o dopo la riunione e i tuoi documenti pertinenti, da [Docs](docs.md), [Notion](notion.md) o [Obsidian](obsidian.md). Sono indicati i file verificati.

La verifica viene eseguita una volta per riunione, sul modello economico in background, entro i tuoi limiti di utilizzo. Mentre scrive, la riunione mostra **Sto scrivendo le note…**. Se non è riuscita, compare **Riprova**.

Puoi chiedere anche a The Machine di aggiungerle. Chiedi in un’attività, per esempio «aggiungi questa trascrizione alla riunione di oggi sulla bacheca». Una trascrizione viene aggiunta a Trascrizione, un riepilogo a Note. Nel Calendario, una riunione con note o trascrizione mostra **Note** o **Trascrizione**.

The Machine legge entrambe per individuare le attività successive alla riunione. Sono di Lavoro o Personali come la riunione, e vengono condivise con il team solo se lo è anche la riunione.

I dettagli della riunione sono disponibili ovunque la trovi: nella cronologia, nei risultati di una ricerca nei messaggi o come origine di un’attività. **Invito originale** nel menu **⋮** in alto a destra mostra l’invito così come è arrivato. Sul telefono si apre in una schermata a sé: **Indietro** in alto a sinistra, oppure il comando Indietro del telefono, ti riporta alla schermata precedente.

## Aggiungere o modificare un evento

Da qui puoi modificare il tuo calendario Google. Outlook e gli altri calendari sono solo consultabili. **Nuovo evento** ne aggiunge uno (sul telefono si trova sotto **+** nella barra in alto): scegli il calendario, un titolo e l’orario. Fai clic su un evento senza invitati in quel calendario per modificarlo o per **Elimina**rlo (tocca due volte).

**Dove** suggerisce dei luoghi mentre scrivi: prima quelli che hai già usato e le tue organizzazioni, poi gli indirizzi di [OpenStreetMap](https://www.openstreetmap.org), una mappa gratuita. Per la ricerca vengono inviate solo le parole che scrivi. Scegli un suggerimento oppure lascia il testo che hai inserito.

**Invita** aggiunge persone da Graph o qualsiasi indirizzo email. L’opzione è disponibile solo nel tuo calendario. Gli invitati sono elencati sopra il pulsante, che indica anche quanti sono: **Aggiungi e invita 2**. Google invia gli inviti quando tocchi il pulsante, non prima. Senza invitati, nessuno riceve un invito o un aggiornamento.

Anche un’attività può proporti una modifica, per esempio aggiungere un ritiro. Mostra esattamente cosa cambierà; la modifica viene applicata solo se tocchi **Aggiungi**, **Salva** o **Elimina**.

Non hai ancora riunioni? Se non hai un calendario, **Collega il tuo calendario** apre Connessioni: collega [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) o [un altro calendario](other-calendars.md).

## Conflitti con l’altro calendario

Quando una riunione di lavoro si sovrappone a qualcosa nel tuo calendario personale, o viceversa, The Machine crea un’attività relativa all’evento più recente. Può preparare una breve nota per spostarlo oppure proporti di rifiutare l’invito. Non viene inviato nulla finché non lo approvi.

Un evento che si sovrappone a più impegni crea una sola attività, relativa a quell’evento. Se si verifica una nuova sovrapposizione mentre l’attività è aperta, viene aggiunta alla stessa attività. Quando l’attività è completata o scartata, ricompare solo se una riunione viene creata o modificata in seguito.

Gli eventi di un’intera giornata, con stato libero o provvisorio non vengono conteggiati, e ogni conflitto viene segnalato una sola volta. Non vengono conteggiati neanche il luogo di lavoro, il tempo di concentrazione e l’assenza dall’ufficio di Google. Lo stesso vale per un blocco creato da te che contiene altre riunioni, per esempio una giornata in ufficio: solo le riunioni al suo interno possono creare conflitti. Un blocco senza altre persone e senza riunioni, come un volo, può invece entrare in conflitto con un evento a cui partecipano altre persone.

Un’attività di Lavoro indica solo che c’è un conflitto, così il team non vede mai l’evento personale. Solo tu puoi vedere con cosa è in conflitto: i primi due eventi, poi il numero di altri. Un’attività su cui non hai fatto nulla si chiude da sola se il conflitto riguarda un’altra attività o se si scopre che non c’era.

## Preparati per le riunioni

Prima di una riunione con persone esterne alla tua azienda, The Machine crea un’attività: **Preparati per** la riunione. È un breve briefing:

- **Chi:** chi sono, secondo Graph, con qualche informazione sul loro percorso quando è disponibile.
- **Organizzazione:** di cosa si occupa la loro azienda, per chi e a quale prezzo, se è rilevante per la riunione.
- **Finora:** cosa avete discusso, chiesto e offerto, e a che punto siete. Dopo la riunione, questi messaggi diventano le fonti dell’attività.
- **Concordato in precedenza:**, **Modificato da allora:** e **Ancora aperto:** cosa è emerso dalle riunioni precedenti con le stesse persone, con per ogni riga la riunione o il messaggio di origine.
- **Promesse in sospeso:** cosa resta da fare a te o a loro, in base alle promesse sulla tua Machine.
- **Domande aperte:** cosa è ancora senza risposta.
- **Da decidere o portare:** cosa definire o portare con te e cosa probabilmente sarà importante per loro.

Il briefing arriva la mattina di un giorno lavorativo: il giorno stesso della riunione se è nel pomeriggio, altrimenti il giorno lavorativo precedente. È da consultare: lo contrassegni come **Fatto** quando l’hai letto. Le promesse o le domande che richiedono un’azione hanno una propria attività.

Fai domande sulla riunione nella relativa chat o aggiungi ciò che sai: The Machine ti risponde oppure integra la tua nota nel briefing, per esempio in **Da decidere o portare**, e ne tiene conto. Dal briefing non viene inviato nulla.

Le riunioni precedenti vengono considerate quando una persona esterna partecipa a entrambe, indipendentemente dal titolo della riunione o dall’indirizzo usato. La tua Machine legge le note disponibili: le tue, quelle dell’app per riunioni o quelle che ti sono state inviate via email. Se non ce ne sono, legge la trascrizione o le note dell’evento nel calendario. Le note più recenti hanno più peso e un punto risolto in seguito non viene mostrato come ancora aperto.

Vengono considerate anche le note e i messaggi di [Storico](history.md), così il briefing include le riunioni precedenti a quando hai iniziato a usare la tua Machine.

Un briefing di lavoro non legge note personali o contenuti dalla Machine di qualcun altro. Il testo resta a tua disposizione: non viene incluso in un passaggio e non può essere inviato per una revisione. Se non ci sono note, le relative righe non compaiono.

Il briefing usa le informazioni già presenti sulla tua Machine. Per una prima riunione con una persona di un’azienda, legge anche la pagina iniziale del sito web dell’azienda.

Inoltre, cerca brevemente sul web il nome della persona e dell’azienda. Usa il provider di ricerca configurato in OpenClaw oppure, se non è disponibile, il tuo accesso a ChatGPT o Claude, che consuma una piccola parte del piano. Se usi una chiave API di OpenAI o un altro modello e non hai configurato un provider, non viene eseguita alcuna ricerca. Per disattivare solo la ricerca tramite accesso, imposta `meeting_prep_signin_search` su `false` in `config.json`.

Alla ricerca vengono inviati solo il nome pubblico della persona, il nome dell’azienda e il sito web, mai i tuoi messaggi. I risultati includono un link e vengono riutilizzati per 30 giorni. Con ChatGPT, il modello sceglie il link e non viene verificato: aprilo prima di fare affidamento sulle informazioni. La chat dell’attività mostra **Ha cercato sul web**.

Così, per una prima riunione a cui hai accettato di partecipare, puoi ricevere un briefing prima ancora di aver scambiato una parola: cosa fa l’azienda, cosa significa per te e, se disponibile, chi è la persona. Se hai solo un nome, vengono conservati i risultati della ricerca solo quando indicano una sola persona. Se **Cerca i contatti di lavoro** è disattivato (Impostazioni, Sicurezza), non viene cercato né consultato nulla.

Una riunione ricorrente riceve un briefing solo se c’è qualcosa di nuovo dall’ultima volta: un messaggio, delle note o una promessa. Il briefing indica le novità, non ripete quello precedente. Arriva dopo la conclusione dell’incontro precedente, per un massimo di due riunioni ricorrenti al giorno.

Una riunione con il solo team riceve un briefing solo se le note precedenti della stessa serie (o con lo stesso titolo, se almeno una nota è presente) indicano un punto che ti riguarda: un’attività ancora da svolgere, una domanda per te, una decisione da prendere o una promessa che hai fatto. Le attività assegnate solo ai colleghi non generano un briefing. Non vengono cercate informazioni sui colleghi e il briefing arriva la mattina stessa della riunione, quando possibile.

Se non c’è nulla di utile da dire, non viene creata alcuna attività. Le riunioni personali o rifiutate non ne ricevono. Se una riunione viene spostata, la sua attività viene aggiornata con il nuovo orario. Un’attività scartata non ricompare e quella di una riunione annullata si chiude da sola.

Se un aggiornamento modifica il contenuto di un briefing, i briefing aperti delle riunioni future vengono aggiornati una sola volta. Il titolo, le fonti e la posizione nell’elenco restano invariati. I briefing che hai modificato, posticipato o chiuso non cambiano, così come quelli delle riunioni che iniziano nei prossimi minuti.

I dettagli della riunione mostrano la relativa attività sotto **Attività**. Toccalo per aprire la chat.
