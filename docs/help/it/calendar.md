---
title: Calendario
area: calendar
summary: La settimana che ti aspetta, in un unico posto: riunioni, attività in scadenza, attività posticipate e promesse.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, machine/meetings/calendar_clashes.py, meeting_prep.py, meeting_rehearsal.py, trip_notes.py, event_notes.py, machine/meetings/bookings.py
order: 1
translated: 1c012dc82573c0b0
---
## Cosa mostra

I tuoi giorni a partire da oggi, con:

- le riunioni dei calendari che hai collegato,
- le attività in scadenza quel giorno e quelle posticipate, nel giorno in cui tornano,
- gli aggiornamenti sul lavoro che hai passato ad altri,
- le promesse con una data,
- [viaggi ed eventi](calendar.md#trips-and-events) ricavati dalle email di prenotazioni e biglietti.

Una riunione presente in due calendari viene mostrata una sola volta. Un calendario condiviso con te mostra gli eventi dell’altra persona in tono attenuato, con il suo nome; da questi eventi non vengono mai create attività. Gli eventi che durano tutto il giorno o più giorni sono mostrati come eventi di un’intera giornata in ciascun giorno interessato. In Agenda, un viaggio compare per primo in ciascuno dei suoi giorni; in Settimana e Mese compare come un’unica barra su quei giorni, per esempio «Viaggio a Lisbona».

Un piano concordato insieme è una sola promessa, contrassegnata da «Con» e dal nome dell’altra persona. Se una promessa riguarda una riunione di quel giorno con la stessa persona, compare nella riga della riunione.

**In ritardo** viene mostrato per primo. Una riunione con un’attività ancora aperta mostra il relativo stato: **Preparazione pronta**, **In preparazione** mentre The Machine ci lavora, oppure **Attività**. Un’attività che sembra completata, perché hai già risposto o perché la sua esecuzione l’ha trovata completata, non viene mostrata come **Scadenza**.

## Agenda, settimana o mese

- **Agenda** elenca i giorni uno per uno. Scorri verso il basso per vedere i giorni successivi oppure verso l’alto (o tocca **Mostra giorni precedenti**) per quelli passati. Torna indietro fino a una settimana prima di quando hai collegato il calendario; in alto compare una riga che indica da quale giorno. Una volta caricata la [cronologia](history.md), torna indietro di circa un anno.
- **Settimana** mostra una griglia dal lunedì alla domenica. Sul telefono mostra tre giorni.
- **Mese** mostra il mese intero. Su un computer sono visibili fino a tre elementi al giorno; sul telefono compaiono dei punti. Tocca un giorno per vedere gli elementi in programma.

**Oggi**, ‹ e › in alto permettono di spostarti tra le settimane o i mesi. La visualizzazione scelta viene ricordata su quel dispositivo.

Nella griglia settimanale, gli eventi allo stesso orario sono affiancati, ma restano leggibili. Gli altri sono indicati con **+N**. Tocca per aprire quel giorno in Agenda.

## Aprire un elemento

Fai clic su una riga per aprire la chat dell’attività, la promessa, il viaggio o l’evento, oppure la riunione. Una riunione che non puoi modificare qui, per esempio quella di un’altra persona o con invitati, mostra i dettagli: quando, dove e chi. Le persone che il tuo Graph conosce e le organizzazioni e i progetti associati alla riunione sono link alle rispettive pagine. Se l’invito non indica il nome di una persona, viene mostrato il nome che ha nel tuo Graph, se presente, altrimenti il suo indirizzo.

Per una riunione con un’attività, tocca la riga per aprire la riunione e la sua etichetta (**Attività**, **Preparazione pronta**) per aprire l’attività. Sul telefono, apri la riunione e tocca l’attività sotto **Attività**.

**Apri in Google Calendar** (o **Apri in Outlook**) nel menu **⋮** in alto a destra apre la riunione nell’app corrispondente. Visualizzarla non comporta modifiche.

Una sala riunioni prenotata per una riunione compare sotto il luogo, mai come persona o nel tuo Graph.

Il link di una riunione viene mostrato con il nome del servizio, per esempio Zoom, Google Meet o Teams, oppure come **Videochiamata**. Apri la riunione per partecipare.

I file allegati a un invito di Google Calendar compaiono sotto **File**. Ognuno è un link al file originale. La tua Machine conserva solo il titolo e il link, mai il file.

## Viaggi ed eventi

Quando ricevi un’email di prenotazione per un volo, un hotel, una casa vacanze, un treno, un autobus, un traghetto, un’auto a noleggio, un taxi o un parcheggio in aeroporto, la tua Machine la aggiunge a un viaggio. Le prenotazioni dello stesso itinerario vengono raggruppate in un unico viaggio, da qualsiasi casella di posta: il treno per l’aeroporto, i voli, l’auto, il soggiorno e il viaggio di ritorno. Le prenotazioni vengono raggruppate se i loro giorni si sovrappongono o se una inizia quando finisce l’altra.

Il viaggio compare come un’unica barra sui giorni interessati. Aprilo per vedere ogni prenotazione in ordine cronologico, con orari, indirizzo, codice di prenotazione e posto.

I biglietti per un concerto, una partita, un festival o una conferenza creano un evento, uno per ogni evento, con il luogo, il codice di prenotazione, il posto e il numero di biglietti. Un secondo ordine per lo stesso evento viene aggiunto a quello esistente. Un evento prenotato tramite la casella di posta di lavoro è di lavoro, altrimenti è personale. I biglietti per qualcosa che si svolge durante un viaggio vengono aggiunti al viaggio.

Per un viaggio futuro, la tua Machine indica cosa manca, per esempio **Nessun alloggio prenotato per 2 notti**, oppure che non hai prenotato nulla per andare dall’aeroporto all’hotel. Queste righe sono in tono attenuato e contrassegnate con **Nessuna prenotazione**. Se il viaggio non include alcun soggiorno, non vengono mostrate informazioni sulle notti.

- Ogni riga indica da chi proviene la prenotazione, per esempio **Da Example Tickets**, e apre l’email corrispondente.
- Se dall’email è stata creata un’attività, per esempio per pagare i biglietti, **Apri l’attività** la mostra.
- Se una prenotazione cambia, la relativa riga viene aggiornata; se viene annullata, viene rimossa. Quando tutte le prenotazioni sono annullate, viene rimosso anche il viaggio o l’evento.
- Le prenotazioni di altre persone, per esempio il volo di un collega che ti è stato inoltrato, non compaiono nei tuoi viaggi.

La maggior parte delle email di conferma include i dettagli in un formato che la tua Machine può leggere senza IA. Se non è così, per esempio per un’email inoltrata o un piccolo sito di prenotazioni, il tuo [modello](model.md) legge l’email in background, poche alla volta, e aspetta se ti stai avvicinando al limite di utilizzo. Una volta caricata la [cronologia](history.md), le email di prenotazione dell’anno incluso nella cronologia vengono lette in background.

## Note e trascrizione della riunione

I dettagli di una riunione hanno due parti. **Note** è il riepilogo: decisioni e attività da svolgere. **Trascrizione** riporta parola per parola quello che è stato detto. All’inizio è chiusa e mostra la durata; **Mostra** la apre.

Se non si caricano, la riunione riprova automaticamente per circa mezzo minuto. Dopo, tocca **Riprova**.

Note e trascrizione hanno ciascuna i propri comandi **Aggiungi note** o **Aggiungi trascrizione**, **Carica file** per un file Markdown o di testo, **Modifica** e **Rimuovi** (tocca due volte). I contenuti aggiunti a una parte restano lì. In una riunione che puoi modificare, **Note** sotto il modulo le apre.

Se hai collegato [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), le relative note compaiono in Note e la trascrizione in Trascrizione, contrassegnate con **Da Zoom**, **Da Google Meet**, **Da Teams**, **Da Granola**, **Da Fireflies** o **Da Notion**. Non sostituiscono mai quello che hai aggiunto tu: se sono presenti entrambi, vengono mostrati entrambi.

Le note possono arrivare anche dall’evento della riunione nel calendario, dopo che la riunione è iniziata, oppure via email da Zoom o Gemini. Quando la riunione finisce, The Machine crea attività dalle note solo se indicano chiaramente i prossimi passi. Se le stesse note arrivano da due fonti, viene creata una sola attività, con la riunione come origine: «Origine: note di» seguito dalla riunione.

Anche le promesse fatte per te durante una riunione vengono considerate, comprese quelle contenute nelle note che ti inoltra un collega. Vengono prima verificate due situazioni: una persona con cui non hai mai avuto a che fare dice che hai accettato di lavorare gratis, abbassare un prezzo o effettuare un pagamento; oppure ti viene chiesto di inviare qualcosa a un indirizzo che non hai mai usato.

Quando arrivano le note o la trascrizione di una riunione, The Machine prepara automaticamente le proprie note, contrassegnate con **The Machine, con contesto**. Sono mostrate accanto alle tue e a quelle dell’app, senza sostituirle.

Le note includono un breve riepilogo, le decisioni e le attività da svolgere con l’indicazione di chi se ne occupa, nella lingua della riunione. Aggiungono anche una o due sezioni adatte al tipo di riunione, come le obiezioni durante una chiamata commerciale. Per identificare correttamente nomi e ruoli, The Machine legge la trascrizione (o, se non c’è, le note dell’app), gli invitati così come li riconosce il tuo Graph, le riunioni precedenti con loro e le promesse ancora aperte.

I nomi che la trascrizione ha interpretato male vengono scritti come compaiono nel tuo Graph. Se non è sicura, lo dice: «Dentrion (probabilmente Deltrian)». A chi parla senza essere identificato viene assegnato un nome solo quando è chiaro di chi si tratta. Se durante la riunione viene detto il ruolo o l’organizzazione di qualcuno, l’informazione compare sotto **Persone** e viene aggiunta al tuo Graph.

**Verificato rispetto alla presentazione** elenca numeri, nomi o fatti citati durante la riunione che risultano diversi in un file condiviso. Controlla i file inviati via email agli invitati in prossimità della riunione e i tuoi documenti pertinenti, da [Docs](docs.md), [Notion](notion.md) o [Obsidian](obsidian.md). Indica i file verificati.

Questa operazione viene eseguita una volta per riunione, con il tuo modello in background meno costoso e nel rispetto dei limiti di utilizzo. Mentre scrive, la riunione mostra **Sto scrivendo le note…**. Se non ci riesce, compare **Riprova**.

Puoi chiedere anche a The Machine di aggiungerle. Per esempio, chiedi in un’attività: «aggiungi questa trascrizione alla riunione del consiglio di oggi». Una trascrizione viene inserita in Trascrizione, un riepilogo in Note. Nel Calendario, una riunione con questi contenuti mostra **Note** o **Trascrizione**.

The Machine legge entrambi per trovare le attività successive alla riunione. Sono di lavoro o personali come la riunione e vengono condivise con il tuo team solo se anche la riunione lo è.

La riunione si apre con questi dettagli ovunque tu la trovi: nella cronologia, nei risultati di una ricerca nei messaggi o come origine di un’attività. **Invito originale**, nel menu **⋮** in alto a destra, mostra l’invito così come è arrivato. Sul telefono si apre in una schermata dedicata: tocca **Indietro** in alto a sinistra o il tasto Indietro del telefono per tornare a dove eri.

## Aggiungere o modificare un evento

Da qui puoi modificare il tuo calendario Google. Outlook e gli altri calendari sono solo consultabili. **Nuovo evento** ne aggiunge uno (sul telefono si trova sotto **+** nella barra in alto): scegli il calendario, un titolo e l’orario. Fai clic su un evento senza invitati in quel calendario per modificarlo o **Elimina**rlo (tocca due volte).

**Dove** suggerisce luoghi mentre scrivi: prima quelli che hai già usato e le tue organizzazioni, poi gli indirizzi di [OpenStreetMap](https://www.openstreetmap.org), una mappa gratuita. Per cercare i luoghi vengono inviate solo le parole che scrivi. Scegli un suggerimento o lascia il testo che hai inserito.

Con una Machine ospitata autonomamente, puoi anche scegliere il tuo servizio di ricerca degli indirizzi Photon oppure disattivarlo: `place_search` in `config.json`.

**Invita** aggiunge persone dal tuo Graph o qualsiasi indirizzo email. Questa opzione è disponibile solo nel tuo calendario. Le persone che riceveranno l’invito sono elencate sopra il pulsante, che indica anche quante sono: **Aggiungi e invita 2**. Google invia gli inviti quando tocchi il pulsante, non prima. Se non ci sono invitati, nessuno riceve un invito o un aggiornamento.

Un’attività può proporre anche una modifica, per esempio aggiungere una tappa per il ritiro. Mostra esattamente cosa cambierà; la modifica viene applicata solo se tocchi **Aggiungi**, **Salva** o **Elimina**.

Non hai ancora riunioni? Se non hai collegato un calendario, **Collega il tuo calendario** apre Connessioni. Collega [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) o [un altro calendario](other-calendars.md).

## Conflitti con l’altro calendario

Se una riunione di lavoro si sovrappone a un evento del tuo calendario personale, o viceversa, The Machine crea un’attività relativa a quello dei due eventi creato più di recente. Può preparare una breve nota per spostarlo oppure proporti di rifiutarlo. Non viene inviato nulla finché non approvi.

Se un evento si sovrappone a più eventi, viene creata una sola attività per quell’evento. Se c’è una nuova sovrapposizione mentre l’attività è aperta, viene aggiunta alla stessa attività. Una volta completata o scartata, l’attività ricompare solo se una riunione viene creata o modificata in seguito.

Gli eventi di un’intera giornata, quelli con stato Libero e quelli provvisori non vengono considerati; ogni conflitto viene segnalato una sola volta. Non vengono considerati neanche il luogo di lavoro, il tempo di concentrazione e l’assenza fuori sede impostati in Google. Lo stesso vale per un blocco creato da te che contiene altre riunioni, come una giornata in ufficio: possono esserci conflitti solo con le riunioni al suo interno. Un blocco senza altre persone e senza riunioni, come un volo, può invece entrare in conflitto con un evento che include altre persone.

Un’attività di lavoro segnala solo la presenza di un conflitto, così il tuo team non vede mai l’evento personale. Solo tu puoi vedere con quale evento è in conflitto: i primi due e poi il numero di quelli restanti. Se non hai fatto nulla, un’attività si chiude automaticamente quando il conflitto riguarda un’altra attività o non esisteva affatto.

## Prepararti per le riunioni

Prima di una riunione con persone esterne alla tua azienda, The Machine crea un’attività: **Preparati per** la riunione. È un breve briefing:

- **Chi:** chi sono, in base al tuo Graph, con informazioni sul loro percorso quando sono disponibili.
- **Organizzazione:** di cosa si occupa la loro azienda, a chi si rivolge e a quale prezzo, se sono informazioni utili per la riunione.
- **Finora:** cosa avete discusso, chiesto e offerto, e a che punto siete. Dopo la riunione, i messaggi corrispondenti diventano fonti dell’attività.
- **Concordato in precedenza:**, **Modificato da allora:** e **Ancora aperto:** i risultati delle riunioni precedenti con le stesse persone, con una riga per ciascuno e il link alla riunione o al messaggio da cui proviene.
- **Promesse aperte:** quello che tu o loro dovete ancora fare, in base alle promesse presenti sulla tua Machine.
- **Questioni aperte:** quello a cui non è ancora stata data risposta.
- **Decidere o portare:** cosa stabilire o portare con te e a cosa probabilmente daranno importanza.

Il briefing arriva la mattina di un giorno lavorativo: il giorno stesso se la riunione è nel pomeriggio, altrimenti il giorno lavorativo precedente. È pensato per essere letto: tocca **Fatto** quando l’hai letto. Una promessa o una questione che richiede un’azione ha una propria attività.

Fai una domanda sulla riunione nella sua chat o aggiungi quello che sai. The Machine risponde oppure integra la tua nota nel briefing, per esempio sotto **Decidere o portare**, e ne tiene conto. Dal briefing non viene inviato nulla.

**Esercitati con questa riunione** è una versione di anteprima, disattivata finché l’opzione `meeting_practice` non viene attivata nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Quando è attiva, se un briefing di lavoro include la cronologia e c’è qualcosa da definire, scegli **Esercitati con questa riunione**. Se vuoi, aggiungi un obiettivo. Scrivi o usa il microfono, controlla il testo e tocca **Rispondi**. Una simulazione pone fino a tre domande basate sul briefing e sulle tue risposte. Non sa cosa pensano le altre persone. Se è disponibile una voce locale, dopo che usi il microfono può leggere le domande ad alta voce.

Se hai configurato [Conversazione dal vivo](talk-live.md), scegli **Esercitati a voce** per provare a parlare ad alta voce. La controparte simulata parla per prima e reagisce a quello che dici, per un massimo di 10 minuti. Le sue battute sono contrassegnate con **Simulazione**. Quello che dici non viene conservato nella chat dell’attività.

Dopo una risposta, scegli **Ricevi feedback** per ricevere un’occasione persa e una risposta più efficace, se il briefing fornisce informazioni sufficienti. L’esercitazione usa le impostazioni del modello e dell’input vocale. Non può approvare nulla, inviare messaggi, fare promesse o insegnare a The Machine. Chiudi per scartarla. Per conservare le modifiche, usa la chat normale.

Le riunioni precedenti vengono considerate se includono una persona esterna, a prescindere dal loro titolo e dall’indirizzo usato. The Machine legge le note presenti sulla tua Machine: le tue, quelle dell’app per riunioni o quelle che ti sono arrivate via email. Se non ci sono, legge la trascrizione o le note dell’evento nel calendario. Le riunioni più recenti contano di più e un punto risolto in seguito non viene mostrato come aperto.

Vengono considerati anche note e messaggi della [Storico](history.md), così il briefing può includere riunioni precedenti a quando hai iniziato a usare The Machine.

Un briefing di lavoro non legge note personali né informazioni dalla Machine di qualcun altro. Il testo resta a tua disposizione: non viene incluso in un passaggio ad altri e non può essere inviato per una revisione. Se non ci sono note, queste righe non compaiono.

Il briefing usa le informazioni già presenti sulla tua Machine. Se è la prima riunione con una persona di un’azienda, legge anche la pagina iniziale del sito dell’azienda.

Inoltre, cerca brevemente sul web il nome della persona e quello dell’azienda. Usa il provider di ricerca che hai configurato in OpenClaw oppure, in mancanza, il tuo account ChatGPT o Claude, consumando una piccola parte del relativo piano. Se usi una chiave API OpenAI o un altro modello e non hai configurato un provider, non viene effettuata alcuna ricerca. Per disattivare solo la ricerca tramite account, imposta `meeting_prep_signin_search` su `false` in `config.json`.

Alla ricerca vengono inviati solo il nome pubblico della persona, il nome dell’azienda e il sito web, mai i tuoi messaggi. I risultati includono un link e vengono riutilizzati per 30 giorni. Su ChatGPT il link è indicato dal modello e non viene verificato: aprilo prima di fidarti delle informazioni. La chat dell’attività mostra **Ha cercato sul web**.

Così puoi ricevere un briefing anche per una prima riunione a cui hai accettato di partecipare, prima ancora di aver scambiato una parola: cosa fa l’azienda, cosa significa per te e, se è noto, chi è la persona. Se hai solo un nome, le informazioni trovate vengono conservate solo quando la ricerca identifica una sola persona. Se **Cerca i contatti di lavoro** è disattivato in Impostazioni, Sicurezza, non viene effettuata alcuna ricerca.

Una riunione ricorrente riceve un briefing solo se c’è qualcosa di nuovo dall’ultima volta: un messaggio, delle note o una promessa. Il briefing indica le novità, non ripete quello precedente. Arriva dopo la fine della riunione precedente, al massimo per due riunioni ricorrenti al giorno.

Una riunione con solo il tuo team riceve un briefing solo se le note precedenti della stessa serie (o dello stesso titolo, se includono qualcuno dei partecipanti) indicano un punto che ti riguarda: un’attività ancora aperta che spetta a te, una domanda per te, una decisione ancora da prendere o una promessa che hai fatto. Le attività che spettano solo ai colleghi non sono sufficienti. Non cerca informazioni sui colleghi e, quando può, arriva la mattina stessa della riunione.

Se non c’è nulla di utile da dire, non viene creata un’attività. Le riunioni personali e quelle rifiutate non ne ricevono una. Se una riunione viene spostata, mantiene la stessa attività, con il nuovo orario. Un’attività scartata non ricompare; quella di una riunione annullata si chiude automaticamente.

Se un aggiornamento modifica il contenuto di un briefing, quelli delle riunioni ancora future vengono riscritti una sola volta con le nuove informazioni. Titolo, fonti e posizione nell’elenco restano invariati. Un briefing che hai modificato, posticipato o chiuso non cambia; lo stesso vale per quello di una riunione che inizia tra pochi minuti.

I dettagli della riunione mostrano la relativa attività sotto **Attività**, raggiungibile con un tocco dalla sua chat.
