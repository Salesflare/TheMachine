---
title: Calendario
area: calendar
summary: La settimana che ti aspetta, tutta in un unico posto: riunioni, attività in scadenza, attività posticipate e promesse.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 7157c7ccb8e64e7f
---
## Cosa mostra

I tuoi giorni da oggi in poi, con:

- le riunioni dei calendari che hai collegato,
- le attività in scadenza quel giorno e quelle posticipate, nel giorno in cui tornano,
- i promemoria sul lavoro che hai passato ad altre persone,
- le promesse con una data,
- [viaggi ed eventi](calendar.md#trips-and-events) dalle prenotazioni e dai biglietti nella tua posta.

Una riunione presente in due calendari compare una sola volta. Un calendario condiviso da qualcuno mostra i suoi eventi in tono attenuato, con il suo nome, e non genera mai un’attività. Gli eventi di tutto il giorno e quelli di più giorni risultano di tutto il giorno, in ogni giorno interessato. In Agenda, un viaggio compare per primo in ciascuno dei suoi giorni; in Settimana e Mese, è rappresentato da un’unica fascia che attraversa quei giorni, ad esempio "Viaggio a Lisbona".

Un piano concordato insieme è una sola promessa, contrassegnata con "Con" e il nome dell’altra persona. Una promessa relativa a una riunione di quel giorno con la stessa persona compare sulla riga della riunione.

**In ritardo** compare per primo. Se una riunione ha un’attività aperta, la riga mostra il suo stato: **Preparazione pronta**, **In preparazione** mentre The Machine ci lavora, oppure **Attività**. Un’attività che sembra completata, perché hai già risposto o perché l’esecuzione l’ha rilevata come completata, non compare come **Scadenza**.

## Agenda, settimana o mese

- **Agenda** mostra un elenco per giorno. Scorri verso il basso per vedere i giorni successivi oppure verso l’alto (o tocca **Mostra giorni precedenti**) per quelli passati. Torna indietro fino a una settimana prima di quando hai collegato il calendario; in cima trovi una riga che indica da quale giorno. Quando è disponibile la [cronologia](history.md), puoi tornare indietro di circa un anno.
- **Settimana** mostra una griglia dal lunedì alla domenica. Sul telefono mostra tre giorni.
- **Mese** mostra l’intero mese. Sul computer mostra fino a tre elementi al giorno; sul telefono mostra dei punti. Tocca un giorno per vedere l’elenco dei suoi eventi.

**Oggi**, ‹ e › in alto ti permettono di spostarti tra le settimane o i mesi. La visualizzazione scelta viene ricordata su quel dispositivo.

Nella griglia settimanale, gli eventi che si svolgono alla stessa ora sono affiancati, senza perdere leggibilità. Gli altri sono indicati con **+N**. Toccandolo, si apre quel giorno nell’agenda.

## Aprire un elemento

Fai clic su una riga per aprire la chat dell’attività, la promessa, il viaggio o l’evento, oppure la riunione. Una riunione che non puoi modificare qui, ad esempio perché appartiene a un’altra persona o ha degli invitati, mostra i dettagli: quando, dove e chi. Le persone conosciute dal tuo Graph e le organizzazioni e i progetti a cui è associata la riunione sono link alle rispettive pagine. Se l’invito non riporta il nome di una persona, viene mostrato quello che il tuo Graph le ha assegnato, oppure il suo indirizzo.

Se una riunione ha un’attività, la riga apre la riunione e la sua etichetta (**Attività**, **Preparazione pronta**) apre l’attività. Sul telefono, apri la riunione e tocca l’attività sotto **Attività**.

**Apri in Google Calendar** (o **Apri in Outlook**) nel menu **⋮** in alto a destra apre la riunione lì. Visualizzarla non comporta modifiche.

Una sala riunioni prenotata per una riunione compare sotto il luogo, mai come persona o nel tuo Graph.

Un link alla riunione mostra il servizio corrispondente, ad esempio Zoom, Google Meet o Teams, oppure **Videochiamata**. Apri la riunione per partecipare.

Gli allegati di un invito di Google Calendar compaiono sotto **File**. Ognuno è un link al file nella sua posizione originale. La tua Machine conserva solo il titolo e il link, mai il file.

## Viaggi ed eventi

Quando arriva nella tua posta una prenotazione di volo, hotel, casa vacanze, treno, autobus, traghetto, auto a noleggio, taxi o parcheggio in aeroporto, la tua Machine la aggiunge a un viaggio. Le prenotazioni dello stesso viaggio finiscono tutte nello stesso viaggio, da qualsiasi casella di posta provengano: il treno per l’aeroporto, i voli, l’auto, il soggiorno e il viaggio di ritorno. Le prenotazioni vengono raggruppate quando le date si sovrappongono o quando una inizia nel giorno in cui finisce l’altra.

Il viaggio appare come un’unica fascia che attraversa i suoi giorni. Aprilo per vedere ogni prenotazione in ordine cronologico, con gli orari, l’indirizzo, il codice di prenotazione e il posto.

I biglietti per un concerto, una partita, un festival o una conferenza creano un evento, uno per ogni evento, con il luogo, il codice di prenotazione, il posto e il numero di biglietti. Un secondo ordine per lo stesso evento viene aggiunto a quello esistente. Un evento prenotato nella casella di posta di lavoro è contrassegnato come Work, altrimenti come Personal. I biglietti per qualcosa che si svolge durante un viaggio vengono aggiunti al viaggio.

Per un viaggio ancora da fare, la tua Machine segnala ciò che manca, ad esempio **Nessun alloggio prenotato per 2 notti** o un trasferimento dall’aeroporto all’hotel. Queste righe sono in tono attenuato e contrassegnate con **Nessuna prenotazione**. Se il viaggio non prevede pernottamenti, non viene segnalato nulla sulle notti.

- Ogni riga indica da chi proviene la prenotazione, ad esempio **Da Example Tickets**, e apre l’email corrispondente.
- Se dall’email è stata creata un’attività, ad esempio per pagare i biglietti, **Apri l’attività** la mostra.
- Se una prenotazione cambia, la riga si aggiorna; se viene annullata, scompare. Quando tutte le prenotazioni vengono annullate, scompare anche il viaggio o l’evento.
- Una prenotazione per un’altra persona, ad esempio il volo di un collega che ti è stato inoltrato, non compare nei tuoi viaggi.

La maggior parte delle conferme contiene i dettagli in un formato che la tua Machine legge senza IA. Se non è così, ad esempio per un’email inoltrata o un piccolo sito di prenotazioni, il tuo [modello](model.md) legge l’email in background, alcune alla volta, e aspetta se sei vicino al limite di utilizzo. Le email di prenotazione dell’anno incluso nella [cronologia](history.md) conservata dalla tua Machine vengono lette in background non appena la cronologia è disponibile.

## Note e trascrizione della riunione

I dettagli di una riunione hanno due parti. **Note** contiene il riepilogo: decisioni e attività da svolgere. **Trascrizione** riporta parola per parola ciò che è stato detto. All’inizio è chiusa e mostra la durata; **Mostra** la apre.

Se non si caricano, la riunione prova di nuovo automaticamente per circa mezzo minuto. Dopodiché, tocca **Riprova**.

Note e trascrizione hanno ciascuna i propri comandi **Aggiungi note** o **Aggiungi trascrizione**, **Carica file** per un file Markdown o di testo, **Modifica** e **Rimuovi** (tocca due volte). I contenuti aggiunti a una parte restano lì. In una riunione che puoi modificare, **Note** sotto il modulo le apre.

Se hai collegato [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), le note del servizio compaiono in Note e la trascrizione in Trascrizione, con l’etichetta **Da Zoom**, **Da Google Meet**, **Da Teams**, **Da Granola**, **Da Fireflies** o **Da Notion**. Non sostituiscono mai ciò che hai aggiunto: se sono presenti entrambi, vengono mostrati entrambi.

Le note possono arrivare anche dall’evento della riunione nel calendario, se aggiunte dopo l’inizio, oppure via email da Zoom o Gemini. Al termine della riunione, The Machine crea attività dalle note solo per i passaggi successivi chiari. Se le stesse note arrivano in due modi, viene creata una sola attività, con la riunione come origine: "Origine: note della" riunione.

Anche le promesse fatte per te durante una riunione contano, incluse quelle contenute nelle note che ti inoltra un collega. Prima vengono controllati due casi: qualcuno con cui non hai mai avuto a che fare sostiene che hai accettato di lavorare gratis, un prezzo più basso o un pagamento; oppure ti viene chiesto di inviare qualcosa a un indirizzo che non hai mai usato.

Quando arrivano le note o la trascrizione di una riunione, The Machine scrive automaticamente le proprie note, contrassegnate con **The Machine, con contesto**. Compaiono accanto alle tue e a quelle dell’app, senza sostituirle.

Le note includono un breve riepilogo, le decisioni e le attività da svolgere, con l’indicazione di chi se ne occupa, nella lingua della riunione. Possono includere anche una o due sezioni adatte al tipo di riunione, come le obiezioni emerse in una chiamata di vendita. Per identificare correttamente nomi e ruoli, The Machine legge la trascrizione (oppure le note dell’app), controlla chi è stato invitato secondo il tuo Graph e consulta le riunioni precedenti con quelle persone e le promesse ancora aperte.

I nomi trascritti in modo errato vengono corretti usando quelli presenti nel tuo Graph. Se non è sicura, The Machine lo segnala: "Dentrion (probabilmente Deltrian)". A chi non viene identificato durante la riunione viene assegnato un nome solo se è chiaro di chi si tratta. Il lavoro o l’organizzazione di una persona, se menzionati durante la riunione, compaiono sotto **People** e vengono aggiunti al tuo Graph.

**Verificato rispetto alla presentazione** elenca numeri, nomi o fatti citati durante la riunione che non corrispondono a quelli riportati in un file condiviso. Controlla i file inviati via email agli invitati in prossimità della riunione e i tuoi documenti pertinenti, da [Docs](docs.md), [Notion](notion.md) o [Obsidian](obsidian.md). Indica i file che ha controllato.

Viene eseguita una volta per riunione, con il tuo modello in background più economico e nel rispetto dei limiti di utilizzo. Mentre scrive, la riunione mostra **Sto scrivendo le note…**. Se non riesce a completare il lavoro, compare **Riprova**.

Puoi chiedere anche a The Machine di aggiungere le note. Chiedilo in un’attività, ad esempio: "aggiungi questa trascrizione alla riunione del consiglio di oggi". Una trascrizione viene aggiunta a Trascrizione, un riepilogo a Note. Nel Calendario, una riunione con note o trascrizione mostra **Note** o **Trascrizione**.

The Machine legge entrambe per individuare le attività successive alla riunione. Sono Work o Personal come la riunione e vengono condivise con il tuo team solo se lo è anche la riunione.

Puoi aprire i dettagli della riunione ovunque la trovi: in una cronologia, nei risultati di una ricerca di messaggi o come origine di un’attività. **Invito originale** nel menu **⋮** in alto a destra mostra l’invito così com’è arrivato. Sul telefono si apre in una schermata a parte: tocca **Indietro** in alto a sinistra o il tasto Indietro del telefono per tornare alla schermata precedente.

## Aggiungere o modificare un evento

Da qui puoi modificare il tuo calendario Google. Outlook e gli altri calendari sono di sola lettura. **Nuovo evento** ne aggiunge uno (sul telefono lo trovi sotto **+** nella barra superiore): scegli il calendario, un titolo e un orario. Fai clic su un evento senza invitati in quel calendario per modificarlo o **Elimina** per cancellarlo (tocca due volte).

**Dove** suggerisce dei luoghi mentre scrivi: prima quelli che hai già usato e le tue organizzazioni, poi gli indirizzi di [OpenStreetMap](https://www.openstreetmap.org), una mappa gratuita. Per la ricerca vengono inviate solo le parole che scrivi. Scegli un suggerimento o lascia il testo che hai inserito.

Con una Machine self-hosted puoi anche scegliere il tuo servizio di ricerca degli indirizzi Photon o disattivarlo: `place_search` in `config.json`.

**Invita** aggiunge persone dal tuo Graph o qualsiasi indirizzo email. È disponibile solo sul tuo calendario. Gli invitati sono elencati sopra il pulsante, che indica anche il loro numero: **Aggiungi e invita 2**. Google invia gli inviti quando tocchi il pulsante, non prima. Se non ci sono invitati, nessuno riceve un invito o un aggiornamento.

Anche un’attività può proporti una modifica, ad esempio aggiungere un ritiro. Mostra esattamente cosa cambierà e la modifica viene applicata solo quando tocchi **Aggiungi**, **Salva** o **Elimina**.

Non vedi ancora riunioni? Se non hai un calendario collegato, **Collega il tuo calendario** apre Connessioni: collega [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) o [un altro calendario](other-calendars.md).

## Conflitti con l’altro calendario

Quando una riunione di lavoro si sovrappone a un impegno nel tuo calendario personale, o viceversa, The Machine crea un’attività per l’evento più recente dei due. Può preparare un breve messaggio per spostarlo o proporti di rifiutarlo. Non viene inviato nulla finché non approvi.

Se un evento si sovrappone a più impegni, viene creata una sola attività per quell’evento. Una nuova sovrapposizione viene aggiunta all’attività finché è aperta. Una volta completata o scartata, può ricomparire solo se in seguito viene creata o modificata una riunione.

Gli eventi di tutto il giorno, con disponibilità libera o provvisori non contano, e ogni conflitto viene segnalato una sola volta. Non contano nemmeno il luogo di lavoro, il tempo di concentrazione e lo stato fuori sede impostati in Google. Non conta neanche un blocco creato da te che contiene altre riunioni, come una giornata in ufficio: possono sovrapporsi solo le riunioni al suo interno. Un blocco senza altre persone e senza riunioni, come un volo, può invece sovrapporsi a un evento con altre persone.

Un’attività Work segnala solo la presenza di un conflitto, quindi il tuo team non vede mai l’evento personale. Solo tu puoi vedere con cosa si sovrappone: prima i due impegni, poi il numero di quelli restanti. Un’attività su cui non hai fatto nulla si chiude automaticamente se il conflitto è già coperto da un’altra attività o se non c’era alcun conflitto.

## Preparati per le riunioni

Prima di una riunione con persone esterne alla tua azienda, The Machine crea un’attività: **Preparati per** la riunione. È un breve briefing:

- **Chi:** chi sono, secondo il tuo Graph, con informazioni sul loro percorso, se disponibili.
- **Organizzazione:** di cosa si occupa la loro azienda, per chi e a quale prezzo, quando è utile per la riunione.
- **Finora:** cosa avete discusso, chiesto e offerto, e a che punto siete. Dopo la riunione, quei messaggi diventano le fonti dell’attività.
- **Concordato in precedenza:**, **Modificato da allora:** e **Ancora aperto:** cosa è emerso nelle riunioni precedenti con le stesse persone. Ogni riga indica la riunione o il messaggio di origine.
- **Promesse aperte:** cosa resta da fare a te o a loro, in base alle promesse sulla tua Machine.
- **Domande aperte:** le domande a cui non è ancora stata data risposta.
- **Da decidere o portare:** cosa definire o portare con te e cosa probabilmente sarà importante per loro.

Arriva la mattina di un giorno lavorativo: il giorno stesso se la riunione è nel pomeriggio, altrimenti il giorno lavorativo precedente. È un contenuto da leggere: tocca **Fatto** dopo averlo letto. Una promessa o una domanda che richiede un’azione ha una sua attività.

Chiedi informazioni sulla riunione nella sua chat oppure aggiungi ciò che sai. The Machine risponde o inserisce la tua nota nel briefing, ad esempio in **Da decidere o portare**, e ne tiene conto. Dal briefing non viene inviato nulla.

**Esercitati con questa riunione** è una versione di anteprima, inizialmente disattivata. Per attivarla, imposta `meeting_practice` nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Quando è attiva, se un briefing Work contiene informazioni precedenti e c’è qualcosa da definire, scegli **Esercitati con questa riunione**. Se vuoi, aggiungi un obiettivo. Scrivi o usa il microfono, controlla il testo e tocca **Rispondi**. Una simulazione ti pone fino a tre domande basate sul briefing e sulle tue risposte. Non sa cosa pensa nessuno. Se è disponibile una voce locale, dopo aver usato il microfono può leggere le domande ad alta voce.

Una riunione di cui hai appena scritto via email spesso ha già un’attività e quindi non riceve un briefing. In quel caso **Esercitati con questa riunione** compare sull’attività fino all’inizio della riunione e usa le informazioni dell’attività e dei relativi messaggi.

Se hai configurato [Conversazione dal vivo](talk-live.md), scegli **Esercitati a voce** per esercitarti ad alta voce. L’interlocutore simulato parla per primo e reagisce a ciò che dici, per un massimo di 10 minuti. Le sue battute sono contrassegnate con **Simulazione**. Ciò che viene detto non viene conservato nella chat dell’attività.

Dopo una risposta, scegli **Ricevi feedback** per individuare un’occasione mancata e ricevere una risposta migliore, se il briefing contiene informazioni sufficienti. L’esercitazione usa le impostazioni del modello e dell’input vocale. Non può approvare nulla, inviare messaggi, fare promesse o insegnare a The Machine. Chiudila per scartarla. Per le modifiche che vuoi mantenere, usa la chat normale.

Le riunioni precedenti vengono considerate se hanno entrambe una persona esterna, a prescindere dal nome della riunione e dall’indirizzo usato. The Machine legge le note presenti sulla tua Machine: le tue, quelle dell’app per riunioni o quelle che ti sono state inviate via email. Se non ce ne sono, legge la trascrizione o le note dell’evento nel calendario. Le note più recenti contano di più e un punto risolto in seguito non compare come aperto.

Contano anche note e messaggi della [Storico](history.md), così il briefing può tenere conto delle riunioni precedenti al tuo inizio.

Un briefing di lavoro non legge note personali né contenuti della Machine di altre persone. Il testo resta con te: un passaggio non lo include e non può essere inviato per una revisione. Se non ci sono note, queste sezioni non compaiono.

Il briefing usa le informazioni già presenti sulla tua Machine. Per una prima riunione con una persona che lavora in un’azienda, consulta anche la home page del sito web dell’azienda.

Inoltre, cerca brevemente sul web il nome della persona e quello dell’azienda. Usa il tuo accesso a ChatGPT o Claude, consumando una piccola parte del relativo piano. Se hai configurato un provider di ricerca in OpenClaw, usa quello. Se hai una chiave API OpenAI o un altro modello ma non hai configurato un provider, non viene effettuata alcuna ricerca. Per disattivare solo la ricerca tramite accesso, imposta `meeting_prep_signin_search` su `false` in `config.json`.

La ricerca usa solo il nome pubblico della persona, il nome dell’azienda e il sito web, mai i tuoi messaggi. I risultati includono un link e vengono riutilizzati per 30 giorni. Con ChatGPT, il modello indica il link e non ne verifica il contenuto: aprilo prima di fare affidamento su ciò che riporta. La chat dell’attività mostra **Ha cercato sul web**.

Così, anche una prima riunione che hai accettato può avere un briefing prima ancora che vi siate scambiati una parola: di cosa si occupa l’azienda, cosa significa per te e, se noto, chi è l’altra persona. Se hai solo il nome, conserva le informazioni trovate solo quando la ricerca porta a una sola persona. Se **Cerca i contatti di lavoro** è disattivato in Impostazioni, Sicurezza, non vengono cercate né consultate informazioni.

Una riunione ricorrente riceve un briefing solo se ci sono novità dall’ultima volta: un messaggio, delle note o una promessa. Il briefing indica cosa c’è di nuovo, non cosa riportava quello precedente. Arriva dopo la fine dell’incontro precedente, per un massimo di due riunioni ricorrenti al giorno.

Una riunione con solo persone del tuo team riceve un briefing solo se le note precedenti della stessa serie, o dello stesso titolo con una delle stesse persone, indicano un punto che ti riguarda: un’attività ancora da fare da parte tua, una domanda per te, una decisione da prendere o una promessa che hai fatto. Le attività che spettano solo ai colleghi non bastano. Non vengono cercate informazioni sui colleghi e il briefing arriva, se possibile, la mattina stessa della riunione.

Se non c’è nulla di utile da dire, non viene creata un’attività. Le riunioni personali e quelle rifiutate non ne ricevono. Se una riunione cambia orario, mantiene la stessa attività, aggiornata al nuovo orario. Un’attività scartata non ricompare e quella di una riunione annullata si chiude automaticamente.

Se un aggiornamento modifica le informazioni contenute in un briefing, quelli delle riunioni future vengono aggiornati una sola volta. Titolo, fonti e posizione nell’elenco restano invariati. Un briefing che hai modificato, posticipato o chiuso non cambia, così come quello di una riunione che inizia tra pochi minuti.

I dettagli della riunione mostrano la relativa attività sotto **Attività**, a un tocco di distanza dalla sua chat.
