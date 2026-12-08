---
title: Calendario
area: calendar
summary: La settimana che ti aspetta, tutta in un unico posto: riunioni, attività in scadenza, attività posticipate e promesse.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: a4eab43b6e90404d
---
## Cosa mostra

I tuoi giorni a partire da oggi, con:

- le riunioni dei calendari che hai collegato,
- le attività in scadenza quel giorno e quelle posticipate, nel giorno in cui tornano,
- i check-in sul lavoro che hai delegato,
- le promesse con una data,
- [viaggi ed eventi](calendar.md#trips-and-events) dalle email di prenotazioni e biglietti.

Una riunione presente in due calendari viene mostrata una sola volta. Gli eventi di un calendario condiviso con te sono attenuati e mostrano il nome di chi l’ha condiviso. Non generano mai un’attività. Gli eventi che durano tutto il giorno o più giorni sono mostrati come eventi di un’intera giornata in ogni giorno interessato. In Agenda, un viaggio compare per primo in ciascuno dei suoi giorni. In Settimana e Mese, invece, è rappresentato da un’unica barra, ad esempio «Viaggio a Lisbona».

Un piano fatto insieme è una sola promessa, con l’indicazione «Con» e il nome dell’altra persona. Se la promessa riguarda una riunione di quel giorno con la stessa persona, compare nella riga della riunione.

**In ritardo** compare per prima. Una riunione con un’attività aperta mostra il suo stato: **Preparazione pronta**, **In preparazione** o **Attività**. Un’attività che sembra completata, perché hai già risposto o perché la sua esecuzione l’ha segnata come completata, non viene mostrata come **Scadenza**.

## Agenda, settimana o mese

- **Agenda** mostra ogni giorno. Scorri verso il basso per vedere i giorni successivi, oppure verso l’alto o tocca **Mostra giorni precedenti** per vedere quelli passati. Torna indietro fino a una settimana prima di quando hai collegato il calendario e mostra in alto da quale giorno inizia. Quando è disponibile la [cronologia](history.md), torna indietro di circa un anno.
- **Settimana** mostra una griglia dal lunedì alla domenica. Sul telefono mostra tre giorni.
- **Mese** mostra tutto il mese. Sul computer mostra fino a tre elementi al giorno; sul telefono mostra dei puntini. Tocca un giorno per vedere l’elenco degli elementi.

**Oggi**, ‹ e › in alto ti permettono di scorrere le settimane o i mesi. La visualizzazione che scegli viene ricordata su quel dispositivo.

Nella griglia settimanale, gli eventi alla stessa ora sono affiancati e restano leggibili. Gli altri sono indicati con **+N**. Selezionalo per aprire quel giorno nell’agenda.

## Aprire un elemento

Fai clic su una riga per aprire la chat dell’attività, la promessa, il viaggio o l’evento oppure la riunione. Se non puoi modificare una riunione da qui, ad esempio perché appartiene a un’altra persona o include ospiti, ne vedrai i dettagli: data e ora, luogo e partecipanti. Le persone che conosci tramite Graph, le organizzazioni e i progetti a cui è collegata la riunione rimandano alle rispettive pagine. **Apri in Google Calendar** o **Apri in Outlook**, sotto questi elementi, apre la riunione nel relativo servizio. Aprirla non cambia nulla.

Se una sala riunioni è prenotata per un evento, viene mostrata sotto il luogo, mai come persona o nel tuo Graph.

Un link alla riunione mostra il servizio corrispondente, ad esempio Zoom, Google Meet o Teams, oppure **Videochiamata**. Apri la riunione per partecipare.

I file allegati a un invito di Google Calendar compaiono sotto **File**. Ognuno rimanda al file originale. La tua Machine conserva solo il titolo e il link, mai il file.

## Viaggi ed eventi

Quando ricevi un’email con una prenotazione di volo, hotel, casa vacanze, treno, autobus, traghetto, auto a noleggio, taxi o parcheggio in aeroporto, la tua Machine la aggiunge a un viaggio. Le prenotazioni dello stesso itinerario vengono raggruppate in un viaggio, anche se arrivano da caselle di posta diverse: il treno per l’aeroporto, i voli, l’auto, il soggiorno e il viaggio di ritorno. Le prenotazioni vengono raggruppate se i giorni si sovrappongono o se una inizia quando finisce l’altra.

Il viaggio è rappresentato da un’unica barra che copre tutti i suoi giorni. Aprilo per vedere le prenotazioni in ordine cronologico, con orari, indirizzo, codice di prenotazione e posto.

I biglietti per un concerto, una partita, un festival o una conferenza creano un evento, uno per ciascun evento, con il luogo, il codice di prenotazione, il posto e il numero di biglietti. Un secondo ordine per lo stesso evento viene aggiunto al primo. Un evento prenotato dalla casella di posta di lavoro è contrassegnato come Work, altrimenti come Personal. I biglietti per qualcosa che si svolge durante un viaggio vengono aggiunti al viaggio.

Se un viaggio deve ancora iniziare, la tua Machine indica cosa manca, ad esempio **Nessun alloggio prenotato per 2 notti** o l’assenza di una prenotazione dall’aeroporto all’hotel. Queste righe sono attenuate e contrassegnate come **Nessuna prenotazione**. Se il viaggio non include alcun soggiorno, non viene indicato nulla sulle notti.

- Ogni riga indica da chi proviene la prenotazione, ad esempio **Da Example Tickets**, e apre l’email corrispondente.
- Se dall’email è stata creata un’attività, ad esempio per pagare i biglietti, **Apri l’attività** la mostra.
- Se una prenotazione cambia, la riga si aggiorna. Se viene annullata, scompare. Quando tutte le prenotazioni vengono annullate, scompare anche il viaggio o l’evento.
- Una prenotazione per un’altra persona, ad esempio il volo di un collega inoltrato a te, non viene aggiunta ai tuoi viaggi.

La maggior parte delle conferme include i dettagli in un formato che la tua Machine può leggere senza IA. Se una conferma non è in quel formato, ad esempio un’email inoltrata o proveniente da un piccolo sito di prenotazioni, il tuo [modello](model.md) legge l’email in background, una alla volta, e attende se sei vicino al limite di utilizzo. Quando è disponibile la [cronologia](history.md), le email dell’anno che la tua Machine conserva vengono lette in background.

## Note e trascrizione delle riunioni

I dettagli di una riunione hanno due parti. **Note** è il riepilogo, con decisioni e attività da svolgere. **Trascrizione** riporta parola per parola ciò che è stato detto. All’inizio è chiusa e ne viene mostrata la durata. **Mostra** la apre.

Se non si caricano, la riunione riprova automaticamente per circa mezzo minuto. Dopo, tocca **Riprova**.

Per ognuna puoi usare **Aggiungi note** o **Aggiungi trascrizione**, **Carica file** per un file Markdown o di testo, **Modifica** e **Rimuovi**. Per rimuovere, tocca due volte. I contenuti restano separati. Se puoi modificare la riunione, **Note** sotto il modulo le apre.

Se hai collegato [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md) o [Notion](notion.md), le note del servizio compaiono in Note e la trascrizione in Trascrizione. Sono contrassegnate come **Da Zoom**, **Da Google Meet**, **Da Teams**, **Da Granola** o **Da Notion**. Non sostituiscono mai ciò che hai aggiunto: se sono presenti entrambe, vengono mostrate entrambe.

Le note possono anche essere aggiunte all’evento della riunione nel calendario, dopo il suo inizio, oppure inviate via email da Zoom o Gemini. Al termine della riunione, The Machine crea attività a partire dalle note solo per i passaggi successivi espliciti. Se le stesse note arrivano in due modi, viene creata una sola attività, con la riunione come origine: «Origine: note della riunione».

Una riunione con una trascrizione ma senza note mostra **Genera note**. The Machine le ricava dalla trascrizione: un breve riepilogo, le decisioni e le attività da svolgere, con l’indicazione di chi se ne occupa, nella lingua della riunione.

Compare **Sto scrivendo le note…** e l’elaborazione continua anche se chiudi la riunione. Per una riunione lunga possono servire alcuni minuti e viene usato il tuo modello. Le note indicano **Scritte da The Machine** e non sostituiscono quelle che hai aggiunto.

Puoi chiedere anche alla tua Machine di aggiungerle. Per esempio, chiedi in un’attività: «Aggiungi questa trascrizione alla riunione di oggi sul piano». La trascrizione viene aggiunta in Trascrizione e il riepilogo in Note. Nel Calendario, le riunioni con note o trascrizione mostrano **Note** o **Trascrizione**.

The Machine legge entrambe per individuare i passaggi successivi della riunione. Sono Work o Personal, come la riunione, e vengono condivisi con il team solo se lo è anche la riunione.

La riunione si apre con questi dettagli ovunque la trovi: nella cronologia, nei risultati di una ricerca nei messaggi o come origine di un’attività. **Invito originale** in fondo mostra l’invito così come è arrivato.

## Aggiungere o modificare un evento

Puoi modificare da qui il tuo calendario Google. Outlook e gli altri calendari sono di sola lettura. **Nuovo evento** ne aggiunge uno. Sul telefono si trova sotto **+** nella barra in alto. Scegli il calendario, un titolo e l’orario. Fai clic su un evento senza ospiti nel tuo calendario per modificarlo o **Elimina** per eliminarlo. Per eliminare, tocca due volte.

**Dove** suggerisce luoghi mentre scrivi: prima quelli che hai già usato e le tue organizzazioni, poi gli indirizzi di [OpenStreetMap](https://www.openstreetmap.org), una mappa gratuita. Per cercare i luoghi vengono inviate solo le parole che scrivi. Scegli un suggerimento o lascia il testo che hai inserito.

**Invita** aggiunge persone dal tuo Graph o qualsiasi indirizzo email. È disponibile solo nel tuo calendario. I destinatari dell’invito sono elencati sopra il pulsante, che indica anche quanti sono: **Aggiungi e invita 2**. Google invia gli inviti quando lo tocchi, non prima. Se non ci sono ospiti, nessuno riceve un invito o un aggiornamento.

Un’attività può suggerire anche una modifica, ad esempio aggiungere un punto di ritiro. Mostra esattamente cosa cambierà. La modifica viene applicata solo se tocchi **Aggiungi**, **Salva** o **Elimina**.

Non hai ancora riunioni? Se non hai collegato un calendario, **Collega il tuo calendario** apre Connessioni. Da lì puoi collegare [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) o [un altro calendario](other-calendars.md).

## Sovrapposizioni con l’altro calendario

Se una riunione di lavoro si sovrappone a un evento del calendario personale, o viceversa, The Machine crea un’attività sulla più recente delle due. Può preparare una breve nota per spostarla oppure proporti di rifiutare l’invito. Non viene inviato nulla finché non approvi.

Se un evento si sovrappone a più eventi, viene creata una sola attività, relativa a quell’evento. Se mentre è aperta si verifica una nuova sovrapposizione, questa viene aggiunta all’attività. Quando l’attività è completata o eliminata, viene ricreata solo se una riunione viene creata o modificata in seguito.

Gli eventi che durano tutto il giorno, quelli indicati come libero e quelli provvisori non vengono considerati. Ogni sovrapposizione viene segnalata una sola volta. Non vengono considerati neanche il luogo di lavoro, il tempo per concentrarsi e lo stato Fuori sede di Google. Lo stesso vale per un blocco creato da te che contiene altre riunioni, ad esempio una giornata in ufficio: possono sovrapporsi solo le riunioni al suo interno. Un blocco senza altre persone né riunioni, come un volo, può invece sovrapporsi a un evento con altre persone.

Un’attività Work indica solo che c’è un conflitto, così il tuo team non vede mai l’evento personale. Solo tu puoi vedere con quale evento si sovrappone: i primi due e poi il numero degli altri. Un’attività su cui non hai fatto nulla si chiude automaticamente se il conflitto riguarda un’altra attività o se non c’era davvero.

## Preparati alle riunioni

Prima di una riunione con persone esterne alla tua azienda, The Machine crea un’attività: **Preparati per** la riunione. È un breve briefing:

- **Chi:** chi sono, in base al tuo Graph, con qualche informazione sul loro percorso, se disponibile.
- **Organizzazione:** di cosa si occupa la loro azienda, per chi e a quale prezzo, se sono informazioni utili per la riunione.
- **Finora:** cosa avete discusso, chiesto e proposto, e a che punto siete. Questi messaggi diventano le fonti dell’attività dopo la riunione.
- **Concordato in precedenza:**, **Modificato da allora:** e **Ancora aperto:** cosa è emerso nelle riunioni precedenti con le stesse persone. Ogni riga rimanda alla riunione o al messaggio da cui proviene.
- **Promesse aperte:** cosa tu o le altre persone dovete ancora fare, in base alle promesse sulla tua Machine.
- **Domande aperte:** cosa è ancora senza risposta.
- **Decisioni o materiali da portare:** cosa decidere o portare e cosa potrebbe interessare alle altre persone.

Il briefing arriva la mattina di un giorno lavorativo: il giorno stesso se la riunione è nel pomeriggio, altrimenti il giorno lavorativo precedente. È pensato per essere letto: quando l’hai letto, segna **Fatto**. Se una promessa o una domanda richiede un’azione, ha una sua attività.

Puoi chiedere informazioni sulla riunione nella sua chat o aggiungere ciò che sai. The Machine risponde o integra la tua nota nel briefing, ad esempio in **Decisioni o materiali da portare**, e ne tiene conto. Dal briefing non viene inviato nulla.

Le riunioni precedenti vengono considerate se includono entrambe le persone esterne, indipendentemente dal titolo della riunione o dall’indirizzo che hanno usato. The Machine legge le note presenti sulla tua Machine: le tue, quelle dell’app per riunioni o quelle che ti sono arrivate via email. Se non ce ne sono, legge la trascrizione o le note nell’evento del calendario. Le note più recenti hanno più peso e un punto risolto in seguito non viene mostrato come ancora aperto.

Vengono considerate anche le note e i messaggi della [Storico](history.md), così il briefing può includere riunioni precedenti a quando hai iniziato a usare il servizio.

Un briefing di lavoro non legge note personali né contenuti dalla Machine di un’altra persona. Il testo resta a tua disposizione: non viene trasferito quando fai un passaggio di consegne e non può essere inviato per una revisione. Se non ci sono note, queste sezioni non compaiono.

Il briefing usa le informazioni già presenti sulla tua Machine. Per una prima riunione con qualcuno che lavora in un’azienda, legge anche la home page del sito dell’azienda.

Fa anche una breve ricerca sul web sul nome della persona e sull’azienda. Usa il provider di ricerca che hai configurato in OpenClaw oppure, in mancanza, l’accesso al tuo account ChatGPT o Claude, consumando una piccola parte del relativo piano. Se usi una chiave API OpenAI o un altro modello e non hai configurato un provider, non viene fatta alcuna ricerca. Per disattivare solo la ricerca tramite accesso, imposta `meeting_prep_signin_search` su `false` in `config.json`.

Alla ricerca vengono inviati solo il nome pubblico della persona, il nome dell’azienda e il sito web, mai i tuoi messaggi. I risultati includono un link e vengono riutilizzati per 30 giorni. Con ChatGPT, il modello indica il link e non ne verifica il contenuto: aprilo prima di fare affidamento sulle informazioni. Nella chat dell’attività compare **Ha cercato sul web**.

Così, anche per una prima riunione a cui hai accettato di partecipare, puoi ricevere un briefing prima ancora di aver scambiato una parola: di cosa si occupa l’azienda, cosa significa per te e, se noto, chi è la persona. Se hai solo il nome, conserva i risultati della ricerca solo se rimandano a una persona specifica. Se **Cerca i contatti di lavoro** è disattivato in Impostazioni, Sicurezza, non viene fatta alcuna ricerca né consultazione.

Una riunione ricorrente riceve un briefing solo se dall’ultima volta è successo qualcosa: un messaggio, delle note o una promessa. Il briefing indica le novità, non ripete quello precedente. Arriva dopo la fine della riunione precedente, al massimo per due riunioni ricorrenti al giorno.

Una riunione solo con il tuo team riceve un briefing solo se le note precedenti della stessa serie, o dello stesso titolo con una persona in comune, indicano qualcosa che ti riguarda: un’azione ancora da svolgere, una domanda per te, una decisione ancora da prendere o una promessa che hai fatto. Le azioni che spettano solo ai colleghi non vengono incluse. The Machine non cerca informazioni sui tuoi colleghi e, se possibile, il briefing arriva la mattina della riunione.

Se non c’è nulla di utile da dire, non viene creata un’attività. Le riunioni personali o rifiutate non ne ricevono una. Se una riunione viene spostata, mantiene la stessa attività nel nuovo orario. Un’attività eliminata non ricompare, e quella di una riunione annullata si chiude automaticamente.

Se un aggiornamento modifica i contenuti di un briefing, quelli delle riunioni future ancora aperti vengono riscritti una sola volta con le nuove informazioni. Titolo, fonti e posizione nell’elenco non cambiano. Un briefing che hai modificato, posticipato o chiuso resta com’è, così come quello di una riunione che inizia tra pochi minuti.

I dettagli della riunione mostrano la relativa attività sotto **Attività**. Tocca una volta per aprire la chat.
