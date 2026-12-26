---
title: Calendario
area: calendar
summary: La settimana che ti aspetta, tutta in un posto: riunioni, attività in scadenza, attività posticipate e promesse.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 6d364ba0821a501c
---
## Cosa mostra

I tuoi giorni a partire da oggi, con:

- le riunioni dei calendari che hai collegato,
- le attività in scadenza quel giorno e quelle posticipate nel giorno in cui tornano,
- i controlli sul lavoro che hai passato ad altri,
- le promesse con una data,
- [viaggi ed eventi](calendar.md#trips-and-events) dai messaggi di prenotazioni e biglietti.

Una riunione presente in due calendari viene mostrata una sola volta. Gli eventi di un calendario che qualcuno ha condiviso con te sono attenuati e mostrano il suo nome; non generano mai un’attività. Gli eventi di un’intera giornata e quelli di più giorni sono indicati come eventi di un’intera giornata in ogni giorno interessato. In Agenda, un viaggio compare per primo in ognuno dei suoi giorni; in Settimana e Mese è mostrato come una fascia che attraversa quei giorni, ad esempio «Viaggio a Lisbona».

Un programma definito insieme è un’unica promessa, contrassegnata da «Con» e dal nome dell’altra persona. Una promessa relativa a una riunione di quel giorno con la stessa persona compare nella riga della riunione.

**In ritardo** compare per primo. Se una riunione ha un’attività aperta, la riga lo indica: **Preparazione pronta**, **In preparazione** mentre The Machine ci lavora, oppure **Attività**. Un’attività che sembra completata (hai già risposto o l’esecuzione l’ha trovata completata) non viene mostrata come **Scadenza**.

## Agenda, settimana o mese

- **Agenda** mostra un elenco giorno per giorno. Scorri verso il basso per vedere i giorni successivi, oppure verso l’alto (o tocca **Mostra giorni precedenti**) per quelli precedenti. Torna indietro fino a una settimana prima di quando hai collegato il calendario e mostra in alto il primo giorno incluso. Quando è disponibile la [cronologia](history.md), torna indietro di circa un anno.
- **Settimana** mostra una griglia dal lunedì alla domenica. Sul telefono mostra tre giorni.
- **Mese** mostra l’intero mese. Sul computer mostra fino a tre elementi al giorno; sul telefono mostra dei puntini e, toccando un giorno, ne elenca gli elementi.

**Oggi**, ‹ e › in alto ti permettono di spostarti tra le settimane o i mesi. La visualizzazione scelta viene salvata su quel dispositivo.

Nella griglia della settimana, gli eventi che si svolgono alla stessa ora sono affiancati, ma restano leggibili. Gli altri sono indicati come **+N**; toccando il simbolo si apre il giorno in Agenda.

## Aprire un elemento

Seleziona una riga per aprire la chat dell’attività, la promessa, il viaggio o l’evento, oppure la riunione. Se non puoi modificare una riunione da qui, ad esempio perché appartiene a qualcun altro o ha degli invitati, ne vedrai i dettagli: quando e dove si svolge e chi partecipa. Le persone che Graph conosce e le organizzazioni e i progetti a cui è collegata la riunione rimandano alle rispettive pagine. Se nell’invito non compare il nome di qualcuno, viene mostrato il nome che Graph gli ha assegnato, se disponibile, altrimenti il suo indirizzo.

Se una riunione ha un’attività, seleziona la riga per aprire la riunione e la sua etichetta (**Attività**, **Preparazione pronta**) per aprire l’attività. Sul telefono, apri la riunione e tocca l’attività sotto **Attività**.

**Apri in Google Calendar** (o **Apri in Outlook**) nel menu **⋮** in alto a destra apre l’elemento nell’app corrispondente. La visualizzazione non modifica nulla.

Una sala riunioni prenotata per una riunione viene mostrata sotto il luogo, mai come persona né in Graph.

Un link alla riunione indica il servizio, ad esempio Zoom, Google Meet o Teams, oppure **Videochiamata**. Apri la riunione per partecipare.

I file allegati a un invito di Google Calendar compaiono sotto **File** e ognuno rimanda al file originale. La tua Machine conserva solo il titolo e il link, mai il file.

## Viaggi ed eventi

Quando nella tua posta arriva una prenotazione di un volo, un hotel, una casa vacanze, un treno, un autobus, un traghetto, un’auto a noleggio, un taxi o un parcheggio in aeroporto, la tua Machine la aggiunge a un viaggio. Le prenotazioni dello stesso itinerario confluiscono in un unico viaggio, da qualsiasi casella di posta provengano: il treno per l’aeroporto, i voli, l’auto, il soggiorno e il viaggio di ritorno. Le prenotazioni vengono raggruppate se i loro giorni si sovrappongono o se una inizia quando finisce l’altra.

Il viaggio compare come una fascia che attraversa i suoi giorni. Aprilo per vedere ogni prenotazione in ordine cronologico, con orari, indirizzo, codice di prenotazione e posto.

I biglietti per un concerto, una partita, un festival o una conferenza creano un evento, uno per ciascun evento, con il luogo, il codice di prenotazione, il posto e il numero di biglietti. Un secondo ordine per lo stesso evento viene aggiunto allo stesso evento. Un biglietto prenotato nella casella di posta di lavoro è di Lavoro; altrimenti è Personale. I biglietti per qualcosa che si svolge durante un viaggio vengono aggiunti al viaggio.

Se un viaggio è ancora da fare, la tua Machine indica cosa manca, ad esempio **Nessun alloggio prenotato per 2 notti** oppure una prenotazione per andare dall’aeroporto all’hotel. Queste righe sono attenuate e contrassegnate con **Nessuna prenotazione**. Se un viaggio non prevede pernottamenti, non vengono mostrate informazioni sulle notti.

- Ogni riga indica da chi proviene la prenotazione, ad esempio **Da Example Tickets**, e apre il relativo messaggio.
- Se dal messaggio è stata creata un’attività, ad esempio per pagare i biglietti, **Apri l’attività** la mostra.
- Se una prenotazione cambia, la relativa riga si aggiorna; se viene annullata, scompare. Quando tutte le prenotazioni vengono annullate, scompare anche il viaggio o l’evento.
- Una prenotazione per qualcun altro, ad esempio il volo di un collega inoltrato a te, non compare nei tuoi viaggi.

La maggior parte delle conferme contiene i dettagli in un formato che la tua Machine legge senza IA. Se una conferma non è in un formato leggibile, ad esempio perché è un messaggio inoltrato o proviene da un piccolo sito di prenotazioni, il tuo [modello](model.md) la legge in background, poche alla volta, e si ferma quando sei vicino al limite di utilizzo. Una volta disponibile la [cronologia](history.md), i messaggi di prenotazione dell’anno che la tua Machine conserva vengono letti in background.

## Note e trascrizione della riunione

I dettagli di una riunione hanno due parti. **Note** contiene il riepilogo, le decisioni e le attività da svolgere. **Trascrizione** riporta parola per parola ciò che è stato detto. All’inizio è chiusa e ne viene mostrata la durata; tocca **Mostra** per aprirla.

Se non si caricano, la pagina riprova automaticamente per circa mezzo minuto. Dopodiché, tocca **Riprova**.

Puoi **Aggiungi note** o **Aggiungi trascrizione** separatamente, **Carica file** Markdown o di testo, **Modifica** e **Rimuovi** (tocca due volte). Quello che aggiungi a una parte resta lì. Per una riunione che puoi modificare, tocca **Note** sotto il modulo per aprirle.

Se hai collegato [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), le relative note compaiono in Note e la trascrizione in Trascrizione, con l’etichetta **Da Zoom**, **Da Google Meet**, **Da Teams**, **Da Granola**, **Da Fireflies** o **Da Notion**. Non sostituiscono mai quello che hai aggiunto: se sono presenti entrambe, le vedrai entrambe.

Le note possono arrivare anche dall’evento della riunione nel calendario, aggiunte dopo il suo inizio, oppure da un messaggio di Zoom o Gemini. Dopo la riunione, The Machine crea attività dalle note solo quando i passi successivi sono chiari. Se le stesse note arrivano in due modi diversi, viene creata una sola attività, con la riunione come fonte: «Fonte: note della» riunione.

Anche le promesse fatte a tuo nome durante una riunione vengono considerate, comprese quelle nelle note che ti inoltra un collega. Prima vengono controllate due cose: se qualcuno con cui non hai mai avuto a che fare dice che hai accettato un lavoro non pagato, un prezzo più basso o un pagamento, e se viene chiesto di inviare qualcosa a un indirizzo che non hai mai usato.

Quando arrivano le note o la trascrizione di una riunione, The Machine prepara automaticamente le sue note, contrassegnate con **The Machine, con contesto**. Compaiono accanto alle tue e a quelle dell’app, senza sostituirle.

Le note includono un breve riepilogo, le decisioni e le attività con i nomi di chi deve svolgerle, nella lingua della riunione, più una o due sezioni specifiche per quel tipo di riunione, come le obiezioni in una chiamata di vendita. Per riportare correttamente nomi e ruoli, la tua assistente legge la trascrizione (o, se manca, le note dell’app), gli invitati così come li conosce Graph, le riunioni precedenti con loro e le promesse aperte.

I nomi che la trascrizione ha interpretato male vengono scritti come compaiono in Graph. Quando non è sicura, lo dice: «Dentrion (probabilmente Deltrian)». Gli interlocutori senza nome vengono identificati solo quando è chiaro chi sono. Il lavoro o l’organizzazione di qualcuno menzionati durante la riunione compaiono sotto **Persone** e vengono salvati in Graph.

**Verificato rispetto alla presentazione** elenca numeri, nomi o fatti detti durante la riunione che non corrispondono a quelli indicati in un file condiviso. La verifica riguarda i file inviati via email agli invitati in prossimità della riunione e i tuoi documenti pertinenti, in [Documenti](docs.md), [Notion](notion.md) o [Obsidian](obsidian.md). Vengono indicati i file controllati.

L’operazione viene eseguita una volta per riunione, con il tuo modello in background più economico e nel rispetto dei limiti di utilizzo. Mentre prepara le note, la riunione mostra **Sto scrivendo le note…**. Se non è riuscita, puoi toccare **Riprova**.

Può aggiungerle anche The Machine. Chiediglielo in un’attività, ad esempio: «aggiungi questa trascrizione alla riunione del consiglio di oggi». Una trascrizione viene aggiunta a Trascrizione, un riepilogo a Note. Nel Calendario, una riunione con note o trascrizione mostra l’etichetta **Note** o **Trascrizione**.

The Machine legge entrambe per individuare le attività successive alla riunione. Sono di Lavoro o Personali come la riunione e vengono condivise con il tuo team solo se lo è anche la riunione.

I dettagli di una riunione sono disponibili ovunque la trovi: in una cronologia, nei risultati di una ricerca nei messaggi o come fonte di un’attività. **Invito originale** nel menu **⋮** in alto a destra mostra l’invito così come è arrivato. Sul telefono si apre una schermata dedicata: tocca **Indietro** in alto a sinistra o il tasto Indietro del telefono per tornare alla schermata precedente.

## Aggiungere o modificare un evento

Da qui puoi modificare il tuo calendario Google. Outlook e gli altri calendari sono di sola lettura. **Nuovo evento** ne aggiunge uno (sul telefono lo trovi sotto **+** nella barra in alto): scegli il calendario, un titolo e l’orario. Seleziona un evento senza invitati in quel calendario per modificarlo o **Elimina**rlo (tocca due volte).

Mentre digiti, **Dove** suggerisce dei luoghi: prima quelli che hai usato in precedenza e quelli delle tue organizzazioni, poi gli indirizzi di [OpenStreetMap](https://www.openstreetmap.org), una mappa gratuita. Per cercare i luoghi vengono inviate solo le parole che digiti. Scegli un suggerimento o lascia il testo che hai inserito.

Con una Machine ospitata autonomamente puoi scegliere anche il tuo servizio Photon per cercare indirizzi oppure disattivarlo: `place_search` in `config.json`.

**Invita** aggiunge persone da Graph o qualsiasi indirizzo email. È disponibile solo nel tuo calendario. Gli invitati sono elencati sopra il pulsante, che indica anche quanti sono: **Aggiungi e invita 2**. Google invia gli inviti quando tocchi il pulsante, non prima. Se non ci sono invitati, nessuno riceve un invito o un aggiornamento.

Un’attività può proporti anche una modifica, ad esempio aggiungere un ritiro. Mostra esattamente cosa cambierà e la modifica viene applicata solo se tocchi **Aggiungi**, **Salva** o **Elimina**.

Non hai ancora riunioni? Se non hai collegato un calendario, **Collega il tuo calendario** apre Connessioni: collega [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) o [un altro calendario](other-calendars.md).

## Conflitti con l’altro calendario

Quando una riunione di lavoro si sovrappone a un evento del tuo calendario personale, o viceversa, The Machine crea un’attività relativa a quello più recente. Può preparare un breve messaggio per spostarlo o proporti di rifiutarlo. Non viene inviato nulla finché non approvi.

Se un evento si sovrappone a diversi altri, viene creata un’unica attività relativa a quell’evento. Se si verifica una nuova sovrapposizione mentre l’attività è aperta, viene aggiunta. Una volta completata o scartata, ricompare solo se una riunione viene creata o modificata in seguito.

Gli eventi di un’intera giornata, quelli segnati come liberi e quelli provvisori non vengono considerati; ogni conflitto compare una sola volta. Non vengono considerati neanche il luogo di lavoro, il tempo di concentrazione e l’assenza dall’ufficio impostati in Google. Non vengono considerati nemmeno i blocchi creati da te che includono altre riunioni, come una giornata in ufficio: solo le riunioni al loro interno possono creare conflitti. Un blocco senza altri partecipanti e senza riunioni, come un volo, può invece entrare in conflitto con un evento a cui partecipano altre persone.

Un’attività di Lavoro indica solo che c’è un conflitto, così il tuo team non vede l’evento personale. Solo tu puoi vedere con quale evento entra in conflitto: i primi due e il numero di quelli successivi. Un’attività su cui non hai fatto nulla si chiude da sola se il conflitto riguarda un’altra attività o se non c’è mai stato.

## Preparati per le riunioni

Prima di una riunione con persone esterne alla tua azienda, The Machine crea un’attività: **Preparati per** la riunione. È un breve riepilogo:

- **Chi:** chi sono, in base a Graph, con informazioni sul loro percorso quando disponibili.
- **Organizzazione:** di cosa si occupa la loro azienda, per chi e a quale prezzo, quando è rilevante per la riunione.
- **Finora:** cosa avete discusso, chiesto e offerto, e a che punto siete. Dopo la riunione, quei messaggi diventano le fonti dell’attività.
- **Concordato in precedenza:**, **Modificato da allora:** e **Ancora aperto:** cosa è emerso nelle riunioni precedenti con le stesse persone, con la riunione o il messaggio da cui proviene ogni riga.
- **Promesse aperte:** cosa tu o loro dovete ancora fare, in base alle promesse sulla tua Machine.
- **Questioni aperte:** cosa è ancora senza risposta.
- **Da decidere o portare:** cosa definire o portare e cosa probabilmente interessa agli altri partecipanti.

L’attività arriva la mattina di un giorno lavorativo: il giorno stesso se la riunione è nel pomeriggio, altrimenti il giorno lavorativo precedente. È un’attività da leggere: tocca **Fatto** dopo averla letta. Le promesse o le domande che richiedono un’azione hanno un’attività separata.

Chiedi informazioni sulla riunione nella sua chat o aggiungi quello che sai: The Machine risponde o integra le tue note nel riepilogo, ad esempio in **Da decidere o portare**, e ne tiene conto. Da un riepilogo non viene inviato nulla.

**Esercitati con questa riunione** è un’anteprima iniziale, disattivata finché `meeting_practice` non la attiva nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Quando è attiva, se un riepilogo di Lavoro contiene informazioni passate e qualcosa da definire, seleziona **Esercitati con questa riunione**. Se vuoi, aggiungi un obiettivo. Digita o usa il microfono, controlla il testo e tocca **Rispondi**. Una simulazione pone fino a tre domande basate sul riepilogo e sulle tue risposte. Non sa cosa pensano gli altri. Se è disponibile una voce locale, dopo aver usato il microfono può leggere le domande ad alta voce.

Quando [Conversazione dal vivo](talk-live.md) è configurato, scegli **Esercitati a voce** per provare ad alta voce. La controparte simulata parla per prima e reagisce a quello che dici, per un massimo di 10 minuti. Le sue battute sono indicate come **Simulazione**. Quello che dici non viene salvato nella chat dell’attività.

Dopo una risposta, scegli **Ricevi feedback** per vedere un’occasione mancata e una risposta più efficace, se il riepilogo fornisce abbastanza informazioni. Per esercitarti vengono usate le impostazioni del modello e dell’input vocale. L’esercitazione non può approvare nulla, inviare messaggi, fare promesse o insegnare qualcosa a The Machine. Chiudila per scartarla. Per le modifiche che vuoi conservare, usa la chat normale.

Le riunioni precedenti vengono considerate se vi ha partecipato almeno una persona esterna, indipendentemente dal loro titolo e dall’indirizzo usato. The Machine legge le note disponibili sulla tua Machine: le tue, quelle dell’app per riunioni o quelle che ti sono arrivate via email; se non ci sono, legge la trascrizione o le note dell’evento nel calendario. Le note più recenti hanno più peso e un punto risolto in seguito non viene indicato come ancora aperto.

Vengono considerate anche le note e i messaggi della [Storico](history.md), così il riepilogo include le riunioni precedenti a quando hai iniziato.

Un riepilogo di Lavoro non legge note personali né informazioni dalla Machine di qualcun altro. Il testo resta a disposizione tua: un passaggio non lo include e non può essere inviato per la revisione. Se non ci sono note, quelle righe non compaiono.

Usa le informazioni già presenti sulla tua Machine. Per una prima riunione con una persona di un’azienda, legge anche la home page del sito dell’azienda.

Inoltre, cerca brevemente sul web il nome della persona e dell’azienda. Usa il tuo account ChatGPT o Claude, consumando una piccola parte del relativo piano. Se hai configurato un provider di ricerca in OpenClaw, usa quello. Se hai una chiave API di OpenAI o usi un altro modello senza aver configurato un provider, non viene effettuata alcuna ricerca. Per disattivare solo la ricerca tramite account, imposta `meeting_prep_signin_search` su `false` in `config.json`.

La ricerca usa solo il nome pubblico della persona, il nome dell’azienda e il sito web, mai i tuoi messaggi. I risultati includono un link e vengono riutilizzati per 30 giorni. Con ChatGPT, il modello indica il link ma non ne verifica il contenuto: aprilo prima di fidarti delle informazioni. La chat dell’attività mostra **Ha cercato sul web**.

Così, una prima riunione che hai accettato può avere un riepilogo prima ancora che tu abbia scambiato una parola con l’altra persona: cosa fa l’azienda, cosa significa per te e, quando disponibile, chi è la persona. Se hai solo il nome, i risultati della ricerca vengono usati solo se riconducono a una sola persona. Se **Cerca i contatti di lavoro** è disattivato in Impostazioni, Sicurezza, non viene effettuata alcuna ricerca né consultazione.

Una riunione ricorrente riceve un riepilogo solo se c’è qualcosa di nuovo dall’ultima volta: un messaggio, delle note o una promessa. Il riepilogo indica le novità, non ripete quello precedente. Arriva dopo la fine della riunione precedente, per un massimo di due riunioni ricorrenti al giorno.

Una riunione con solo il tuo team riceve un riepilogo solo se le note precedenti della stessa serie (o con lo stesso titolo, se a una di esse hai partecipato) indicano un punto che ti riguarda: un tuo passaggio ancora da fare, una domanda per te, una decisione da prendere o una promessa che hai fatto. I passaggi che spettano solo ai colleghi non bastano. The Machine non cerca informazioni sui colleghi e, quando possibile, il riepilogo arriva la mattina stessa della riunione.

Se non ci sono informazioni utili, non viene creata un’attività. Le riunioni personali e quelle che hai rifiutato non ne ricevono una. Se una riunione viene spostata, la sua attività viene aggiornata con il nuovo orario. Un’attività scartata non ricompare e quella di una riunione annullata si chiude da sola.

Se un aggiornamento modifica il contenuto di un riepilogo, i riepiloghi aperti delle riunioni future vengono riscritti una sola volta con le nuove informazioni. Titolo, fonti e posizione nell’elenco restano invariati. Un riepilogo che hai modificato, posticipato o chiuso non cambia; lo stesso vale per quello di una riunione che inizia tra pochi minuti.

I dettagli della riunione mostrano la relativa attività sotto **Attività**, accessibile con un tocco dalla chat.
