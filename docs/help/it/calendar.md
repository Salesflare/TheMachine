---
title: Calendario
area: calendar
summary: La settimana che ti aspetta, tutta in un posto: riunioni, attività in scadenza, attività posticipate e promesse.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, meeting_rehearsal.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 75a3160ccefb6b3e
---
## Cosa mostra

Le tue giornate da oggi in poi, con:

- le riunioni dei calendari che hai collegato,
- le attività in scadenza quel giorno e quelle posticipate, nel giorno in cui tornano,
- i controlli sul lavoro che hai passato ad altri,
- le promesse con una data,
- [viaggi ed eventi](calendar.md#trips-and-events) tratti dalle email di prenotazioni e biglietti.

Una riunione presente in due calendari viene mostrata una sola volta. Un calendario che qualcuno ha condiviso con te mostra i suoi eventi attenuati, con il suo nome, e non genera mai un’attività. Gli eventi di un’intera giornata e quelli di più giorni sono indicati come eventi di un’intera giornata per ciascun giorno interessato. In Agenda, un viaggio compare per primo in ciascuno dei suoi giorni; in Settimana e Mese, è rappresentato da un’unica barra che copre tutti i giorni, come «Viaggio a Lisbona».

Un piano concordato insieme è una sola promessa, indicata con «Con» e il nome dell’altra persona. Se una promessa riguarda una riunione di quel giorno con la stessa persona, compare sulla riga della riunione.

**In ritardo** viene mostrato per primo. Una riunione con un’attività aperta mostra il relativo stato: **Preparazione pronta**, **In preparazione** o **Attività**. Un’attività che sembra completata, perché hai già risposto o perché l’esecuzione l’ha trovata completata, non viene mostrata come **Scadenza**.

## Agenda, settimana o mese

- **Agenda** elenca ogni giorno. Scorri verso il basso per vedere i giorni successivi o verso l’alto, oppure tocca **Mostra giorni precedenti**, per vedere quelli precedenti. Torna indietro fino a una settimana prima di aver collegato il calendario e mostra in alto una riga che indica da quale giorno parte. Una volta caricata la [cronologia](history.md), torna indietro di circa un anno.
- **Settimana** mostra una griglia dal lunedì alla domenica. Sul telefono mostra tre giorni.
- **Mese** mostra tutto il mese. Sul computer mostra fino a tre elementi al giorno; sul telefono mostra dei puntini, che puoi toccare per visualizzare gli elementi di quel giorno.

**Oggi**, ‹ e › in alto ti permettono di spostarti tra le settimane o i mesi. La visualizzazione scelta viene ricordata su quel dispositivo.

Nella griglia settimanale, gli eventi che si svolgono alla stessa ora sono affiancati e restano leggibili. Gli altri vengono indicati con **+N**; selezionalo per aprire quel giorno in Agenda.

## Apri un elemento

Seleziona una riga per aprire la chat dell’attività, la promessa, il viaggio o l’evento oppure la riunione. Una riunione che non puoi modificare qui, per esempio quella di un’altra persona o una con ospiti, ne mostra i dettagli: quando, dove e chi. Le persone che il tuo Graph conosce e le organizzazioni e i progetti a cui è associata la riunione sono collegamenti alle rispettive pagine. Se nell’invito non è indicato il nome di una persona, viene mostrato il nome che il tuo Graph le ha assegnato, se disponibile, altrimenti il suo indirizzo.

**Apri in Google Calendar** o **Apri in Outlook**, nel menu **⋮** in alto a destra, apre la riunione nell’app corrispondente. Visualizzarla non cambia nulla.

Una sala prenotata per una riunione viene mostrata sotto il luogo, mai come persona o nel tuo Graph.

Un link alla riunione viene mostrato con il nome del servizio, per esempio Zoom, Google Meet o Teams, oppure come **Videochiamata**. Apri la riunione per partecipare.

I file allegati a un invito di Google Calendar vengono mostrati sotto **File**, ciascuno con un link alla propria posizione. La tua Machine conserva solo il titolo e il link, mai il file.

## Viaggi ed eventi

Quando ricevi un’email con la prenotazione di un volo, un hotel, una casa vacanze, un treno, un autobus, un traghetto, un’auto a noleggio, un taxi o un parcheggio in aeroporto, la tua Machine la aggiunge a un viaggio. Le prenotazioni per lo stesso itinerario vengono raggruppate in un viaggio, da tutte le tue caselle email: il treno per l’aeroporto, i voli, l’auto, il soggiorno e il viaggio di ritorno. Le prenotazioni vengono raggruppate se le date si sovrappongono o se una inizia quando finisce l’altra.

Il viaggio viene mostrato come un’unica barra che copre tutti i suoi giorni. Aprilo per vedere ogni prenotazione in ordine cronologico, con orari, indirizzo, codice di prenotazione e posto.

I biglietti per un concerto, una partita, un festival o una conferenza creano un evento, uno per ciascun evento, con il luogo, il codice di prenotazione, il posto e il numero di biglietti. Un secondo ordine per lo stesso evento viene aggiunto a quello esistente. Un evento prenotato dalla casella email di lavoro è di lavoro, altrimenti è personale. I biglietti per qualcosa che si svolge durante un viaggio vengono aggiunti al viaggio.

Per un viaggio ancora da fare, la tua Machine indica cosa manca, per esempio **Nessun alloggio prenotato per 2 notti**, oppure che non hai prenotato il trasporto dall’aeroporto all’hotel. Queste righe sono attenuate e contrassegnate con **Nessuna prenotazione**. Se un viaggio non prevede alcun pernottamento, non viene mostrato nulla sulle notti.

- Ogni riga indica da chi proviene la prenotazione, per esempio **Da Example Tickets**, e apre l’email corrispondente.
- Se dall’email è stata creata un’attività, per esempio per pagare i biglietti, **Apri l’attività** la mostra.
- Se una prenotazione cambia, la relativa riga viene aggiornata; se viene annullata, la riga scompare. Quando tutte le prenotazioni vengono annullate, scompare anche il viaggio o l’evento.
- Una prenotazione per qualcun altro, per esempio il volo di un collega che ti è stato inoltrato, non viene aggiunta ai tuoi viaggi.

La maggior parte delle conferme include i dettagli in un formato che la tua Machine può leggere senza IA. Se non è così, per esempio con un’email inoltrata o un piccolo sito di prenotazioni, il tuo [modello](model.md) legge l’email in background, poche alla volta, e aspetta se ti avvicini al limite di utilizzo. Una volta caricata la [cronologia](history.md), le email di prenotazione dell’anno che la tua Machine conserva vengono lette in background.

## Note e trascrizione delle riunioni

I dettagli di una riunione sono divisi in due parti. **Note** è il riepilogo, con decisioni e attività da svolgere. **Trascrizione** riporta parola per parola ciò che è stato detto. Inizialmente è chiusa e ne viene mostrata la durata; tocca **Mostra** per aprirla.

Se non si caricano, il sistema riprova automaticamente per circa mezzo minuto. Dopodiché, tocca **Riprova**.

Ognuna ha le proprie opzioni **Aggiungi note** o **Aggiungi trascrizione**, **Carica file** per un file Markdown o di testo, **Modifica** e **Rimuovi**. Per rimuovere, tocca due volte. Il contenuto aggiunto a una resta lì. In una riunione che puoi modificare, **Note** sotto il modulo della riunione le apre.

Se hai collegato [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), le relative note vengono mostrate in Note e la trascrizione in Trascrizione, con l’indicazione **Da Zoom**, **Da Google Meet**, **Da Teams**, **Da Granola**, **Da Fireflies** o **Da Notion**. Non sostituiscono mai ciò che hai aggiunto tu: se sono presenti entrambi, vengono mostrati entrambi.

Le note possono arrivare anche dall’evento della riunione nel calendario, dove vengono aggiunte dopo l’inizio, oppure via email da Zoom o Gemini. Al termine della riunione, The Machine crea attività dalle note solo per i passaggi successivi chiaramente indicati. Se le stesse note arrivano in due modi, viene creata una sola attività, con la riunione come origine: «Origine: note di» seguite dalla riunione.

Anche le promesse fatte per te durante una riunione vengono conteggiate, comprese quelle contenute nelle note che un collega ti inoltra. Due situazioni vengono sempre verificate: qualcuno con cui non hai mai avuto a che fare dice che hai accettato di lavorare gratis, un prezzo più basso o un pagamento; oppure qualcuno chiede di inviare qualcosa a un indirizzo che non hai mai usato.

Quando arrivano le note o la trascrizione di una riunione, The Machine crea automaticamente le proprie note, contrassegnate con **The Machine, con contesto**. Vengono mostrate accanto alle tue e a quelle dell’app, senza sostituirle.

Includono un breve riepilogo, le decisioni e le attività da svolgere con le persone incaricate, nella lingua della riunione, oltre a una o due sezioni adatte al tipo di riunione, come le obiezioni durante una chiamata di vendita. Per individuare correttamente nomi e ruoli, legge la trascrizione o, se non è disponibile, le note dell’app, chi è stato invitato secondo il tuo Graph, le riunioni precedenti con le stesse persone e le promesse aperte.

I nomi che nella trascrizione sono stati riconosciuti male vengono scritti come li riporta il tuo Graph. Se non è sicura, lo dice: «Dentrion (probabilmente Deltrian)». Ai partecipanti non identificati viene assegnato un nome solo quando è chiaro chi sono. Il ruolo o l’organizzazione di una persona, se menzionati durante la riunione, vengono mostrati sotto **Persone** e appresi dal tuo Graph.

**Verificato rispetto alla presentazione** elenca numeri, nomi o fatti menzionati nella riunione che non corrispondono a quelli riportati in un file condiviso. Controlla i file inviati via email agli ospiti in prossimità della riunione e i tuoi documenti pertinenti da [Docs](docs.md), [Notion](notion.md) o [Obsidian](obsidian.md). Indica quali file ha controllato.

L’elaborazione viene eseguita una volta per riunione, con il tuo modello in background più economico e nel rispetto dei limiti di utilizzo. Durante la scrittura, la riunione mostra **Sto scrivendo le note…**. Se non è riuscita, puoi selezionare **Riprova**.

Puoi chiederlo anche a The Machine. Per esempio, chiedi in un’attività: «Aggiungi la trascrizione alla riunione di oggi del consiglio». La trascrizione viene aggiunta in Trascrizione e il riepilogo in Note. Nel Calendario, una riunione che include questi contenuti mostra **Note** o **Trascrizione**.

The Machine usa entrambi per individuare le attività successive alla riunione. Sono di lavoro o personali, come la riunione, e vengono condivise con il tuo team solo se lo è anche la riunione.

La riunione si apre con questi dettagli ovunque la trovi: nella cronologia, nei risultati di una ricerca nei messaggi o come origine di un’attività. **Invito originale**, nel menu **⋮** in alto a destra, mostra l’invito così come è arrivato. Sul telefono si apre in una schermata dedicata: **Indietro** in alto a sinistra, oppure il pulsante Indietro del telefono, ti riporta alla schermata precedente.

## Aggiungi o modifica un evento

Da qui puoi modificare il tuo calendario Google. Outlook e gli altri calendari sono solo consultabili. **Nuovo evento** ne aggiunge uno; sul telefono lo trovi sotto **+** nella barra superiore. Scegli un calendario, un titolo e un orario. Seleziona un evento senza ospiti in quel calendario per modificarlo o per **Elimina**; per eliminarlo, tocca due volte.

**Dove** suggerisce dei luoghi mentre scrivi: prima quelli che hai già usato e quelli delle tue organizzazioni, poi gli indirizzi di [OpenStreetMap](https://www.openstreetmap.org), una mappa gratuita. Per cercarli vengono inviate solo le parole che scrivi. Seleziona un suggerimento oppure lascia il testo che hai inserito.

**Invita** aggiunge persone dal tuo Graph o qualsiasi indirizzo email. Questa opzione è disponibile solo nel tuo calendario. Le persone che riceveranno l’invito sono elencate sopra il pulsante, che indica anche quante sono: **Aggiungi e invita 2**. Google invia gli inviti quando tocchi il pulsante, non prima. Se non ci sono ospiti, nessuno riceve un invito o un aggiornamento.

Un’attività può anche suggerire una modifica, per esempio aggiungere un ritiro. Mostra esattamente cosa cambierà e la modifica viene applicata solo se selezioni **Aggiungi**, **Salva** o **Elimina**.

Non hai ancora riunioni? Se non hai collegato un calendario, **Collega il tuo calendario** apre Connessioni. Puoi collegare [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) o [un altro calendario](other-calendars.md).

## Conflitti con l’altro calendario

Quando una riunione di lavoro si sovrappone a qualcosa nel tuo calendario personale, o viceversa, The Machine crea un’attività relativa a quella più recente. Può preparare una breve nota per spostarla oppure proporti di rifiutarla. Non viene inviato nulla finché non approvi.

Se un evento si sovrappone a più elementi, viene creata una sola attività relativa a quell’evento. Se si verifica una nuova sovrapposizione mentre è ancora aperta, viene aggiunta alla stessa attività. Una volta completata o scartata, l’attività viene riproposta solo se in seguito viene creata o modificata una riunione.

Gli eventi di un’intera giornata, quelli con disponibilità impostata su libero e quelli provvisori non vengono conteggiati; ogni conflitto viene segnalato una sola volta. Non vengono conteggiati neanche il luogo di lavoro, il tempo di concentrazione e l’assenza fuori sede di Google. Lo stesso vale per un blocco creato da te che contiene altre riunioni, come una giornata in ufficio: possono entrare in conflitto solo le riunioni al suo interno. Un blocco senza altre persone e senza riunioni, come un volo, può invece entrare in conflitto con un evento che include altre persone.

Un’attività di lavoro indica solo che c’è un conflitto, quindi il tuo team non vede mai l’evento personale. Solo tu puoi vedere con cosa è in conflitto: i primi due elementi e poi quanti altri ce ne sono. Un’attività su cui non hai fatto nulla si chiude automaticamente se il conflitto riguarda un’altra attività o se si scopre che non c’era.

## Preparati alle riunioni

Prima di una riunione con persone esterne alla tua azienda, The Machine crea un’attività: **Preparati per** la riunione. È un breve promemoria con le informazioni utili:

- **Chi:** chi sono, in base al tuo Graph, con informazioni sul loro passato professionale se disponibili.
- **Organizzazione:** di cosa si occupa la loro azienda, per chi lavora e a quale prezzo, se rilevante per la riunione.
- **Finora:** cosa avete discusso, chiesto e proposto, e a che punto siete. Dopo la riunione, questi messaggi diventano le fonti dell’attività.
- **Concordato in precedenza:**, **Modifiche da allora:** e **Ancora aperto:** cosa è emerso nelle riunioni precedenti con le stesse persone. Ogni riga indica la riunione o il messaggio da cui proviene.
- **Promesse aperte:** ciò che tu o loro dovete ancora fare, in base alle promesse presenti sulla tua Machine.
- **Domande aperte:** ciò a cui non è ancora stata data risposta.
- **Da decidere o portare:** cosa definire o portare con te e cosa probabilmente interesserà loro.

L’attività arriva la mattina di un giorno lavorativo: il giorno stesso se la riunione è nel pomeriggio, altrimenti il giorno lavorativo precedente. È da leggere: quando l’hai letta, seleziona **Fatto**. Se contiene una promessa o una domanda che richiede un’azione, viene creata un’attività apposita.

Puoi chiedere informazioni sulla riunione nella relativa chat o aggiungere ciò che sai. The Machine ti risponde o integra la tua nota nel promemoria, per esempio in **Da decidere o portare**, e ne tiene conto. Dal promemoria non viene inviato nulla.

**Esercitati con questa riunione** è una funzionalità in anteprima, disattivata finché `meeting_practice` non la attiva nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Una volta attivata, se un promemoria di lavoro contiene informazioni precedenti e qualcosa da definire, seleziona **Esercitati con questa riunione**. Se vuoi, aggiungi un obiettivo. Scrivi o usa il microfono, controlla il testo e tocca **Rispondi**. Una simulazione ti pone fino a tre domande basate sul promemoria e sulle tue risposte. Non sa cosa pensano le altre persone. Se è disponibile una voce locale, dopo aver usato il microfono può leggere le domande ad alta voce.

Se hai configurato [Parla dal vivo](talk-live.md), seleziona **Esercitati a voce** per fare le prove a voce. La controparte simulata parla per prima e reagisce a ciò che dici, per un massimo di 10 minuti. Le sue frasi sono indicate come **Simulazione**. Nulla di ciò che dici viene salvato nella chat dell’attività.

Dopo aver risposto, seleziona **Ricevi feedback** per scoprire un’occasione mancata e ricevere una risposta più efficace, se il promemoria contiene abbastanza informazioni. Per esercitarti vengono usate le impostazioni del modello e dell’input vocale. La simulazione non può approvare nulla, inviare messaggi, fare promesse o insegnare a The Machine. Chiudila per scartare la simulazione. Per le modifiche che vuoi conservare, usa la chat normale.

Vengono considerate le riunioni precedenti a cui partecipava una persona esterna, indipendentemente dal titolo della riunione e dall’indirizzo usato. La tua Machine legge le note disponibili: le tue, quelle dell’app per riunioni o quelle che ti ha inviato via email. Se non ci sono, legge la trascrizione o le note nell’evento del calendario. Le note più recenti hanno più peso e un argomento risolto in seguito non viene indicato come ancora aperto.

Vengono considerate anche le note e i messaggi della [Storico](history.md), così il promemoria può includere le riunioni avvenute prima che iniziassi a usare The Machine.

Un promemoria di lavoro non legge note personali né contenuti dalla Machine di qualcun altro. Il testo rimane a tua disposizione: non viene incluso in un passaggio di consegne e non può essere inviato per una revisione. Se non ci sono note, quelle righe non vengono mostrate.

Il promemoria usa le informazioni già presenti sulla tua Machine. Per una prima riunione con una persona che lavora per un’azienda, legge anche la pagina iniziale del sito web dell’azienda.

Fa anche una breve ricerca sul web usando il nome della persona e dell’azienda. Usa il provider di ricerca che hai configurato in OpenClaw oppure, se non è disponibile, l’accesso al tuo account ChatGPT o Claude, consumando una piccola parte del relativo piano. Se usi una chiave API di OpenAI o un altro modello e non hai configurato un provider, non viene effettuata alcuna ricerca. Per disattivare solo la ricerca tramite accesso, imposta `meeting_prep_signin_search` su `false` in `config.json`.

La ricerca usa solo il nome pubblico della persona, il nome dell’azienda e il sito web, mai i tuoi messaggi. I risultati includono un link e vengono riutilizzati per 30 giorni. Con ChatGPT, il modello sceglie il link e nessuno lo verifica: aprilo prima di fidarti delle informazioni. Nella chat dell’attività compare **Ha cercato sul web**.

Così, una riunione a cui hai accettato di partecipare può avere un promemoria prima ancora che tu abbia scambiato una parola con l’altra persona: di cosa si occupa la sua azienda, cosa significa per te e, se disponibile, chi è. Se hai solo il nome, le informazioni trovate vengono conservate solo se la ricerca rimanda a una sola persona. Se l’opzione **Cerca i contatti di lavoro** è disattivata in Impostazioni, Sicurezza, non viene effettuata alcuna ricerca né vengono cercate informazioni.

Una riunione ricorrente riceve un promemoria solo se c’è qualcosa di nuovo dall’ultima volta: un messaggio, delle note o una promessa. Il promemoria indica le novità, non ripete quello precedente. Arriva dopo la riunione precedente e vengono preparati al massimo due promemoria al giorno per le riunioni ricorrenti.

Una riunione solo con il tuo team riceve un promemoria solo se le note precedenti della stessa serie, o dello stesso titolo e con almeno una persona in comune, indicano qualcosa che devi fare: un’attività ancora aperta che spetta a te, una domanda rivolta a te, una decisione ancora da prendere o una promessa che hai fatto. Le attività che spettano solo ai colleghi non generano un promemoria. La tua Machine non cerca informazioni sui colleghi; il promemoria arriva la mattina della riunione, quando possibile.

Se non c’è nulla di utile da dire, non viene creata un’attività. Le riunioni personali e quelle rifiutate non ne ricevono. Se una riunione viene spostata, mantiene la stessa attività, aggiornata al nuovo orario. Un’attività scartata non viene riproposta e quella di una riunione annullata si chiude automaticamente.

Se un aggiornamento modifica i contenuti di un promemoria, quelli delle riunioni ancora future vengono riscritti una sola volta nella nuova versione. Titolo, fonti e posizione nell’elenco restano invariati. Un promemoria che hai modificato, posticipato o chiuso non cambia; lo stesso vale per quello di una riunione che inizia tra pochi minuti.

I dettagli della riunione mostrano la relativa attività sotto **Attività**, a un tocco dalla sua chat.
