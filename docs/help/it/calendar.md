---
title: Calendario
area: calendar
summary: La settimana che ti aspetta, in un unico posto: riunioni, attività in scadenza, attività posticipate e promesse.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 1d7cb1717eb3c888
---
## Cosa mostra

I tuoi giorni a partire da oggi, con:

- le riunioni dei calendari che hai collegato,
- le attività in scadenza quel giorno e quelle posticipate nel giorno in cui tornano,
- gli aggiornamenti sulle attività che hai passato ad altri,
- le promesse con una data,
- [viaggi ed eventi](calendar.md#trips-and-events) dai messaggi di prenotazione e dei biglietti.

Una riunione presente in due calendari viene mostrata una sola volta. Un calendario condiviso con te mostra gli eventi di chi lo ha condiviso in tono attenuato, con il suo nome; questi eventi non generano mai un’attività. Gli eventi di un’intera giornata o di più giorni vengono mostrati come eventi di un’intera giornata, per ogni giorno interessato. In Agenda, un viaggio appare per primo in ciascuno dei suoi giorni; in Settimana e Mese, appare come un’unica fascia su tutti i giorni, per esempio «Viaggio a Lisbona».

Un piano concordato insieme è un’unica promessa, contrassegnata da «Con» e dal nome dell’altra persona. Una promessa relativa a una riunione di quel giorno con la stessa persona appare nella riga della riunione.

**In ritardo** appare per primo. Una riunione con un’attività aperta mostra il relativo stato: **Preparazione pronta**, **In preparazione** o **Attività**. Un’attività che sembra completata, perché hai già risposto o perché la sua esecuzione l’ha trovata completata, non viene mostrata come **Scadenza**.

## Agenda, settimana o mese

- **Agenda** mostra un giorno alla volta. Scorri verso il basso per vedere i giorni successivi o verso l’alto (oppure seleziona **Mostra giorni precedenti**) per vedere quelli precedenti. La visualizzazione torna indietro fino a una settimana prima che tu abbia collegato il calendario; una riga in alto indica da quale giorno. Quando viene caricata la [cronologia](history.md), torna indietro di circa un anno.
- **Settimana** mostra una griglia, da lunedì a domenica. Sul telefono mostra tre giorni.
- **Mese** mostra tutto il mese. Sul computer vengono mostrati fino a tre elementi al giorno; sul telefono, dei punti. Tocca un giorno per vedere il relativo elenco.

**Oggi**, ‹ e › in alto ti permettono di spostarti tra le settimane o i mesi. La visualizzazione che scegli viene ricordata su quel dispositivo.

Nella griglia settimanale, gli eventi che si svolgono nello stesso momento sono affiancati e restano leggibili. Gli altri vengono indicati con **+N**; selezionalo per aprire quel giorno nell’Agenda.

## Aprire un elemento

Seleziona una riga per aprire la chat dell’attività, la promessa, il viaggio o l’evento, oppure la riunione. Una riunione che non puoi modificare qui, per esempio una di un’altra persona o con ospiti, mostra i dettagli: quando e dove si svolge, e chi vi partecipa. Le persone che il tuo Graph conosce, le organizzazioni e i progetti a cui è associata la riunione sono collegamenti alle rispettive pagine. Se l’invito non riporta il nome di una persona, viene mostrato il nome che il tuo Graph le ha assegnato, altrimenti il suo indirizzo.

**Apri in Google Calendar** (oppure **Apri in Outlook**) nel menu **⋮** in alto a destra apre la riunione nell’app corrispondente. La visualizzazione non apporta modifiche.

Una sala riunioni prenotata per una riunione appare sotto la voce «Dove», mai come persona o nel tuo Graph.

Il link alla riunione viene mostrato con il nome del servizio, per esempio Zoom, Google Meet o Teams, oppure come **Videochiamata**. Apri la riunione per partecipare.

I file allegati a un invito di Google Calendar appaiono sotto **File**. Ognuno è un link alla posizione in cui si trova. La tua Machine conserva solo il titolo e il link, mai il file.

## Viaggi ed eventi

Quando ricevi un messaggio di prenotazione per un volo, un hotel, una casa vacanze, un treno, un autobus, un traghetto, un’auto a noleggio, un taxi o un parcheggio in aeroporto, la tua Machine lo aggiunge a un viaggio. Le prenotazioni per lo stesso itinerario vengono raggruppate in un unico viaggio, da qualsiasi casella di posta: il treno per l’aeroporto, i voli, l’auto, il soggiorno e il viaggio di ritorno. Le prenotazioni vengono raggruppate quando le date si sovrappongono o quando una termina il giorno in cui inizia l’altra.

Il viaggio appare come un’unica fascia su tutti i giorni interessati. Aprilo per vedere tutte le prenotazioni in ordine cronologico, con orari, indirizzo, codice di prenotazione e posto.

I biglietti per un concerto, una partita, un festival o una conferenza creano un evento, uno per ciascun evento, con il luogo, il codice di prenotazione, il posto e il numero di biglietti. Un secondo ordine per lo stesso evento viene aggiunto allo stesso evento. Un evento prenotato con la casella di posta di lavoro è di lavoro, altrimenti è personale. I biglietti per un evento durante un viaggio vengono aggiunti al viaggio.

Per un viaggio futuro, la tua Machine indica cosa manca, per esempio **Nessun alloggio prenotato per 2 notti**, oppure che non hai prenotato nulla per andare dall’aeroporto all’hotel. Queste righe sono in tono attenuato e contrassegnate come **Nessuna prenotazione**. Se un viaggio non prevede alcun soggiorno, non vengono mostrate informazioni sulle notti.

- Ogni riga indica da chi proviene la prenotazione, per esempio **Da Example Tickets**, e apre il relativo messaggio.
- Se dal messaggio è stata creata un’attività, per esempio per pagare i biglietti, **Apri l’attività** la mostra.
- Una prenotazione modificata aggiorna la relativa riga; una prenotazione annullata viene rimossa. Quando tutte le prenotazioni vengono annullate, viene rimosso anche il viaggio o l’evento.
- Una prenotazione per un’altra persona, per esempio il volo di un collega che ti è stato inoltrato, non viene aggiunta ai tuoi viaggi.

La maggior parte delle conferme include i dettagli in un formato che la tua Machine legge senza IA. Se non è così, per esempio se si tratta di un messaggio inoltrato o di un piccolo sito di prenotazioni, il tuo [modello](model.md) legge il messaggio in background, pochi alla volta, e attende quando ti avvicini al limite di utilizzo. Una volta caricata la [cronologia](history.md), in background vengono letti anche i messaggi di prenotazione dell’anno conservato dalla tua Machine.

## Note e trascrizione della riunione

I dettagli di una riunione hanno due parti. **Note** è il riepilogo: decisioni e attività da svolgere. **Trascrizione** riporta parola per parola ciò che è stato detto. All’inizio è chiusa e ne viene mostrata la durata; seleziona **Mostra** per aprirla.

Se non si caricano, la Machine riprova automaticamente per circa mezzo minuto. Dopo, seleziona **Riprova**.

Note e trascrizione hanno ciascuna le proprie opzioni **Aggiungi note** o **Aggiungi trascrizione**, **Carica file** per un file Markdown o di testo, **Modifica** e **Rimuovi** (tocca due volte). I contenuti aggiunti a una non vengono spostati nell’altra. In una riunione che puoi modificare, la voce **Note** sotto il modulo le apre.

Se hai collegato [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md) o [Notion](notion.md), le relative note appaiono in Note e la trascrizione in Trascrizione, contrassegnate come **Da Zoom**, **Da Google Meet**, **Da Teams**, **Da Granola** o **Da Notion**. Non sostituiscono mai ciò che hai aggiunto: se sono presenti entrambi i contenuti, vengono mostrati entrambi.

Le note possono anche essere aggiunte all’evento della riunione nel calendario, dopo il suo inizio, oppure arrivare via email da Zoom o Gemini. Dopo la riunione, The Machine crea attività da queste note solo quando indicano chiaramente i prossimi passi. Se le stesse note arrivano in due modi, viene creata un’unica attività, con la riunione come origine: «Origine: note di» seguito dalla riunione.

Anche le promesse fatte per te durante una riunione vengono conteggiate, comprese quelle riportate nelle note inoltrate da un collega. Vengono prima controllate due situazioni: qualcuno con cui non hai mai avuto a che fare dice che hai accettato del lavoro non retribuito, uno sconto o un pagamento; oppure ti viene chiesto di inviare qualcosa a un indirizzo che non hai mai usato.

Una riunione con una trascrizione ma senza note mostra **Genera note**. The Machine crea le note dalla trascrizione: un breve riepilogo, le decisioni e le attività da svolgere, con l’indicazione di chi se ne occupa, nella lingua della riunione.

Viene mostrato **Sto scrivendo le note…** e la generazione continua anche se chiudi la riunione. Per una riunione lunga possono volerci alcuni minuti e viene usato il tuo modello. Le note riportano **Scritto da The Machine** e non sostituiscono quelle che hai aggiunto.

Puoi anche chiedere alla Machine di aggiungerle. Per esempio, in un’attività puoi scrivere «aggiungi questa trascrizione alla riunione del consiglio di oggi». La trascrizione viene aggiunta in Trascrizione e il riepilogo in Note. Nel Calendario, le riunioni che le includono mostrano **Note** o **Trascrizione**.

La Machine legge entrambe per individuare le attività successive alla riunione. Sono di lavoro o personali come la riunione e vengono condivise con il tuo team solo se lo è anche la riunione.

Puoi aprire i dettagli della riunione ovunque la trovi: nella cronologia, nei risultati di ricerca dei messaggi o come origine di un’attività. **Invito originale** nel menu **⋮** in alto a destra mostra l’invito così come è arrivato. Sul telefono si apre in una schermata a parte: seleziona **Indietro** in alto a sinistra o il tasto Indietro del telefono per tornare alla schermata precedente.

## Aggiungere o modificare un evento

Puoi modificare qui il tuo calendario Google. Outlook e gli altri calendari mostrano solo gli eventi. **Nuovo evento** ne aggiunge uno (sul telefono, si trova sotto **+** nella barra superiore): scegli il calendario, un titolo e l’orario. Seleziona un evento senza ospiti in quel calendario per modificarlo o **Elimina** (tocca due volte).

**Dove** suggerisce i luoghi mentre scrivi: prima quelli che hai già usato e le tue organizzazioni, poi gli indirizzi di [OpenStreetMap](https://www.openstreetmap.org), una mappa gratuita. Per cercarli vengono inviate solo le parole che scrivi. Scegli un suggerimento oppure lascia il testo che hai inserito.

**Invita** aggiunge persone dal tuo Graph o qualsiasi indirizzo email. Questa opzione è disponibile solo nel tuo calendario. I destinatari dell’invito sono elencati sopra il pulsante, che indica anche quanti sono: **Aggiungi e invita 2**. Google invia gli inviti quando tocchi il pulsante, non prima. Se non ci sono ospiti, nessuno riceve un invito o un aggiornamento.

Anche un’attività può proporre una modifica, per esempio un luogo di ritiro da aggiungere. Viene mostrato esattamente cosa cambierà e la modifica viene applicata solo se selezioni **Aggiungi**, **Salva** o **Elimina**.

Non hai ancora riunioni? Se non hai un calendario, **Collega il tuo calendario** apre Connessioni: collega [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) o [un altro calendario](other-calendars.md).

## Sovrapposizioni con l’altro calendario

Quando una riunione di lavoro si sovrappone a un impegno del calendario personale, o viceversa, The Machine crea un’attività relativa all’evento più recente. Può preparare una breve nota per spostarlo oppure proporti di rifiutarlo. Non viene inviato nulla finché non approvi.

Se un evento si sovrappone a più eventi, viene creata un’unica attività relativa a quell’evento. Se si verifica una nuova sovrapposizione mentre l’attività è aperta, viene aggiunta alla stessa. Una volta completata o ignorata, si ripresenta solo se una riunione viene creata o modificata in seguito.

Gli eventi di un’intera giornata, liberi o provvisori non vengono conteggiati e ogni sovrapposizione viene segnalata una sola volta. Non vengono conteggiati neanche il luogo di lavoro, il tempo per concentrarti e l’assenza dall’ufficio impostati in Google. Nemmeno un blocco creato da te che include altre riunioni, per esempio una giornata in ufficio, viene conteggiato: possono sovrapporsi solo le riunioni al suo interno. Un blocco senza altre persone né riunioni, per esempio un volo, può invece sovrapporsi a un evento con altre persone.

Un’attività di lavoro segnala solo che c’è un conflitto, quindi il tuo team non vede mai l’evento personale. Solo tu puoi vedere con cosa si sovrappone: vengono mostrati i primi due eventi e poi quanti altri ce ne sono. Un’attività su cui non hai fatto nulla si chiude da sola se la sovrapposizione riguarda un’altra attività o se in realtà non c’era.

## Preparazione delle riunioni

Prima di una riunione con persone esterne alla tua azienda, The Machine crea un’attività: **Preparazione per** la riunione. È un breve briefing con:

- **Chi:** chi sono, in base al tuo Graph, con informazioni sul loro percorso quando disponibili.
- **Organizzazione:** di cosa si occupa la loro azienda, per chi e a quale prezzo, quando è importante per la riunione.
- **Finora:** cosa avete discusso, chiesto e offerto, e a che punto siete. Dopo la riunione, questi messaggi diventano le fonti dell’attività.
- **Concordato in precedenza:**, **Modificato da allora:** e **Ancora aperto:** cosa è emerso nelle riunioni precedenti con le stesse persone. Ogni riga indica la riunione o il messaggio da cui proviene.
- **Promesse aperte:** cosa resta da fare a te o a loro, in base alle promesse sulla tua Machine.
- **Domande aperte:** cosa è ancora senza risposta.
- **Da decidere o portare:** cosa definire o portare con te e cosa probabilmente sarà importante per loro.

Il briefing arriva la mattina di un giorno lavorativo: il giorno stesso della riunione se è nel pomeriggio, altrimenti il giorno lavorativo precedente. È solo da leggere: seleziona **Fatto** quando l’hai letto. Un’eventuale promessa o domanda che richiede un’azione ha una sua attività.

Chiedi informazioni sulla riunione nella relativa chat oppure aggiungi ciò che sai: The Machine risponde o integra la tua nota nel briefing, per esempio in **Da decidere o portare**, e ne tiene conto. Dal briefing non viene inviato nulla.

Vengono considerate le riunioni precedenti a cui ha partecipato una persona esterna, indipendentemente dal nome della riunione e dall’indirizzo usato. La Machine legge le note che ha a disposizione: le tue, quelle dell’app per riunioni o quelle che ti ha inviato via email. Se non ci sono, legge la trascrizione o le note nell’evento di calendario. Le note più recenti hanno più peso e un punto risolto in seguito non viene mostrato come ancora aperto.

Vengono considerate anche le note e i messaggi della [Storico](history.md), così il briefing tiene conto delle riunioni precedenti a quando hai iniziato a usare la Machine.

Un briefing di lavoro non legge note personali né contenuti della Machine di un’altra persona. Il testo resta con te: non viene incluso in un passaggio di consegne e non può essere inviato per una revisione. Se non ci sono note, queste sezioni non vengono mostrate.

Il briefing usa le informazioni già presenti sulla tua Machine. Per il primo incontro con una persona di un’azienda, legge anche la pagina iniziale del sito dell’azienda.

Fa anche una breve ricerca sul web sul nome della persona e sull’azienda. Usa il provider di ricerca configurato in OpenClaw oppure, se non è configurato, il tuo accesso a ChatGPT o Claude, che usa una piccola parte del tuo piano. Se hai una chiave API di OpenAI o un altro modello ma non hai configurato un provider, non viene fatta alcuna ricerca. Per disattivare solo la ricerca tramite accesso, imposta `meeting_prep_signin_search` su `false` in `config.json`.

Alla ricerca vengono inviati solo il nome pubblico della persona, il nome dell’azienda e il sito web, mai i tuoi messaggi. I risultati includono un link e vengono riutilizzati per 30 giorni. Con ChatGPT è il modello a indicare il link e nessuno ne verifica l’affidabilità: aprilo prima di fidarti delle informazioni. Nella chat dell’attività viene mostrato **Ha cercato sul web**.

Così, una prima riunione a cui hai accettato di partecipare può avere un briefing prima ancora che tu abbia scambiato una parola con l’altra persona: di cosa si occupa l’azienda, cosa significa per te e, quando è noto, chi è la persona. Se è disponibile solo il nome, i risultati della ricerca vengono usati solo se rimandano a una sola persona. Se **Cerca i contatti di lavoro** è disattivato (in Impostazioni, Sicurezza), non vengono cercate né consultate informazioni.

Una riunione ricorrente ha un briefing solo se dall’ultima volta è successo qualcosa: un messaggio, delle note o una promessa. Il briefing indica le novità, non ripete quello precedente. Arriva dopo la riunione precedente, al massimo per due riunioni ricorrenti al giorno.

Una riunione con il solo team ha un briefing solo se le note precedenti della stessa serie (o con lo stesso titolo, con almeno una delle persone presenti) segnalano qualcosa che ti riguarda: un’attività che devi svolgere, una domanda per te, una decisione ancora da prendere o una promessa che hai fatto. Le attività che spettano solo ai colleghi non generano un briefing. La Machine non cerca informazioni sui colleghi e, quando possibile, il briefing arriva la mattina della riunione.

Se non c’è nulla di utile da segnalare, non viene creata un’attività. Le riunioni personali e quelle rifiutate non ne generano. Se una riunione viene spostata, la sua attività resta la stessa e viene aggiornata al nuovo orario. Un’attività ignorata non si ripresenta; quella di una riunione annullata si chiude da sola.

Se un aggiornamento modifica il contenuto di un briefing, quelli delle riunioni future ancora aperti vengono riscritti una sola volta nella nuova versione. Titolo, fonti e posizione nell’elenco restano invariati. Un briefing che hai modificato, posticipato o chiuso non cambia, così come quello di una riunione che inizia nei prossimi minuti.

Nei dettagli della riunione, la relativa attività appare sotto **Attività**. Tocca una volta per aprirne la chat.
