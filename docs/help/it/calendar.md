---
title: Calendario
area: calendar
summary: La settimana che ti aspetta, in un solo posto: riunioni, attività in scadenza, attività posticipate e promesse.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 20ceba23bd9a451f
---
## Cosa mostra

I tuoi giorni da oggi in poi, con:

- le riunioni dei calendari che hai collegato,
- le attività in scadenza quel giorno e quelle posticipate, nel giorno in cui tornano,
- i controlli sulle attività che hai passato ad altri,
- le promesse con una data,
- [viaggi ed eventi](calendar.md#trips-and-events) delle prenotazioni e dei biglietti ricevuti via email.

Una riunione presente in due calendari compare una volta sola. Un calendario condiviso da qualcuno mostra i suoi eventi attenuati, con il suo nome; non genera mai un’attività. Gli eventi di un’intera giornata e quelli di più giorni sono mostrati come eventi di un’intera giornata, per ciascun giorno che coprono. In Agenda, un viaggio compare per primo in ciascuno dei suoi giorni; in Settimana e Mese, compare come un’unica fascia che copre tutti i giorni, ad esempio «Viaggio a Lisbona».

Un piano concordato insieme è una sola promessa, contrassegnata da «Con» e dal nome dell’altra persona. Se una promessa riguarda una riunione di quel giorno con la stessa persona, compare sulla riga della riunione.

**In ritardo** compare per primo. Una riunione con un’attività ancora aperta mostra lo stato: **Preparazione pronta**, **In preparazione** o **Attività**. Un’attività che sembra completata, perché hai già risposto o perché la sua elaborazione l’ha contrassegnata come completata, non compare tra le attività con **Scadenza**.

## Agenda, settimana o mese

- **Agenda** elenca ogni giorno. Scorri verso il basso per vedere i giorni successivi, oppure verso l’alto (o tocca **Mostra giorni precedenti**) per quelli precedenti. Torna indietro fino a una settimana prima di quando hai collegato il calendario e mostra in alto da quale giorno parte. Quando è disponibile la [cronologia](history.md), torna indietro di circa un anno.
- **Settimana** mostra una griglia, da lunedì a domenica. Sul telefono mostra tre giorni.
- **Mese** mostra tutto il mese. Sul computer mostra fino a tre elementi al giorno; sul telefono mostra dei punti. Tocca un giorno per vedere l’elenco dei suoi elementi.

**Oggi**, ‹ e › in alto ti permettono di spostarti tra le settimane o i mesi. La visualizzazione che scegli viene ricordata su quel dispositivo.

Nella griglia settimanale, gli eventi allo stesso orario sono affiancati e restano leggibili. Gli altri sono raggruppati sotto **+N**. Toccandolo, si apre quel giorno nell’agenda.

## Aprire un elemento

Seleziona una riga per aprire la chat dell’attività, la promessa, il viaggio o l’evento, oppure la riunione. Per una riunione che non puoi modificare qui, ad esempio quella di qualcun altro o una con ospiti, vengono mostrati i dettagli: quando, dove e chi. Le persone che il tuo Graph conosce, le organizzazioni e i progetti a cui è associata la riunione sono link alle rispettive pagine. Se nell’invito non è indicato il nome di una persona, viene mostrato quello che il tuo Graph le ha assegnato, se disponibile; altrimenti, il suo indirizzo.

**Apri in Google Calendar** (o **Apri in Outlook**) nel menu **⋮** in alto a destra apre l’elemento nell’app corrispondente. Aprirlo non modifica nulla.

Una sala riunioni prenotata per un incontro compare sotto «Dove», mai come persona o nel tuo Graph.

Un link per partecipare a una riunione mostra il servizio corrispondente, ad esempio Zoom, Google Meet o Teams, oppure **Videochiamata**. Apri la riunione per partecipare.

I file allegati a un invito di Google Calendar compaiono sotto **File**. Ognuno è un link alla posizione in cui si trova. La tua Machine conserva solo il titolo e il link, mai il file.

## Viaggi ed eventi

Quando ricevi un’email di prenotazione per un volo, un hotel, una casa vacanze, un treno, un autobus, un traghetto, un’auto a noleggio, un taxi o un parcheggio in aeroporto, la tua Machine la aggiunge a un viaggio. Le prenotazioni dello stesso itinerario vengono raggruppate in un unico viaggio, da qualsiasi casella email: il treno per l’aeroporto, i voli, l’auto, il soggiorno e il viaggio di ritorno. Le prenotazioni vengono raggruppate se i giorni si sovrappongono o se una termina quando inizia l’altra.

Il viaggio compare come un’unica fascia che copre tutti i suoi giorni. Aprilo per vedere ogni prenotazione in ordine cronologico, con orari, indirizzo, codice di prenotazione e posto.

I biglietti per un concerto, una partita, un festival o una conferenza creano un evento, uno per ogni evento, con il luogo, il codice di prenotazione, il posto e il numero di biglietti. Un secondo ordine per lo stesso evento viene aggiunto allo stesso elemento. Un evento prenotato nella casella email di lavoro è di lavoro, altrimenti è personale. I biglietti per un evento durante un viaggio vengono aggiunti al viaggio.

Se un viaggio deve ancora iniziare, la tua Machine segnala cosa manca, ad esempio **Nessun alloggio prenotato per 2 notti** o l’assenza di una prenotazione dall’aeroporto all’hotel. Queste righe sono attenuate e contrassegnate come **Nessuna prenotazione**. Se il viaggio non prevede pernottamenti, non viene segnalato nulla sulle notti.

- Ogni riga indica da chi proviene la prenotazione, ad esempio **Da Example Tickets**, e apre l’email corrispondente.
- Se dall’email è stata creata un’attività, ad esempio per pagare i biglietti, **Apri l’attività** la mostra.
- Se una prenotazione cambia, la relativa riga viene aggiornata; se viene annullata, viene rimossa. Quando tutte le prenotazioni sono annullate, anche il viaggio o l’evento viene rimosso.
- Una prenotazione per qualcun altro, ad esempio il volo di un collega che ti è stato inoltrato, non viene aggiunta ai tuoi viaggi.

La maggior parte delle conferme include i dettagli in un formato che la tua Machine può leggere senza IA. Se una conferma non è in questo formato, ad esempio un’email inoltrata o proveniente da un piccolo sito di prenotazioni, il tuo [modello](model.md) legge l’email in background, poche alla volta, e aspetta se sei vicino al limite di utilizzo. Le email di prenotazione dell’anno di [cronologia](history.md) conservato dalla tua Machine vengono lette in background quando la cronologia è disponibile.

## Note e trascrizione delle riunioni

I dettagli di una riunione sono divisi in due parti. **Note** è il riepilogo, con decisioni e attività da svolgere. **Trascrizione** riporta parola per parola quello che è stato detto. All’inizio è chiusa e mostra la durata; **Mostra** la apre.

Se non si caricano, la riunione riprova automaticamente per circa mezzo minuto. Poi tocca **Riprova**.

Note e trascrizione hanno ciascuna le proprie opzioni **Aggiungi note** o **Aggiungi trascrizione**, **Carica file** per un file Markdown o di testo, **Modifica** e **Rimuovi** (tocca due volte). I contenuti aggiunti a una sezione restano lì. In una riunione che puoi modificare, apri **Note** sotto al modulo per visualizzarle.

Se hai collegato [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), le relative note compaiono in Note e la trascrizione in Trascrizione, contrassegnate come **Da Zoom**, **Da Google Meet**, **Da Teams**, **Da Granola**, **Da Fireflies** o **Da Notion**. Non sostituiscono mai quello che hai aggiunto tu: se sono presenti entrambi, vengono mostrati entrambi.

Le note possono anche essere aggiunte all’evento della riunione nel calendario dopo il suo inizio, oppure arrivare via email da Zoom o Gemini. Quando la riunione termina, The Machine crea attività da quelle note solo per i passaggi successivi chiaramente definiti. Se le stesse note arrivano in due modi, viene creata una sola attività, con la riunione come origine: «Origine: note di» seguito dalla riunione.

Anche le promesse fatte per te durante una riunione vengono considerate, incluse quelle nelle note che un collega ti inoltra. Alcune situazioni vengono prima verificate: se qualcuno con cui non hai mai avuto a che fare dice che hai accettato un lavoro non pagato, uno sconto o un pagamento; oppure se ti viene chiesto di inviare qualcosa a un indirizzo che non hai mai usato.

Quando arrivano le note o la trascrizione di una riunione, The Machine scrive automaticamente le proprie note, contrassegnate come **The Machine, con contesto**. Compaiono accanto alle tue e a quelle dell’app, senza sostituirle.

Includono un breve riepilogo, le decisioni e le attività con l’indicazione di chi deve svolgerle, nella lingua della riunione, oltre a una o due sezioni utili per quel tipo di riunione, ad esempio le obiezioni durante una chiamata commerciale. Per identificare correttamente nomi e ruoli, la tua assistente legge la trascrizione (oppure le note dell’app), gli invitati come risultano dal tuo Graph, le riunioni precedenti con loro e le promesse ancora aperte.

I nomi interpretati male nella trascrizione vengono corretti in base a quelli del tuo Graph. Se non è sicura, lo dice: «Dentrion (probabilmente Deltrian)». Ai partecipanti non identificati viene assegnato un nome solo quando è chiaro chi sono. Il ruolo o l’organizzazione di una persona, se menzionati durante la riunione, compaiono sotto **Persone** e vengono aggiunti al tuo Graph.

**Verificato rispetto alla presentazione** elenca numeri, nomi o fatti citati nella riunione che non corrispondono a quanto indicato in un file condiviso. La tua assistente controlla i file inviati via email agli ospiti in prossimità della riunione e i tuoi documenti pertinenti, da [Docs](docs.md), [Notion](notion.md) o [Obsidian](obsidian.md). Indica i file controllati.

La verifica viene eseguita una volta per riunione, con il tuo modello in background più economico e nel rispetto dei limiti di utilizzo. Mentre scrive, la riunione mostra **Sto scrivendo le note…**. Se non è riuscita, compare **Riprova**.

Può aggiungerle anche The Machine. Chiediglielo in un’attività, ad esempio «aggiungi questa trascrizione alla riunione del consiglio di oggi». Una trascrizione viene aggiunta in Trascrizione, un riepilogo in Note. Nel Calendario, una riunione con note o trascrizione mostra **Note** o **Trascrizione**.

The Machine legge entrambe per individuare le attività successive alla riunione. Sono di lavoro o personali come la riunione e vengono condivise con il team solo se lo è anche la riunione.

La riunione si apre con questi dettagli ovunque la trovi: nella cronologia, nei risultati di una ricerca nei messaggi o come origine di un’attività. **Invito originale** nel menu **⋮** in alto a destra mostra l’invito così come è arrivato. Sul telefono si apre in una schermata a sé: tocca **Indietro** in alto a sinistra, oppure il tasto Indietro del telefono, per tornare alla schermata precedente.

## Aggiungere o modificare un evento

Da qui puoi modificare il tuo calendario Google. Outlook e gli altri calendari sono di sola lettura. **Nuovo evento** ne aggiunge uno (sul telefono si trova sotto **+** nella barra superiore): scegli il calendario, un titolo e un orario. Seleziona un evento senza ospiti in quel calendario per modificarlo o **Elimina**rlo (tocca due volte).

**Dove** suggerisce dei luoghi mentre scrivi: prima quelli che hai usato in precedenza e le tue organizzazioni, poi gli indirizzi di [OpenStreetMap](https://www.openstreetmap.org), una mappa gratuita. Per cercarli vengono inviate solo le parole che scrivi. Scegli un suggerimento o lascia il testo che hai inserito.

**Invita** aggiunge persone dal tuo Graph o qualsiasi indirizzo email. Questa opzione è disponibile solo nel tuo calendario. I destinatari dell’invito sono elencati sopra il pulsante, che indica anche quanti sono: **Aggiungi e invita 2**. Google invia gli inviti quando tocchi il pulsante, non prima. Se non ci sono ospiti, nessuno riceve un invito o un aggiornamento.

Anche un’attività può proporre una modifica, ad esempio aggiungere un ritiro. Mostra esattamente cosa cambierà e la modifica viene applicata solo quando tocchi **Aggiungi**, **Salva** o **Elimina**.

Non hai ancora riunioni? Se non hai collegato un calendario, **Collega il tuo calendario** apre Connessioni: collega [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) o [un altro calendario](other-calendars.md).

## Conflitti con l’altro calendario

Quando una riunione di lavoro si sovrappone a qualcosa nel tuo calendario personale, o viceversa, The Machine crea un’attività sulla più recente delle due. Può preparare un breve messaggio per spostarla o proporti di rifiutare l’invito. Non viene inviato nulla finché non approvi.

Se un evento si sovrappone a più elementi, viene creata una sola attività, relativa a quell’evento. Se si verifica una nuova sovrapposizione mentre l’attività è aperta, viene aggiunta alla stessa. Una volta completata o scartata, ricompare solo se in seguito viene creata o modificata una riunione.

Gli eventi di un’intera giornata, quelli in cui risulti libero e quelli provvisori non vengono considerati. Ogni conflitto viene segnalato una sola volta. Non vengono considerati nemmeno il luogo di lavoro, il tempo di concentrazione e l’indicazione «Fuori ufficio» di Google. Lo stesso vale per un blocco che hai creato tu e che contiene altre riunioni, ad esempio una giornata in ufficio: possono entrare in conflitto solo le riunioni al suo interno. Un blocco senza altre persone e senza riunioni, come un volo, può invece entrare in conflitto con un evento a cui partecipano altre persone.

Un’attività di lavoro indica solo che c’è un conflitto, così il team non vede mai l’evento personale. Solo tu puoi vedere con cosa è in conflitto: i primi due elementi e il numero di quelli successivi. Un’attività su cui non hai fatto nulla si chiude automaticamente quando il conflitto riguarda un’altra attività o non esisteva davvero.

## Preparazione alle riunioni

Prima di una riunione con persone esterne alla tua azienda, The Machine crea un’attività: **Preparazione per** la riunione. È un breve briefing:

- **Chi:** chi sono, in base al tuo Graph, con informazioni sul loro percorso quando disponibili.
- **Organizzazione:** di cosa si occupa la loro azienda, per chi e a quale prezzo, se sono informazioni pertinenti alla riunione.
- **Finora:** cosa avete discusso, chiesto e offerto, e a che punto siete. Dopo la riunione, quei messaggi diventano le fonti dell’attività.
- **Concordato in precedenza:**, **Modificato da allora:** e **Ancora aperto:** i risultati delle riunioni precedenti con le stesse persone, con l’indicazione della riunione o del messaggio da cui proviene ogni elemento.
- **Promesse aperte:** quello che tu o loro dovete ancora fare, in base alle promesse sulla tua Machine.
- **Domande aperte:** quello a cui non avete ancora risposto.
- **Da decidere o portare:** cosa definire o portare con te e cosa probabilmente sarà importante per loro.

L’attività arriva la mattina di un giorno lavorativo: il giorno stesso se la riunione è nel pomeriggio, altrimenti il giorno lavorativo precedente. È un’attività da leggere: tocca **Fatto** quando l’hai letta. Una promessa o una domanda che richiede un’azione ha una propria attività.

Fai una domanda nella chat della riunione o aggiungi quello che sai: The Machine ti risponde o integra la tua nota nel briefing, ad esempio in **Da decidere o portare**, e ne tiene conto. Dal briefing non viene inviato nulla.

Vengono considerate le riunioni precedenti a cui ha partecipato almeno una persona esterna presente anche nella riunione attuale, indipendentemente dal titolo o dall’indirizzo usato. La tua Machine legge le note disponibili: le tue, quelle dell’app per riunioni o quelle ricevute via email; in mancanza, legge la trascrizione o le note nell’evento del calendario. Le note più recenti hanno più peso e un punto risolto in seguito non viene più mostrato come aperto.

Vengono considerate anche note e messaggi della [Storico](history.md), così il briefing può includere riunioni precedenti a quando hai iniziato a usare il servizio.

Un briefing di lavoro non legge note personali né contenuti della Machine di qualcun altro. Il testo resta con te: non viene incluso in un passaggio e non può essere inviato per una revisione. Se non ci sono note, queste sezioni non compaiono.

Il briefing usa le informazioni già presenti sulla tua Machine. Per una prima riunione con una persona di un’azienda, legge anche la pagina iniziale del sito web dell’azienda.

Fa anche una breve ricerca sul web usando il nome della persona e dell’azienda. Usa il provider di ricerca configurato in OpenClaw oppure, se non c’è, il tuo account ChatGPT o Claude; in quest’ultimo caso usa una piccola parte del piano. Se non hai un provider e usi una chiave API di OpenAI o un altro modello, non viene fatta alcuna ricerca. Per disattivare solo la ricerca tramite account, imposta `meeting_prep_signin_search` su `false` in `config.json`.

Alla ricerca vengono inviati solo il nome pubblico della persona, il nome dell’azienda e il sito web, mai i tuoi messaggi. I risultati sono accompagnati da un link e vengono riutilizzati per 30 giorni. Con ChatGPT, il modello indica il link, ma le informazioni non vengono verificate: aprilo prima di fare affidamento su quanto riportato. La chat dell’attività mostra **Ha cercato sul web**.

Così una prima riunione a cui hai accettato di partecipare può avere un briefing prima ancora che vi siate scambiati una parola: di cosa si occupa l’azienda, cosa significa per te e, se disponibile, chi è la persona. Se hai solo il nome, vengono mantenute le informazioni trovate dalla ricerca solo se rimandano a una sola persona. Se **Cerca i contatti di lavoro** è disattivato (Impostazioni, Sicurezza), non viene cercato né consultato nulla.

Per una riunione ricorrente viene creato un briefing solo se c’è qualcosa di nuovo dall’ultima volta: un messaggio, delle note o una promessa. Il briefing indica le novità, non ripete quello precedente. Arriva dopo la fine della riunione precedente, per un massimo di due riunioni ricorrenti al giorno.

Una riunione con solo il tuo team ha un briefing solo se le note precedenti della stessa serie (o con lo stesso titolo, se almeno una persona presente era a entrambe) includono qualcosa che ti riguarda: un’attività ancora aperta a tuo carico, una domanda per te, una decisione da prendere o una promessa che hai fatto. Le attività dovute solo dai colleghi non generano un briefing. Non cerca informazioni sui colleghi e, se possibile, arriva la mattina stessa della riunione.

Se non c’è nulla di utile da dire, non viene creata un’attività. Le riunioni personali o rifiutate non ne generano. Se una riunione viene spostata, mantiene la stessa attività all’orario nuovo. Un’attività scartata non ricompare e quella di una riunione annullata si chiude automaticamente.

Se un aggiornamento modifica il contenuto di un briefing, quelli già aperti per riunioni future vengono riscritti una sola volta con le nuove informazioni. Titolo, fonti e posizione nell’elenco restano invariati. Un briefing che hai modificato, posticipato o chiuso non cambia; lo stesso vale per quello di una riunione che inizia tra pochi minuti.

I dettagli della riunione mostrano la relativa attività sotto **Attività**, a un tocco dalla sua chat.
