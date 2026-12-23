---
title: Calendario
area: calendar
summary: La settimana che ti aspetta, in un unico posto: riunioni, attività in scadenza, attività posticipate e promesse.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, machine/meetings/calendar_clashes.py, meeting_prep.py, meeting_rehearsal.py, trip_notes.py, event_notes.py, machine/meetings/bookings.py
order: 1
translated: f652112c343adb18
---
## Cosa mostra

I tuoi giorni a partire da oggi, con:

- le riunioni dei calendari che hai collegato,
- le attività in scadenza quel giorno e quelle posticipate nel giorno in cui tornano,
- i promemoria sul lavoro che hai passato ad altri,
- le promesse con una data,
- [viaggi ed eventi](calendar.md#trips-and-events) provenienti dalle email di prenotazioni e biglietti.

Una riunione presente in due calendari viene mostrata una sola volta. Un calendario condiviso con te mostra gli eventi di chi l’ha condiviso in tono attenuato e con il suo nome; da questi eventi non vengono mai create attività. Gli eventi che durano tutto il giorno o più giorni sono mostrati come eventi di un’intera giornata, in ogni giorno interessato. In Agenda, un viaggio compare per primo in ciascuno dei suoi giorni; in Settimana e Mese è mostrato come un’unica fascia che li attraversa, per esempio «Viaggio a Lisbona».

Un piano concordato insieme è un’unica promessa, contrassegnata da «Con» e dal nome dell’altra persona. Se una promessa riguarda una riunione di quel giorno con la stessa persona, compare sulla riga della riunione.

**In ritardo** compare per primo. Una riunione con un’attività ancora aperta mostra il relativo stato: **Preparazione pronta**, **In preparazione** mentre The Machine ci lavora, oppure **Attività**. Un’attività che sembra completata (perché hai già risposto o perché l’esecuzione l’ha trovata completata) non viene mostrata come **Scadenza**.

## Agenda, settimana o mese

- **Agenda** mostra ogni giorno. Scorri verso il basso per vedere i giorni successivi, oppure verso l’alto (o seleziona **Mostra giorni precedenti**) per quelli precedenti. Torna indietro fino a una settimana prima di aver collegato il calendario; una riga in alto indica da quale giorno parte. Quando è disponibile la [cronologia](history.md), torna indietro di circa un anno.
- **Settimana** mostra una griglia dal lunedì alla domenica. Sul telefono mostra tre giorni.
- **Mese** mostra l’intero mese. Sul computer mostra fino a tre elementi al giorno; sul telefono mostra dei punti. Tocca un giorno per vedere l’elenco degli elementi.

**Oggi**, ‹ e › in alto ti permettono di spostarti tra le settimane o i mesi. La visualizzazione scelta viene ricordata su quel dispositivo.

Nella griglia settimanale, gli eventi che si svolgono allo stesso orario sono affiancati, ma restano leggibili. Gli altri sono indicati con **+N**; selezionalo per aprire quel giorno in Agenda.

## Aprire un elemento

Seleziona una riga per aprire la chat dell’attività, la promessa, il viaggio o l’evento, oppure la riunione. Una riunione che non puoi modificare qui, per esempio perché appartiene a un’altra persona o ha degli ospiti, mostra i suoi dettagli: quando, dove e chi partecipa. Le persone conosciute dal tuo Graph e le organizzazioni e i progetti a cui è associata la riunione sono collegamenti alle rispettive pagine. Se nell’invito non è indicato il nome di una persona, viene mostrato quello che le ha assegnato il tuo Graph, oppure il suo indirizzo.

Per una riunione con un’attività, seleziona la riga per aprire la riunione e la relativa etichetta (**Attività**, **Preparazione pronta**) per aprire l’attività. Sul telefono, apri la riunione e tocca l’attività sotto **Attività**.

**Apri in Google Calendar** (o **Apri in Outlook**) nel menu **⋮** in alto a destra apre l’elemento nell’app corrispondente. Aprirlo non apporta modifiche.

Una sala riunioni prenotata per una riunione compare sotto «Dove», mai come persona o nel tuo Graph.

Il link di una riunione è mostrato con il nome del servizio, per esempio Zoom, Google Meet o Teams, oppure come **Videochiamata**. Apri la riunione per partecipare.

I file allegati a un invito di Google Calendar compaiono sotto **File**; ognuno è un link alla propria posizione. La tua Machine conserva solo il titolo e il link, mai il file.

## Viaggi ed eventi

Quando nella tua posta arriva una prenotazione per un volo, un hotel, una casa vacanze, un treno, un autobus, un traghetto, un’auto a noleggio, un taxi o un parcheggio in aeroporto, la tua Machine la aggiunge a un viaggio. Le prenotazioni dello stesso itinerario vengono raccolte in un unico viaggio, da qualsiasi casella di posta: il treno per l’aeroporto, i voli, l’auto, il soggiorno e il viaggio di ritorno. Le prenotazioni vengono raggruppate quando le loro date si sovrappongono o quando una inizia nel giorno in cui termina l’altra.

Il viaggio è mostrato come un’unica fascia che attraversa i suoi giorni. Aprilo per vedere ogni prenotazione in ordine cronologico, con orari, indirizzo, codice di prenotazione e posto.

I biglietti per un concerto, una partita, un festival o una conferenza creano un evento, uno per ciascun evento, con luogo, codice di prenotazione, posto e numero di biglietti. Un secondo ordine per lo stesso evento viene aggiunto allo stesso evento. Un evento prenotato nella casella di posta di lavoro è contrassegnato come Lavoro, altrimenti come Personale. I biglietti per qualcosa che si svolge durante un viaggio vengono aggiunti al viaggio.

Per un viaggio futuro, la tua Machine indica cosa manca, per esempio **Nessun alloggio prenotato per 2 notti**, oppure che non è stato prenotato nulla per andare dall’aeroporto all’hotel. Queste righe sono mostrate in tono attenuato e contrassegnate con **Nessuna prenotazione**. Se un viaggio non prevede alcun soggiorno, non viene indicato nulla sulle notti.

- Ogni riga indica da chi proviene la prenotazione, per esempio **Da Example Tickets**, e apre l’email corrispondente.
- Se dall’email è stata creata un’attività, per esempio per pagare i biglietti, seleziona **Apri l’attività** per visualizzarla.
- Se una prenotazione viene modificata, la relativa riga si aggiorna; se viene annullata, scompare. Quando tutte le prenotazioni vengono annullate, scompare anche il viaggio o l’evento.
- Una prenotazione per un’altra persona, come il volo di un collega inoltrato a te, non viene aggiunta ai tuoi viaggi.

La maggior parte delle conferme contiene i dettagli in un formato che la tua Machine può leggere senza IA. Se una conferma è in un formato che non riesce a leggere, per esempio un’email inoltrata o proveniente da un piccolo sito di prenotazioni, il tuo [modello](model.md) legge l’email in background, alcune alla volta, e si ferma quando ti avvicini al limite di utilizzo. Quando è disponibile la [cronologia](history.md), le email di prenotazione dell’anno incluso nella cronologia conservata dalla tua Machine vengono lette in background.

## Note e trascrizione delle riunioni

I dettagli di una riunione sono divisi in due parti. **Note** contiene il riepilogo, le decisioni e le attività da svolgere. **Trascrizione** riporta parola per parola ciò che è stato detto. All’inizio è chiusa e ne viene mostrata la durata; seleziona **Mostra** per aprirla.

Se non si caricano, la riunione riprova automaticamente per circa mezzo minuto. Dopo, tocca **Riprova**.

Per ognuna sono disponibili **Aggiungi note** o **Aggiungi trascrizione**, **Carica file** per un file Markdown o di testo, **Modifica** e **Rimuovi** (tocca due volte). Quello che aggiungi a una resta lì. Per una riunione che puoi modificare, seleziona **Note** sotto il modulo per aprirle.

Se hai collegato [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), le note del servizio compaiono in Note e la trascrizione in Trascrizione, contrassegnate rispettivamente con **Da Zoom**, **Da Google Meet**, **Da Teams**, **Da Granola**, **Da Fireflies** o **Da Notion**. Non sostituiscono mai quello che hai aggiunto: se sono presenti entrambi, vengono mostrati entrambi.

Le note possono anche arrivare dall’evento della riunione nel calendario, essere aggiunte dopo l’inizio oppure essere inviate via email da Zoom o Gemini. Al termine della riunione, The Machine crea attività da queste note solo per i passaggi successivi chiari. Se le stesse note arrivano in due modi, viene creata un’unica attività, la cui origine è la riunione: «Origine: note di» seguito dalla riunione.

Anche le promesse fatte per te durante una riunione vengono conteggiate, comprese quelle nelle note che ti inoltra un collega. Vengono prima verificate due situazioni: qualcuno con cui non hai mai avuto a che fare afferma che hai accettato un lavoro gratuito, un prezzo più basso o un pagamento; oppure ti viene chiesto di inviare qualcosa a un indirizzo che non hai mai usato.

Quando arrivano le note o la trascrizione di una riunione, The Machine scrive automaticamente le proprie note, contrassegnate con **The Machine, con contesto**. Compaiono accanto alle tue e a quelle dell’app, senza sostituirle.

Contengono un breve riepilogo, le decisioni e le attività da svolgere, con l’indicazione di chi deve occuparsene, nella lingua della riunione. Includono anche una o due sezioni specifiche per il tipo di riunione, come le obiezioni durante una chiamata di vendita. Per individuare correttamente nomi e ruoli, la tua assistente legge la trascrizione (o, in mancanza, le note dell’app), controlla chi è stato invitato secondo il tuo Graph, le riunioni precedenti con quelle persone e le promesse ancora aperte.

I nomi trascritti in modo errato vengono sostituiti con quelli presenti nel tuo Graph. Se non è sicura, lo indica, per esempio: «Dentrion (probabilmente Deltrian)». Ai partecipanti non identificati viene assegnato un nome solo quando è chiaro chi siano. Se durante la riunione viene indicata l’organizzazione o la mansione di una persona, l’informazione compare sotto **Persone** e viene aggiunta al tuo Graph.

**Verificato rispetto alla presentazione** elenca numeri, nomi o fatti citati durante la riunione che non corrispondono a quanto riportato in un file condiviso. La verifica riguarda i file inviati via email agli ospiti in prossimità della riunione e i tuoi documenti pertinenti, disponibili in [Docs](docs.md), [Notion](notion.md) o [Obsidian](obsidian.md). Sono indicati i nomi dei file verificati.

La verifica viene eseguita una volta per riunione, con il modello in background meno costoso e nel rispetto dei tuoi limiti di utilizzo. Durante la scrittura, la riunione mostra **Sto scrivendo le note…**. Se non è stato possibile completarla, è disponibile **Riprova**.

Puoi anche chiedere a The Machine di aggiungere note e trascrizioni. Per esempio, chiedi in un’attività: «aggiungi questa trascrizione alla riunione del consiglio di oggi». Una trascrizione viene aggiunta in Trascrizione e un riepilogo in Note. Nel Calendario, una riunione con note o trascrizione mostra **Note** o **Trascrizione**.

The Machine legge entrambe per individuare le attività successive della riunione. Sono classificate come Lavoro o Personale, come la riunione, e vengono condivise con il tuo team solo se lo è anche la riunione.

Puoi aprire una riunione con questi dettagli da qualsiasi punto in cui la trovi: nella cronologia, nei risultati di una ricerca nei messaggi o come origine di un’attività. **Invito originale** nel menu **⋮** in alto a destra mostra l’invito ricevuto. Sul telefono si apre in una schermata dedicata: tocca **Indietro** in alto a sinistra o il tasto Indietro del telefono per tornare alla schermata precedente.

## Aggiungere o modificare un evento

Da qui puoi modificare il tuo calendario Google. Outlook e gli altri calendari sono di sola lettura. **Nuovo evento** ne aggiunge uno (sul telefono, lo trovi sotto **+** nella barra superiore): scegli il calendario, un titolo e un orario. Seleziona un evento senza ospiti in quel calendario per modificarlo o **Elimina** per cancellarlo (tocca due volte).

**Dove** suggerisce luoghi mentre scrivi: prima quelli che hai già usato e le tue organizzazioni, poi gli indirizzi di [OpenStreetMap](https://www.openstreetmap.org), una mappa gratuita. Per cercare vengono inviate solo le parole che scrivi. Scegli un suggerimento o lascia il testo che hai inserito.

**Invita** aggiunge persone dal tuo Graph o qualsiasi indirizzo email. Questa opzione è disponibile solo nel tuo calendario. I partecipanti che riceveranno l’invito sono elencati sopra il pulsante, che indica quanti sono: **Aggiungi e invita 2**. Google invia gli inviti solo quando tocchi il pulsante. Senza ospiti, nessuno riceve inviti o aggiornamenti.

Un’attività può anche proporti una modifica, per esempio aggiungere un ritiro. Mostra esattamente cosa cambierà; la modifica viene effettuata solo quando selezioni **Aggiungi**, **Salva** o **Elimina**.

Non hai ancora riunioni? Se non hai collegato un calendario, **Collega il tuo calendario** apre Connessioni: collega [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) o [un altro calendario](other-calendars.md).

## Conflitti con l’altro calendario

Quando una riunione di lavoro si sovrappone a qualcosa nel tuo calendario personale, o viceversa, The Machine crea un’attività relativa all’evento più recente. Può preparare un breve messaggio per spostarlo oppure proporti di rifiutare l’invito. Non viene inviato nulla finché non approvi.

Se un evento si sovrappone a più elementi, viene creata un’unica attività per quell’evento. Se si verifica una nuova sovrapposizione mentre l’attività è aperta, viene aggiunta a essa. Una volta completata o scartata, l’attività viene ricreata solo se in seguito viene creata o modificata una riunione.

Gli eventi di un’intera giornata, con stato libero o provvisorio non vengono conteggiati, e ogni conflitto viene segnalato una sola volta. Non vengono conteggiati nemmeno il luogo di lavoro, il tempo di concentrazione e lo stato «Fuori sede» di Google. Lo stesso vale per un blocco creato da te che contiene altre riunioni, per esempio una giornata in ufficio: possono sovrapporsi solo le riunioni al suo interno. Un blocco senza altri partecipanti e senza riunioni, come un volo, può invece sovrapporsi a un evento con altri partecipanti.

Un’attività di Lavoro indica solo che c’è un conflitto, così il tuo team non vede mai l’evento personale. Solo tu puoi vedere con cosa si sovrappone: i primi due elementi e poi il numero di quelli rimanenti. Un’attività su cui non hai fatto nulla si chiude automaticamente se il conflitto riguarda un’altra attività o se in realtà non c’era alcun conflitto.

## Preparati per le riunioni

Prima di una riunione con persone esterne alla tua azienda, The Machine crea un’attività: **Preparazione per** la riunione. È un breve briefing:

- **Chi:** chi sono, secondo il tuo Graph, con informazioni sul loro percorso professionale quando disponibili.
- **Organizzazione:** cosa fa la loro azienda, per chi e a quale prezzo, se pertinente alla riunione.
- **Finora:** cosa avete discusso, chiesto e offerto, e a che punto siete. Dopo la riunione, quei messaggi diventano le fonti dell’attività.
- **Concordato in precedenza:**, **Modifiche da allora:** e **Ancora aperto:** i risultati delle riunioni precedenti con le stesse persone, con per ogni riga la riunione o il messaggio da cui proviene.
- **Promesse aperte:** quello che tu o loro dovete ancora fare, in base alle promesse sulla tua Machine.
- **Questioni aperte:** quello che è ancora senza risposta.
- **Da decidere o portare:** cosa definire o portare e cosa probabilmente interesserà agli altri partecipanti.

Il briefing arriva la mattina di un giorno lavorativo: il giorno della riunione se è nel pomeriggio, altrimenti il giorno lavorativo precedente. È pensato per essere consultato: quando lo hai letto, seleziona **Fatto**. Una promessa o una domanda che richiede un’azione diventa un’attività a sé.

Fai una domanda sulla riunione nella relativa chat o aggiungi quello che sai: The Machine risponde o integra la tua nota nel briefing, per esempio sotto **Da decidere o portare**, e ne tiene conto. Dal briefing non viene inviato nulla.

**Esercitati con questa riunione** è una funzionalità in anteprima e disattivata per impostazione predefinita. Per attivarla, imposta `meeting_practice` nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Una volta attivata, se un briefing di Lavoro contiene informazioni precedenti e qualcosa da definire, seleziona **Esercitati con questa riunione**. Se vuoi, aggiungi un obiettivo. Scrivi o usa il microfono, controlla il testo, poi tocca **Rispondi**. Una simulazione ti pone fino a tre domande basate sul briefing e sulle tue risposte. Non sa cosa pensano i partecipanti. Se è disponibile una voce locale, può leggere le domande ad alta voce dopo che hai usato il microfono.

Quando [Conversazione dal vivo](talk-live.md) è configurato, seleziona **Esercitati a voce** per provare ad alta voce. La controparte simulata parla per prima e reagisce a quello che dici, per un massimo di 10 minuti. Le sue battute sono contrassegnate come **Simulazione**. Nulla di ciò che dici viene conservato nella chat dell’attività.

Dopo aver risposto, seleziona **Ricevi feedback** per ricevere un’occasione mancata e una risposta migliore, se il briefing contiene abbastanza informazioni. L’esercitazione usa il tuo modello e le impostazioni di input vocale. Non può approvare nulla, inviare messaggi, fare promesse o insegnare a The Machine. Chiudi l’esercitazione per scartarla. Per conservare le modifiche, usa la chat normale.

Le riunioni precedenti vengono considerate se hanno in comune una persona esterna, indipendentemente dal titolo della riunione o dall’indirizzo usato. The Machine legge le note disponibili sulla tua Machine: le tue, quelle dell’app per riunioni o quelle che ti sono arrivate via email. In mancanza, legge la trascrizione o le note nell’evento del calendario. Le note più recenti hanno più peso; se un punto è stato risolto in seguito, non viene più mostrato come aperto.

Vengono considerate anche le note e i messaggi della [Storico](history.md), così il briefing può includere riunioni precedenti al tuo inizio.

Un briefing di Lavoro non legge note personali né contenuti provenienti dalla Machine di un’altra persona. Il testo resta tuo: non viene incluso in un passaggio e non può essere inviato per una revisione. Se non ci sono note, queste righe non compaiono.

Il briefing usa le informazioni già presenti sulla tua Machine. Per una prima riunione con una persona di un’azienda, legge anche la pagina iniziale del sito web dell’azienda.

Inoltre, cerca brevemente sul web il nome della persona e dell’azienda. Usa il provider di ricerca configurato in OpenClaw oppure, se non è disponibile, il tuo accesso a ChatGPT o Claude, usando una piccola parte del relativo piano. Se hai una chiave API di OpenAI o usi un altro modello e non hai configurato un provider, non viene effettuata alcuna ricerca. Per disattivare solo la ricerca tramite accesso, imposta `meeting_prep_signin_search` su `false` in `config.json`.

La ricerca riceve solo il nome pubblico della persona, il nome dell’azienda e il sito web, mai i tuoi messaggi. I risultati includono un link e vengono riutilizzati per 30 giorni. Con ChatGPT, il modello indica il link ma non verifica le informazioni: aprilo prima di farci affidamento. La chat dell’attività mostra **Ha cercato sul web**.

Così, anche per una prima riunione a cui hai accettato di partecipare, puoi ricevere un briefing prima ancora di aver scambiato una parola: cosa fa l’azienda, cosa significa per te e, se disponibile, chi è la persona. Se hai solo il nome, vengono conservate le informazioni trovate dalla ricerca solo quando indicano una sola persona. Se **Cerca i contatti di lavoro** è disattivato (Impostazioni, Sicurezza), non vengono cercati né consultati contatti.

Per una riunione ricorrente viene creato un briefing solo se dall’ultima riunione è successo qualcosa: è arrivato un messaggio, ci sono nuove note o è stata fatta una promessa. Il briefing indica le novità, non ripete quello precedente. Viene creato dopo la fine della riunione precedente, per un massimo di due riunioni ricorrenti al giorno.

Una riunione con solo il tuo team riceve un briefing solo se le note precedenti della stessa serie (o con lo stesso titolo e almeno una persona in comune) indicano qualcosa che ti riguarda: un tuo passaggio ancora da fare, una domanda per te, una decisione ancora da prendere o una promessa che hai fatto. I passaggi che spettano solo ai colleghi non generano un briefing. The Machine non cerca informazioni sui tuoi colleghi; quando possibile, il briefing arriva la mattina della riunione.

Se non c’è nulla di utile da dire, non viene creata un’attività. Le riunioni personali e quelle rifiutate non ne generano. Se una riunione viene spostata, la relativa attività resta invariata e viene aggiornata con il nuovo orario. Un’attività scartata non ricompare e quella di una riunione annullata si chiude automaticamente.

Quando un aggiornamento modifica il contenuto di un briefing, i briefing delle riunioni ancora future vengono riscritti una sola volta con le nuove informazioni. Titolo, fonti e posizione nell’elenco non cambiano. Un briefing che hai modificato, posticipato o chiuso resta com’è; lo stesso vale per quello di una riunione che sta per iniziare, entro pochi minuti.

I dettagli della riunione mostrano la relativa attività sotto **Attività**, a un tocco dalla chat.
