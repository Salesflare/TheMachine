---
title: Calendario
area: calendar
summary: La settimana che ti aspetta, in un unico posto: riunioni, attività in scadenza, attività posticipate e promesse.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 0b2ec3feb5d3bd0e
---
## Cosa mostra

I tuoi giorni da oggi in poi, con:

- le riunioni dei calendari che hai collegato,
- le attività in scadenza quel giorno e quelle posticipate nel giorno in cui tornano,
- gli aggiornamenti sulle attività di lavoro che hai passato ad altri,
- le promesse con una data,
- [viaggi ed eventi](calendar.md#trips-and-events) ricavati dalle email di prenotazioni e biglietti.

Una riunione presente in due calendari viene mostrata una sola volta. Gli eventi di un calendario che qualcuno ha condiviso con te sono attenuati e mostrano il nome di battesimo di chi l’ha condiviso. Non generano mai un’attività. Gli eventi che durano tutto il giorno o più giorni sono mostrati come eventi di un’intera giornata, per ogni giorno interessato. In Agenda, un viaggio appare per primo in ciascuno dei suoi giorni; in Settimana e Mese appare come un’unica fascia che li attraversa, per esempio «Viaggio a Lisbona».

Un piano concordato insieme è una sola promessa, contrassegnata da «Con» e dal nome dell’altra persona. Una promessa relativa a una riunione di quel giorno con la stessa persona appare nella riga della riunione.

**In ritardo** appare per primo. Una riunione con un’attività ancora aperta mostra il relativo stato: **Preparazione pronta**, **In preparazione** mentre The Machine ci lavora oppure **Attività**. Un’attività che sembra completata, perché hai già risposto o perché il suo processo l’ha contrassegnata come completata, non viene mostrata come **Scadenza**.

## Agenda, settimana o mese

- **Agenda** mostra i giorni in elenco. Scorri verso il basso per vedere i giorni successivi o verso l’alto, oppure tocca **Mostra giorni precedenti**, per vedere quelli precedenti. Torna indietro fino a una settimana prima che tu collegassi il calendario; in alto trovi una riga che indica il primo giorno mostrato. Una volta caricata la [cronologia](history.md), torna indietro di circa un anno.
- **Settimana** mostra una griglia, da lunedì a domenica. Sul telefono mostra tre giorni.
- **Mese** mostra il mese intero. Sul computer mostra fino a tre elementi al giorno; sul telefono mostra dei punti. Tocca un giorno per vedere l’elenco degli elementi.

**Oggi**, ‹ e › in alto ti permettono di spostarti tra le settimane o i mesi. La vista che scegli viene ricordata su quel dispositivo.

Nella griglia settimanale, gli eventi che si svolgono alla stessa ora appaiono affiancati, restando leggibili. Gli altri sono indicati con **+N**. Tocca per aprire quel giorno in Agenda.

## Aprire un elemento

Fai clic su una riga per aprire la chat dell’attività, la promessa, il viaggio o l’evento oppure la riunione. Se non puoi modificare una riunione da qui, per esempio perché appartiene a un’altra persona o ha degli invitati, ne vedrai i dettagli: quando e dove si svolge e chi partecipa. Le persone che conosci tramite Graph e le organizzazioni e i progetti associati alla riunione rimandano alle rispettive pagine. Se l’invito non riporta il nome di una persona, viene mostrato il nome che Graph le attribuisce, se presente, altrimenti il suo indirizzo.

Se una riunione ha un’attività, tocca la riga per aprire la riunione e la relativa etichetta (**Attività**, **Preparazione pronta**) per aprire l’attività. Sul telefono, apri la riunione e tocca l’attività sotto **Attività**.

**Apri in Google Calendar** (o **Apri in Outlook**) nel menu **⋮** in alto a destra apre l’elemento nell’app corrispondente. Visualizzarlo non comporta modifiche.

La sala prenotata per una riunione viene mostrata sotto il luogo, mai come persona o in Graph.

Il link di una riunione mostra il nome del servizio, come Zoom, Google Meet o Teams, oppure **Videochiamata**. Apri la riunione per partecipare.

I file allegati a un invito di Google Calendar sono mostrati sotto **File**, ognuno con un link alla sua posizione. La tua Machine conserva solo il titolo e il link, mai il file.

## Viaggi ed eventi

Quando arriva un’email di prenotazione per un volo, un hotel, una casa vacanze, un treno, un autobus, un traghetto, un’auto a noleggio, un taxi o un parcheggio in aeroporto, la tua Machine la aggiunge a un viaggio. Le prenotazioni dello stesso itinerario vengono raggruppate in un unico viaggio, da qualsiasi casella email: il treno per l’aeroporto, i voli, l’auto, il soggiorno e il viaggio di ritorno. Le prenotazioni vengono raggruppate quando le date si sovrappongono o quando una inizia appena finisce l’altra.

Il viaggio appare come un’unica fascia che attraversa i suoi giorni. Aprilo per vedere ogni prenotazione in ordine cronologico, con orari, indirizzo, codice di prenotazione e posto.

I biglietti per un concerto, una partita, un festival o una conferenza creano un evento, uno per ciascun evento, con il luogo, il codice di prenotazione, il posto e il numero di biglietti. Un secondo ordine per lo stesso evento viene aggiunto allo stesso evento. Un evento prenotato nella casella email di lavoro è contrassegnato come Lavoro, altrimenti come Personale. I biglietti per un evento durante un viaggio vengono aggiunti al viaggio.

Per un viaggio futuro, la tua Machine segnala ciò che manca, per esempio **Nessun alloggio prenotato per 2 notti** o l’assenza di una prenotazione dall’aeroporto all’hotel. Queste righe sono attenuate e contrassegnate come **Nessuna prenotazione**. Se il viaggio non include alcun soggiorno, non viene segnalato nulla sulle notti.

- Ogni riga indica da chi proviene la prenotazione, per esempio **Da Example Tickets**, e apre l’email corrispondente.
- Se dall’email è stata creata un’attività, per esempio per pagare i biglietti, **Apri l’attività** la mostra.
- Una prenotazione modificata aggiorna la relativa riga; una prenotazione annullata viene rimossa. Quando tutte le prenotazioni vengono annullate, viene rimosso anche il viaggio o l’evento.
- Le prenotazioni di altre persone, per esempio il volo di un collega che ti è stato inoltrato, non vengono aggiunte ai tuoi viaggi.

La maggior parte delle conferme include i dettagli in un formato che la tua Machine può leggere senza IA. Se non è così, per esempio per un’email inoltrata o un piccolo sito di prenotazioni, il tuo [modello](model.md) legge l’email in background, poche alla volta, e aspetta quando sei vicino al limite di utilizzo. Le email di prenotazione dell’anno di [cronologia](history.md) conservato dalla tua Machine vengono lette in background una volta caricata la cronologia.

## Note e trascrizione della riunione

I dettagli di una riunione sono divisi in due parti. **Note** è il riepilogo, con decisioni e attività da svolgere. **Trascrizione** riporta parola per parola ciò che è stato detto. All’inizio è compressa e ne viene mostrata la durata; tocca **Mostra** per aprirla.

Se non si caricano, la riunione riprova automaticamente per circa mezzo minuto. Dopo, tocca **Riprova**.

Note e trascrizione hanno ciascuna le proprie opzioni **Aggiungi note** o **Aggiungi trascrizione**, **Carica file** per un file Markdown o di testo, **Modifica** e **Rimuovi** (tocca due volte). Ciò che aggiungi a una parte resta lì. In una riunione che puoi modificare, tocca **Note** sotto il modulo per aprirle.

Se hai collegato [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), le relative note appaiono in Note e la trascrizione in Trascrizione, contrassegnate come **Da Zoom**, **Da Google Meet**, **Da Teams**, **Da Granola**, **Da Fireflies** o **Da Notion**. Non sostituiscono mai ciò che hai aggiunto: se sono presenti entrambe, vengono mostrate entrambe.

Le note possono arrivare anche dall’evento nel calendario della riunione, se aggiunte dopo l’inizio, oppure via email da Zoom o Gemini. Dopo la riunione, The Machine crea attività dalle note solo se contengono passaggi successivi chiari. Se le stesse note arrivano in due modi, viene creata una sola attività, con la riunione come fonte: «Fonte: note di» seguito dalla riunione.

Anche le promesse fatte a tuo nome durante una riunione vengono considerate, incluse quelle riportate nelle note inoltrate da un collega. Due situazioni richiedono una verifica: qualcuno con cui non hai mai avuto rapporti dice che hai accettato un lavoro non retribuito, un prezzo più basso o un pagamento; oppure qualcuno chiede di inviare qualcosa a un indirizzo che non hai mai usato.

Quando arrivano le note o la trascrizione di una riunione, The Machine scrive automaticamente le proprie note, contrassegnate come **The Machine, con contesto**. Vengono mostrate accanto alle tue e a quelle dell’app, senza sostituirle.

Le note includono un breve riepilogo, le decisioni e le attività da svolgere con i nomi delle persone incaricate, nella lingua della riunione, più una o due sezioni utili per quel tipo di incontro, come le obiezioni durante una chiamata commerciale. Per identificare correttamente nomi e ruoli, legge la trascrizione (oppure le note dell’app), consulta chi è stato invitato secondo Graph, le riunioni precedenti con quelle persone e le promesse ancora aperte.

I nomi trascritti in modo errato vengono corretti in base a quelli presenti in Graph. Se non è sicura, lo dice: «Dentrion (probabilmente Deltrian)». Ai partecipanti non identificati viene assegnato un nome solo quando è chiaro chi siano. Il ruolo o l’organizzazione di una persona, se menzionati durante la riunione, appaiono sotto **Persone** e vengono aggiunti a Graph.

**Verificato rispetto alla presentazione** elenca numeri, nomi o fatti detti durante la riunione che non corrispondono a un file condiviso. Controlla i file inviati via email agli invitati in prossimità della riunione e i tuoi documenti pertinenti in [Docs](docs.md), [Notion](notion.md) o [Obsidian](obsidian.md). Indica i file che ha controllato.

L’elaborazione avviene una sola volta per riunione, con il tuo modello in background meno costoso e nel rispetto dei limiti di utilizzo. Mentre scrive, la riunione mostra **Sto scrivendo le note…**. Se non ci riesce, è disponibile **Riprova**.

Puoi chiedere anche a The Machine di aggiungerle. Per esempio, chiedi in un’attività: «Aggiungi questa trascrizione alla riunione di oggi con il consiglio». La trascrizione viene aggiunta a Trascrizione, il riepilogo a Note. Nel Calendario, una riunione con note o trascrizione mostra **Note** o **Trascrizione**.

The Machine usa entrambe per le attività successive alla riunione. Sono contrassegnate come Lavoro o Personale come la riunione e vengono condivise con il team solo se lo è anche la riunione.

Puoi aprire i dettagli della riunione ovunque la trovi: nella cronologia, nei risultati di una ricerca nei messaggi o come fonte di un’attività. **Invito originale** nel menu **⋮** in alto a destra mostra l’invito così come è arrivato. Sul telefono si apre in una schermata dedicata: tocca **Indietro** in alto a sinistra oppure il tasto Indietro del telefono per tornare alla schermata precedente.

## Aggiungere o modificare un evento

Da qui puoi modificare il tuo calendario Google. Outlook e gli altri calendari sono di sola lettura. **Nuovo evento** ne aggiunge uno; sul telefono lo trovi sotto **+** nella barra superiore. Scegli il calendario, un titolo e un orario. Fai clic su un evento senza invitati in quel calendario per modificarlo oppure tocca **Elimina** (due volte).

**Dove** suggerisce dei luoghi mentre scrivi: prima quelli che hai già usato e le tue organizzazioni, poi gli indirizzi di [OpenStreetMap](https://www.openstreetmap.org), una mappa gratuita. Per cercare vengono inviate solo le parole che scrivi. Scegli un suggerimento oppure lascia il testo che hai inserito.

Con una Machine self-hosted puoi anche scegliere il tuo servizio Photon per cercare indirizzi o disattivarlo: `place_search` in `config.json`.

**Invita** aggiunge persone da Graph o qualsiasi indirizzo email. Questa opzione è disponibile solo nel tuo calendario. I destinatari dell’invito sono elencati sopra il pulsante, che indica anche quanti sono: **Aggiungi e invita 2**. Google invia gli inviti quando tocchi il pulsante, non prima. Se non ci sono invitati, nessuno riceve un invito o un aggiornamento.

Un’attività può anche proporti una modifica, per esempio aggiungere un ritiro. Mostra esattamente cosa cambierà e la modifica viene applicata solo quando tocchi **Aggiungi**, **Salva** o **Elimina**.

Non hai ancora riunioni? Se non hai collegato un calendario, **Collega il tuo calendario** apre Connessioni: collega [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) o [un altro calendario](other-calendars.md).

## Sovrapposizioni con l’altro calendario

Quando una riunione di lavoro si sovrappone a un evento nel calendario personale, o viceversa, The Machine crea un’attività relativa all’evento più recente. Può preparare un breve messaggio per spostarlo o proporti di rifiutare l’invito. Non viene inviato nulla finché non lo approvi.

Se un evento si sovrappone a più elementi, viene creata una sola attività per quell’evento. Se si verifica una nuova sovrapposizione mentre l’attività è aperta, viene aggiunta alla stessa attività. Dopo che l’attività è stata completata o scartata, ricompare solo se in seguito viene creata o modificata una riunione.

Gli eventi di un’intera giornata, quelli con stato libero e quelli provvisori non vengono considerati. Ogni sovrapposizione viene segnalata una sola volta. Non vengono considerati nemmeno il luogo di lavoro, il tempo di concentrazione e l’assenza dall’ufficio impostati in Google. Non viene considerato neanche un blocco creato da te che contiene altre riunioni, come una giornata in ufficio: solo le riunioni al suo interno possono sovrapporsi. Un blocco senza altri partecipanti e senza riunioni, come un volo, può invece sovrapporsi a un evento con altri partecipanti.

Un’attività di lavoro segnala solo la presenza di un conflitto, così il team non vede mai l’evento personale. Solo tu puoi vedere con quale evento si sovrappone: i primi due e poi il numero degli altri. Un’attività su cui non hai fatto nulla si chiude automaticamente se la sovrapposizione riguarda un’altra attività o se in realtà non c’era alcuna sovrapposizione.

## Preparati per le riunioni

Prima di una riunione con persone esterne alla tua azienda, The Machine crea un’attività: **Preparazione per** la riunione. È un breve riepilogo:

- **Chi:** chi sono, secondo Graph, e informazioni sul loro percorso, se disponibili.
- **Organizzazione:** cosa fa la loro azienda, per chi e a quale prezzo, quando è utile per la riunione.
- **Finora:** cosa avete discusso, chiesto e offerto, e a che punto siete. Dopo la riunione, questi messaggi diventano fonti dell’attività.
- **Concordato in precedenza:**, **Modificato da allora:** e **Ancora aperto:** cosa è emerso nelle riunioni precedenti con le stesse persone. Ogni riga indica la riunione o il messaggio da cui proviene.
- **Promesse aperte:** ciò che tu o loro dovete ancora fare, in base alle promesse registrate sulla tua Machine.
- **Domande aperte:** ciò a cui non è ancora stata data risposta.
- **Da decidere o portare:** cosa definire o portare e cosa probabilmente sarà importante per loro.

Se in seguito arrivano nuovi messaggi sulla riunione, i relativi contenuti vengono aggiunti in cima sotto **Modificato da allora:**. Il resto del riepilogo rimane invariato.

Il riepilogo arriva la mattina di un giorno lavorativo: il giorno stesso se la riunione si svolge nel pomeriggio, altrimenti il giorno lavorativo precedente. È da leggere: quando l’hai letto, tocca **Fatto**. Eventuali promesse o domande che richiedono un’azione hanno una propria attività.

Puoi chiedere informazioni sulla riunione nella sua chat o aggiungere ciò che sai. The Machine risponde oppure integra la tua nota nel riepilogo, per esempio in **Da decidere o portare**, e ne tiene conto. Dal riepilogo non viene inviato nulla.

**Esercitati con questa riunione** è un’anteprima, disattivata finché non attivi `meeting_practice` nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Quando la attivi, se un riepilogo di lavoro include informazioni precedenti e c’è qualcosa da definire, scegli **Esercitati con questa riunione**. Se vuoi, aggiungi un obiettivo. Scrivi o usa il microfono, controlla il testo e tocca **Rispondi**. La simulazione pone fino a tre domande basate sul riepilogo e sulle tue risposte. Non sa cosa pensano le persone coinvolte. Se è disponibile una voce locale, può leggere le domande ad alta voce dopo che usi il microfono.

Se hai appena inviato un’email sulla riunione, spesso c’è già un’attività e quindi non viene creato un riepilogo. In questo caso **Esercitati con questa riunione** appare su quell’attività fino all’inizio della riunione e usa le informazioni dell’attività e dei relativi messaggi.

Se hai configurato [Conversazione dal vivo](talk-live.md), scegli **Esercitati a voce** per fare le prove ad alta voce. La voce simulata parla per prima e reagisce a ciò che dici, per un massimo di 10 minuti. Le sue battute sono indicate come **Simulazione**. Ciò che viene detto non viene conservato nella chat dell’attività.

Dopo una risposta, scegli **Ricevi feedback** per ricevere un’occasione mancata e una risposta più efficace, se il riepilogo contiene informazioni sufficienti. La simulazione usa le impostazioni del modello e dell’input vocale. Non può approvare nulla, inviare messaggi, fare promesse o insegnare a The Machine. Chiudila per scartarla. Usa la chat normale per le modifiche che vuoi conservare.

Le riunioni precedenti vengono considerate se vi ha partecipato almeno una persona esterna, a prescindere dal titolo della riunione e dall’indirizzo usato. La tua Machine legge le note disponibili: le tue, quelle dell’app per riunioni o quelle che ti sono state inviate via email; se non ci sono, legge la trascrizione o le note nell’evento del calendario. Le note più recenti hanno più peso e un punto risolto in seguito non viene mostrato come ancora aperto.

Vengono considerate anche note e messaggi della [Storico](history.md), così il riepilogo può includere riunioni avvenute prima che iniziassi a usare la tua Machine.

Un riepilogo di lavoro non legge note personali né contenuti dalla Machine di altre persone. Il testo resta con te: un passaggio ad altri non lo include e non può essere inviato per una revisione. Se non ci sono note, queste sezioni non vengono mostrate.

Il riepilogo usa le informazioni già presenti sulla tua Machine. Per la prima riunione con una persona di un’azienda, consulta anche la home page del sito dell’azienda.

Inoltre, cerca brevemente sul web il nome della persona e quello dell’azienda. Usa il tuo accesso a ChatGPT o Claude, consumando una piccola parte del piano. Se hai configurato un provider di ricerca in OpenClaw, usa quello. Se usi una chiave API di OpenAI o un altro modello e non hai configurato un provider, non viene effettuata alcuna ricerca. Per disattivare solo la ricerca tramite accesso, imposta `meeting_prep_signin_search` su `false` in `config.json`.

La ricerca usa solo il nome pubblico della persona, il nome dell’azienda e il suo sito web, mai i tuoi messaggi. I risultati includono un link e vengono riutilizzati per 30 giorni. Con ChatGPT, il modello indica la fonte del link ma non ne verifica i contenuti: aprilo prima di fare affidamento sulle informazioni. Nella chat dell’attività appare **Ha cercato sul web**.

Così, prima di aver scambiato una parola, puoi ricevere un riepilogo per una prima riunione a cui hai accettato di partecipare: cosa fa l’azienda, cosa comporta per te e, se possibile, chi sono le persone. Se conosce solo il nome di battesimo, conserva i risultati della ricerca solo quando rimandano a un’unica persona. Se **Cerca i contatti di lavoro** è disattivato (Impostazioni, Sicurezza), non vengono cercate informazioni né sul web né altrove.

Una riunione ricorrente riceve un riepilogo solo se ci sono novità dall’ultima volta: un messaggio, delle note o una promessa. Il riepilogo indica cosa è cambiato, non ripete quello precedente. Viene creato dopo la fine della riunione precedente, per un massimo di due riunioni ricorrenti al giorno.

Una riunione con il solo team interno riceve un riepilogo solo se le note precedenti della stessa serie (o con lo stesso titolo e almeno una persona in comune) contengono un punto che ti riguarda: un’azione ancora da svolgere da parte tua, una domanda per te, una decisione da prendere o una promessa che hai fatto. Le azioni che spettano solo ai colleghi non generano un riepilogo. Non cerca informazioni sui colleghi e, quando possibile, arriva la mattina della riunione.

Se non c’è nulla di utile da dire, non viene creata un’attività. Le riunioni personali e quelle rifiutate non ne ricevono una. Se una riunione viene spostata, la sua attività resta la stessa e viene aggiornata all’orario nuovo. Un’attività scartata non ricompare; quella di una riunione annullata si chiude automaticamente.

Se un aggiornamento modifica il contenuto di un riepilogo, quelli delle riunioni future vengono riscritti una sola volta per riflettere le novità. Il titolo, le fonti e la posizione nell’elenco restano gli stessi. I riepiloghi che hai modificato, posticipato o chiuso non cambiano, così come quelli delle riunioni che iniziano nei prossimi minuti.

I dettagli della riunione mostrano la relativa attività sotto **Attività**, accessibile con un tocco dalla chat.
