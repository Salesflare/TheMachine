---
title: Calendario
area: calendar
summary: La settimana che ti aspetta, tutta in un posto: riunioni, attività in scadenza, attività posticipate e promesse.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 18e2b2c51bcdccd9
---
## Cosa mostra

I tuoi giorni da oggi in poi, con:

- le riunioni dei calendari che hai collegato,
- le attività in scadenza quel giorno e quelle posticipate nel giorno in cui ricompaiono,
- i promemoria sul lavoro che hai passato ad altri,
- le promesse con una data,
- [viaggi ed eventi](calendar.md#trips-and-events) dalle email di prenotazioni e biglietti.

Una riunione presente in due calendari viene mostrata una sola volta. Un calendario condiviso con te mostra gli eventi di chi lo ha condiviso in modo attenuato, con il suo nome. Questi eventi non generano mai un’attività. Gli eventi di un’intera giornata e quelli di più giorni sono mostrati come eventi di un’intera giornata, per ogni giorno che coprono. In Agenda, un viaggio è in cima a ciascuno dei suoi giorni; in Settimana e Mese, è una fascia che li attraversa, come «Viaggio a Lisbona».

Un programma concordato insieme è una sola promessa, contrassegnata da «Con» e dal nome dell’altra persona. Una promessa su una riunione di quel giorno con la stessa persona compare nella riga della riunione.

**In ritardo** viene mostrato per primo. Una riunione con un’attività aperta mostra il suo stato: **Preparazione pronta**, **In preparazione** mentre The Machine ci lavora, oppure **Attività**. Un’attività che sembra completata, perché hai già risposto o perché durante l’esecuzione è risultata completata, non viene mostrata come **Scadenza**.

## Agenda, settimana o mese

- **Agenda** mostra un elenco di ogni giorno. Scorri verso il basso per vedere i giorni successivi, oppure verso l’alto o tocca **Mostra giorni precedenti** per vedere quelli precedenti. Torna indietro fino a una settimana prima di quando hai collegato il calendario e mostra in cima una riga con il primo giorno incluso. Una volta caricata la [cronologia](history.md), torna indietro di circa un anno.
- **Settimana** mostra una griglia dal lunedì alla domenica. Sul telefono mostra tre giorni.
- **Mese** mostra tutto il mese. Su un computer mostra fino a tre elementi al giorno; sul telefono mostra dei puntini. Tocca un giorno per vedere il relativo elenco.

**Oggi**, ‹ e › in alto ti permettono di spostarti tra le settimane o i mesi. La visualizzazione scelta viene ricordata su quel dispositivo.

Nella griglia settimanale, gli eventi che si svolgono alla stessa ora sono affiancati e restano leggibili. Gli altri sono indicati con **+N**. Toccalo per aprire quel giorno nell’agenda.

## Aprire un elemento

Fai clic su una riga per aprire la chat dell’attività, la promessa, il viaggio o l’evento oppure la riunione. Se non puoi modificare una riunione da qui, per esempio perché appartiene a un’altra persona o ha invitati, ne vedi i dettagli: quando si svolge, dove e chi partecipa. Le persone che Graph conosce e le organizzazioni e i progetti associati alla riunione sono link alle relative pagine. Se nell’invito non è indicato un nome, viene mostrato quello che Graph ha per la persona, oppure il suo indirizzo.

Per una riunione con un’attività, la riga apre la riunione; tocca l’etichetta (**Attività**, **Preparazione pronta**) per aprire l’attività. Sul telefono, apri la riunione e tocca l’attività sotto **Attività**.

**Apri in Google Calendar** (o **Apri in Outlook**) nel menu **⋮** in alto a destra apre la riunione nell’app corrispondente. Aprirla non comporta alcuna modifica.

La sala riunioni prenotata per una riunione compare sotto il luogo, mai come persona o in Graph.

Il link della riunione mostra il servizio corrispondente, per esempio Zoom, Google Meet o Teams, oppure **Videochiamata**. Apri la riunione per partecipare.

I file allegati a un invito di Google Calendar compaiono sotto **File**. Ognuno è un link alla posizione in cui si trova. La tua Machine conserva solo il titolo e il link, mai il file.

## Viaggi ed eventi

Quando nella tua posta arriva una prenotazione di un volo, un hotel, una casa vacanze, un treno, un autobus, un traghetto, un’auto a noleggio, un taxi o un parcheggio in aeroporto, la tua Machine la aggiunge a un viaggio. Le prenotazioni dello stesso itinerario vengono riunite in un unico viaggio, indipendentemente dalla casella di posta: il treno per l’aeroporto, i voli, l’auto, il soggiorno e il viaggio di ritorno. Le prenotazioni vengono raggruppate se i loro giorni si sovrappongono o se una comincia quando l’altra finisce.

Il viaggio appare come un’unica fascia che attraversa i suoi giorni. Aprilo per vedere le prenotazioni in ordine cronologico, con orari, indirizzo, codice di prenotazione e posto.

I biglietti per un concerto, una partita, un festival o una conferenza creano un evento, uno per ciascun evento, con il luogo, il codice di prenotazione, il posto e il numero di biglietti. Un secondo ordine per lo stesso evento viene aggiunto allo stesso evento. Un evento prenotato tramite la casella di lavoro è di lavoro; altrimenti è personale. I biglietti per qualcosa che si svolge durante un viaggio vengono aggiunti al viaggio.

Per un viaggio futuro, la tua Machine indica cosa manca, per esempio **Nessun alloggio prenotato per 2 notti** oppure nessuna prenotazione per andare dall’aeroporto all’hotel. Queste righe sono attenuate e contrassegnate con **Nessuna prenotazione**. Se un viaggio non prevede alcun pernottamento, non viene mostrato nulla sulle notti.

- Ogni riga indica da chi proviene la prenotazione, per esempio **Da Example Tickets**, e apre l’email corrispondente.
- Se dall’email è stata creata un’attività, per esempio per pagare i biglietti, **Apri l’attività** la mostra.
- Se una prenotazione cambia, la relativa riga viene aggiornata. Se viene annullata, la riga scompare. Quando tutte le prenotazioni sono annullate, scompare anche il viaggio o l’evento.
- Una prenotazione per un’altra persona, per esempio il volo di un collega che ti è stato inoltrato, non compare nei tuoi viaggi.

La maggior parte delle email di conferma contiene i dettagli in un formato che la tua Machine legge senza IA. Per le email che non lo consentono, come quelle inoltrate o provenienti da un piccolo sito di prenotazioni, il tuo [modello](model.md) le legge in background, poche alla volta, e aspetta quando sei vicino al limite di utilizzo. Una volta caricata la [cronologia](history.md), in background vengono lette anche le email di prenotazione dell’anno conservato dalla tua Machine.

## Note e trascrizione della riunione

I dettagli di una riunione hanno due parti. **Note** è il riepilogo, con decisioni e attività da svolgere. **Trascrizione** riporta parola per parola ciò che è stato detto. All’inizio è chiusa e ne viene mostrata la durata; tocca **Mostra** per aprirla.

Se non si caricano, la riunione riprova automaticamente per circa mezzo minuto. Poi tocca **Riprova**.

Note e trascrizione hanno ciascuna le proprie opzioni **Aggiungi note** o **Aggiungi trascrizione**, **Carica file** per un file Markdown o di testo, **Modifica** e **Rimuovi** (tocca due volte). I contenuti aggiunti a una restano lì. In una riunione che puoi modificare, tocca **Note** sotto il modulo per aprirle.

Se hai collegato [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), le note del servizio compaiono in Note e la trascrizione in Trascrizione, contrassegnate con **Da Zoom**, **Da Google Meet**, **Da Teams**, **Da Granola**, **Da Fireflies** o **Da Notion**. Non sostituiscono mai ciò che hai aggiunto tu: se sono presenti entrambe, vengono mostrate entrambe.

Le note possono anche arrivare nell’evento della riunione sul calendario, essere aggiunte dopo l’inizio della riunione oppure arrivare via email da Zoom o Gemini. Al termine della riunione, The Machine crea attività dalle note solo per i passi successivi chiari. Se le stesse note arrivano in due modi diversi, viene creata una sola attività, con la riunione come fonte: «Fonte: note di» seguito dalla riunione.

Anche le promesse fatte per te durante una riunione contano, comprese quelle nelle note che ti inoltra un collega. Due situazioni vengono prima verificate: quando qualcuno con cui non hai mai avuto a che fare dice che hai accettato del lavoro gratuito, un prezzo più basso o un pagamento, e quando ti viene chiesto di inviare qualcosa a un indirizzo che non hai mai usato.

Quando arrivano note o una trascrizione di una riunione, The Machine scrive automaticamente le sue note, contrassegnate con **The Machine, con contesto**. Compaiono accanto alle tue e a quelle dell’app, senza sostituirle.

Le note includono un breve riepilogo, le decisioni e le attività da svolgere con i nomi di chi se ne occupa, nella lingua della riunione, oltre a una o due sezioni adatte al tipo di riunione, per esempio le obiezioni emerse durante una chiamata di vendita. Per indicare correttamente nomi e ruoli, legge la trascrizione o, se non è disponibile, le note dell’app, chi è stato invitato secondo Graph, le riunioni precedenti con quelle persone e le promesse ancora aperte.

I nomi che la trascrizione ha riportato in modo errato vengono corretti in base a Graph. Se non ne è sicura, lo dice: «Dentrion (probabilmente Deltrian)». Ai partecipanti senza nome viene assegnato un nome solo quando la loro identità è chiara. Il lavoro o l’organizzazione di una persona, se menzionati durante la riunione, compaiono sotto **Persone** e vengono aggiunti a Graph.

**Verificato rispetto alla presentazione** elenca i numeri, i nomi o i fatti menzionati nella riunione che non corrispondono a un file condiviso. Vengono controllati i file inviati via email agli invitati in prossimità della riunione e i tuoi documenti pertinenti, da [Docs](docs.md), [Notion](notion.md) o [Obsidian](obsidian.md). Sono indicati i file controllati.

La verifica viene eseguita una volta per riunione, con il tuo modello in background meno costoso e rispettando i limiti di utilizzo. Durante la scrittura, nella riunione compare **Sto scrivendo le note…**. Se non è riuscita, è disponibile **Riprova**.

Puoi anche chiedere a The Machine di aggiungerle. Per esempio, chiedi in un’attività: «aggiungi questa trascrizione alla riunione del consiglio di oggi». Una trascrizione viene aggiunta in Trascrizione e un riepilogo in Note. Nel Calendario, una riunione con questi contenuti mostra **Note** o **Trascrizione**.

The Machine legge entrambi per individuare le attività da svolgere dopo la riunione. Sono di lavoro o personali come la riunione e vengono condivise con il team solo se lo è anche la riunione.

Puoi aprire una riunione con questi dettagli ovunque la trovi: nella cronologia, nei risultati di una ricerca nei messaggi o come fonte di un’attività. **Invito originale** nel menu **⋮** in alto a destra mostra l’invito così com’è arrivato. Sul telefono si apre in una schermata a sé: tocca **Indietro** in alto a sinistra o usa il tasto Indietro del telefono per tornare alla schermata precedente.

## Aggiungere o modificare un evento

Da qui puoi modificare il tuo calendario Google. Outlook e gli altri calendari sono di sola lettura. **Nuovo evento** ne aggiunge uno (sul telefono si trova sotto **+** nella barra in alto): scegli il calendario, un titolo e l’orario. Fai clic su un evento senza invitati in quel calendario per modificarlo o **Elimina** per cancellarlo (tocca due volte).

Mentre scrivi, **Dove** suggerisce dei luoghi: prima quelli che hai già usato e le tue organizzazioni, poi gli indirizzi di [OpenStreetMap](https://www.openstreetmap.org), una mappa gratuita. Per cercarli vengono inviate solo le parole che scrivi. Scegli uno dei suggerimenti oppure lascia il testo che hai inserito.

Con una Machine ospitata autonomamente puoi anche scegliere il tuo servizio Photon per cercare indirizzi oppure disattivarlo: `place_search` in `config.json`.

**Invita** aggiunge persone da Graph o qualsiasi indirizzo email. L’opzione è disponibile solo nel tuo calendario. Gli invitati sono elencati sopra il pulsante, che indica quanti sono: **Aggiungi e invita 2**. Google invia gli inviti quando tocchi il pulsante, non prima. Se non ci sono invitati, nessuno viene invitato o riceve aggiornamenti.

Un’attività può anche proporre una modifica, per esempio aggiungere un ritiro. Vengono mostrate esattamente le modifiche e vengono applicate solo se tocchi **Aggiungi**, **Salva** o **Elimina**. Nel tuo calendario Google puoi anche [invitare persone](google-calendar.md#invite-people-from-a-to-do) da un’attività.

Non hai ancora riunioni? Se non hai collegato un calendario, **Collega il tuo calendario** apre Connessioni: collega [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) o [un altro calendario](other-calendars.md).

## Conflitti con l’altro calendario

Quando una riunione di lavoro si sovrappone a qualcosa nel tuo calendario personale, o viceversa, The Machine crea un’attività sulla più recente delle due. Può preparare una breve nota per spostarla oppure proporti di rifiutarla. Non viene inviato nulla finché non approvi.

Se un evento si sovrappone a più altri eventi, viene creata un’unica attività su quell’evento. Se si presenta una nuova sovrapposizione mentre l’attività è aperta, viene aggiunta. Una volta completata o scartata, solo una riunione creata o modificata in seguito la fa ricomparire.

Gli eventi di un’intera giornata, quelli indicati come libero e quelli provvisori non vengono conteggiati. Ogni conflitto viene segnalato una sola volta. Anche il luogo di lavoro, il tempo dedicato alla concentrazione e l’assenza dall’ufficio impostati in Google non vengono conteggiati. Lo stesso vale per un blocco creato da te che comprende altre riunioni, come una giornata in ufficio: solo le riunioni al suo interno possono creare conflitti. Un blocco senza altri partecipanti né riunioni, come un volo, crea comunque un conflitto con un evento a cui partecipano altre persone.

Un’attività di lavoro indica solo che c’è un conflitto, così il tuo team non vede mai l’evento personale. Solo tu puoi vedere con cosa entra in conflitto: i primi due eventi e il numero di quelli successivi. Un’attività su cui non hai fatto nulla si chiude automaticamente se il conflitto riguarda un’altra attività o se non c’era un conflitto.

## Preparati per le riunioni

Prima di una riunione con persone esterne alla tua azienda, The Machine crea un’attività: **Preparati per** la riunione. È un breve briefing:

- **Chi:** chi sono, in base a Graph, con informazioni sul loro percorso se disponibili.
- **Organizzazione:** cosa fa la loro azienda, per chi e a quale prezzo, se è rilevante per la riunione.
- **Finora:** cosa avete discusso, chiesto e offerto, e a che punto siete. Dopo la riunione, questi messaggi diventano fonti dell’attività.
- **Concordato in precedenza:**, **Modificato da allora:** e **Ancora aperto:** i risultati delle riunioni precedenti con le stesse persone, con la riunione o il messaggio di provenienza indicato per ogni riga.
- **Promesse aperte:** ciò che tu o loro dovete ancora fare, in base alle promesse sulla tua Machine.
- **Domande aperte:** ciò che è ancora senza risposta.
- **Decidere o portare:** cosa definire o portare con te e a cosa probabilmente daranno importanza.

Se in seguito arrivano nuovi messaggi sulla riunione, il loro contenuto viene aggiunto in cima sotto **Modificato da allora:** e il resto del briefing rimane invariato.

Il briefing arriva la mattina di un giorno lavorativo: il giorno stesso se la riunione si svolge nel pomeriggio, altrimenti il giorno lavorativo precedente. Serve solo per essere letto: tocca **Fatto** quando l’hai letto. Se contiene una promessa o una domanda che richiede un’azione, viene creata un’attività separata.

Fai una domanda sulla riunione nella relativa chat o aggiungi ciò che sai. The Machine risponde o integra la tua nota nel briefing, per esempio in **Decidere o portare**, e impara da quanto aggiungi. Dal briefing non viene inviato nulla.

Le riunioni precedenti vengono considerate quando hanno partecipato le stesse persone esterne, indipendentemente dal nome della riunione o dall’indirizzo usato. Vengono lette le note disponibili sulla tua Machine: le tue, quelle dell’app per riunioni o quelle inviate via email. Se non ce ne sono, vengono consultate la trascrizione o le note nell’evento del calendario. Le note più recenti hanno più peso e un punto risolto in seguito non viene mostrato come ancora aperto.

Vengono considerate anche le note e i messaggi della [Storico](history.md), così il briefing può includere riunioni precedenti al tuo inizio.

Un briefing di lavoro non legge note personali né contenuti dalla Machine di altre persone. Potresti leggerlo su uno schermo condiviso, quindi non include neanche le email della casella di lavoro che hanno generato solo attività personali, per esempio una domanda sulle foto di una festa. Il testo resta sulla tua Machine: un passaggio non lo include e non può essere inviato per una revisione. Se non ci sono note, queste righe non compaiono.

Il briefing usa le informazioni già presenti sulla tua Machine. Per una prima riunione con qualcuno che lavora in un’azienda, consulta anche la pagina iniziale del sito web dell’azienda.

Inoltre, fa una breve ricerca sul web sul nome della persona e sull’azienda. Usa il tuo accesso a ChatGPT o Claude e consuma una piccola parte del relativo piano. Se hai configurato un provider di ricerca in OpenClaw, usa quello. Se non hai un provider e usi una chiave API di OpenAI o un altro modello, non viene effettuata alcuna ricerca. Per disattivare solo la ricerca tramite accesso, imposta `meeting_prep_signin_search` su `false` in `config.json`.

La ricerca usa solo il nome pubblico della persona, il nome dell’azienda e il relativo sito web, mai i tuoi messaggi. I risultati includono un link e vengono riutilizzati per 30 giorni. Con ChatGPT, il modello indica il link, ma nessuno ne verifica il contenuto: aprilo prima di basarti sulle informazioni che contiene. Nella chat dell’attività compare **Ha cercato sul web**.

Così una prima riunione a cui hai accettato di partecipare può avere un briefing prima ancora che tu abbia scambiato una parola con la persona: cosa fa la sua azienda, cosa significa per te e, se disponibile, chi è. Se è indicato solo il nome, le informazioni trovate vengono conservate solo se la ricerca fa riferimento a un’unica persona. Se **Cerca i contatti di lavoro** è disattivato in Impostazioni, Sicurezza, non viene cercato né consultato nulla.

Una riunione ricorrente genera un briefing solo se, dall’ultima riunione, c’è stata una novità: un messaggio, delle note o una promessa. Il briefing indica cosa c’è di nuovo, non ripete quello precedente. Arriva dopo la riunione precedente, al massimo per due riunioni ricorrenti al giorno.

Una riunione con solo il tuo team ha un briefing solo se le note precedenti della stessa serie, o dello stesso titolo con una persona in comune, contengono un punto che ti riguarda: un’attività ancora da fare, una domanda per te, una decisione ancora da prendere o una promessa che hai fatto. Le attività che spettano solo ai colleghi non generano un briefing. Non vengono cercate informazioni sui colleghi e il briefing arriva la mattina della riunione, se possibile.

Se non c’è nulla di utile da dire, non viene creata un’attività. Le riunioni personali e quelle rifiutate non ne generano. Se una riunione viene spostata, mantiene la stessa attività, aggiornata al nuovo orario. Un’attività scartata non ricompare e quella di una riunione annullata si chiude automaticamente.

Se un aggiornamento modifica i contenuti di un briefing, quelli delle riunioni future vengono riscritti una sola volta con le nuove informazioni. Titolo, fonti e posizione nell’elenco restano invariati. Il briefing che hai modificato, posticipato o chiuso non cambia, e neanche quello di una riunione che inizia nei prossimi minuti.

I dettagli della riunione mostrano la relativa attività sotto **Attività**, raggiungibile con un tocco dalla chat.
