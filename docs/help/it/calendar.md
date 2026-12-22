---
title: Calendario
area: calendar
summary: La settimana che ti aspetta, in un unico posto: riunioni, attività in scadenza, attività posticipate e promesse.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, meeting_rehearsal.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 77b3a5bd165b1311
---
## Cosa mostra

Le tue giornate a partire da oggi, con:

- le riunioni dei calendari che hai collegato,
- le attività in scadenza quel giorno e quelle posticipate, nel giorno in cui tornano,
- i controlli sulle attività che hai passato ad altri,
- le promesse con una data,
- [viaggi ed eventi](calendar.md#trips-and-events) ricavati dalle email di prenotazioni e biglietti.

Se una riunione è presente in due calendari, viene mostrata una sola volta. Un calendario condiviso con te mostra gli eventi di chi lo ha condiviso in modo attenuato, con il suo nome; questi eventi non generano mai attività. Gli eventi che durano tutto il giorno o più giorni sono mostrati come eventi di un’intera giornata, in ogni giorno interessato. In Agenda, un viaggio compare per primo in ciascuno dei suoi giorni; in Settimana e Mese è mostrato come un’unica fascia che li attraversa, per esempio «Viaggio a Lisbona».

Un piano concordato insieme è una sola promessa, contrassegnata da «Con» e dal nome dell’altra persona. Una promessa relativa a una riunione di quel giorno con la stessa persona compare sulla riga della riunione.

Le attività **In ritardo** vengono prima. Se una riunione ha un’attività aperta, la riunione la mostra con l’etichetta **Preparazione pronta**, **In preparazione** mentre The Machine ci lavora oppure **Attività**. Le attività che sembrano completate, perché hai già risposto o perché l’esecuzione le ha trovate completate, non vengono mostrate come **Scadenza**.

## Agenda, settimana o mese

- **Agenda** elenca ogni giorno. Scorri verso il basso per vedere i giorni successivi, oppure verso l’alto o tocca **Mostra giorni precedenti** per quelli passati. Torna indietro fino a una settimana prima di aver collegato il calendario; una riga in alto indica da quale giorno. Una volta caricata la [cronologia](history.md), torna indietro di circa un anno.
- **Settimana** mostra una griglia da lunedì a domenica. Sul telefono mostra tre giorni.
- **Mese** mostra tutto il mese. Sul computer mostra fino a tre elementi al giorno; sul telefono mostra dei punti. Tocca un giorno per vedere l’elenco degli elementi.

**Oggi**, ‹ e › in alto ti permettono di spostarti tra le settimane o i mesi. La visualizzazione che scegli viene ricordata su quel dispositivo.

Nella griglia settimanale, gli eventi che si svolgono alla stessa ora sono affiancati e restano leggibili. Gli altri vengono raggruppati in **+N**; toccando questa voce si apre quel giorno nell’agenda.

## Apri un elemento

Fai clic su una riga per aprire la chat dell’attività, la promessa, il viaggio o l’evento oppure la riunione. Se non puoi modificare una riunione qui, per esempio perché è di un’altra persona o ha degli invitati, puoi vederne i dettagli: data e ora, luogo e partecipanti. Le persone presenti nel tuo Graph e le organizzazioni e i progetti associati alla riunione rimandano alle rispettive pagine. Se l’invito non riporta il nome di una persona, viene mostrato il nome che ha nel tuo Graph, se disponibile, altrimenti il suo indirizzo.

Se una riunione ha un’attività, toccando la riga si apre la riunione; la sua etichetta (**Attività**, **Preparazione pronta**) apre invece l’attività. Sul telefono, apri la riunione e tocca l’attività sotto **Attività**.

L’opzione **Apri in Google Calendar** o **Apri in Outlook** nel menu **⋮** in alto a destra apre la riunione nel calendario corrispondente. Aprirla non modifica nulla.

Una sala riunioni prenotata per una riunione compare sotto il luogo, mai come persona o nel tuo Graph.

Il link a una riunione viene mostrato con il nome del servizio, come Zoom, Google Meet o Teams, oppure con l’etichetta **Videochiamata**. Apri la riunione per partecipare.

Gli allegati di un invito di Google Calendar compaiono sotto **File**; ognuno rimanda al file originale. La tua Machine conserva solo il titolo e il link, mai il file.

## Viaggi ed eventi

Quando nella tua posta arriva una prenotazione di volo, hotel, casa vacanze, treno, autobus, traghetto, auto a noleggio, taxi o parcheggio in aeroporto, la tua Machine la aggiunge a un viaggio. Le prenotazioni dello stesso itinerario vengono raggruppate in un unico viaggio, da una qualsiasi delle tue caselle email: il treno per l’aeroporto, i voli, l’auto, il soggiorno e il viaggio di ritorno. Le prenotazioni vengono raggruppate quando i loro giorni si sovrappongono o quando una inizia nel giorno in cui finisce l’altra.

Il viaggio viene mostrato come un’unica fascia che attraversa i suoi giorni. Aprilo per vedere ogni prenotazione in ordine cronologico, con orari, indirizzo, codice di prenotazione e posto.

I biglietti per un concerto, una partita, un festival o una conferenza creano un evento, uno per ciascun evento, con il luogo, il codice di prenotazione, il posto e il numero di biglietti. Un secondo ordine per lo stesso evento viene aggiunto allo stesso evento. Un evento prenotato nella casella di lavoro è classificato come Lavoro; altrimenti è Personale. I biglietti per qualcosa che si svolge durante un viaggio vengono aggiunti al viaggio.

Se un viaggio è ancora da fare, la tua Machine indica cosa manca, per esempio **Nessun alloggio prenotato per 2 notti**, oppure che non è stato prenotato nulla per andare dall’aeroporto all’hotel. Queste righe sono attenuate e contrassegnate con **Nessuna prenotazione**. Se un viaggio non prevede pernottamenti, non viene indicato nulla sulle notti.

- Ogni riga indica da chi proviene la prenotazione, per esempio **Da Example Tickets**, e apre l’email corrispondente.
- Se dall’email è stata creata un’attività, per esempio per pagare i biglietti, **Apri l’attività** la mostra.
- Se una prenotazione cambia, la relativa riga si aggiorna; se viene annullata, scompare. Quando tutte le prenotazioni sono annullate, scompare anche il viaggio o l’evento.
- Le prenotazioni per altre persone, come il volo di un collega che ti è stato inoltrato, non vengono aggiunte ai tuoi viaggi.

La maggior parte delle conferme contiene i dettagli in un formato che la tua Machine può leggere senza IA. Per le altre, come un’email inoltrata o quelle di un piccolo sito di prenotazioni, il tuo [modello](model.md) legge l’email in background, poche alla volta, e si mette in attesa quando ti avvicini al limite di utilizzo. Le email di prenotazione dell’anno di [cronologia](history.md) conservato dalla tua Machine vengono lette in background una volta caricata la cronologia.

## Note e trascrizione della riunione

I dettagli di una riunione hanno due parti. **Note** è il riepilogo, con decisioni e attività da svolgere. **Trascrizione** riporta parola per parola ciò che è stato detto. All’inizio è chiusa e mostra la sua durata; tocca **Mostra** per aprirla.

Se non si caricano, la riunione riprova automaticamente per circa mezzo minuto. Dopodiché, tocca **Riprova**.

Ognuna ha le proprie opzioni **Aggiungi note** o **Aggiungi trascrizione**, **Carica file** per caricare un file Markdown o di testo, **Modifica** e **Rimuovi** (tocca due volte). Il contenuto aggiunto a una resta separato dall’altra. In una riunione che puoi modificare, apri le note toccando **Note** sotto il modulo.

Se hai collegato [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), le note del servizio compaiono in Note e la trascrizione in Trascrizione. Sono contrassegnate con **Da Zoom**, **Da Google Meet**, **Da Teams**, **Da Granola**, **Da Fireflies** o **Da Notion**. Non sostituiscono mai ciò che hai aggiunto tu: se sono presenti entrambe, vengono mostrate entrambe.

Le note possono arrivare anche dall’evento della riunione nel calendario, se aggiunte dopo l’inizio, o via email da Zoom o Gemini. Al termine della riunione, The Machine crea attività a partire dalle note solo se contengono azioni successive chiare. Se le stesse note arrivano in due modi, viene creata una sola attività, con la riunione come fonte: «Fonte: note di» seguito dalla riunione.

Anche le promesse fatte per te durante una riunione vengono considerate, comprese quelle contenute nelle note che un collega ti inoltra. Vengono prima verificate due situazioni: una persona con cui non hai mai avuto a che fare dice che hai accettato un lavoro non retribuito, un prezzo più basso o un pagamento; oppure viene chiesto di inviare qualcosa a un indirizzo che non hai mai usato.

Quando arrivano le note o la trascrizione di una riunione, The Machine scrive automaticamente le proprie note, contrassegnate con **The Machine, con contesto**. Compaiono accanto alle tue e a quelle dell’app, senza sostituirle.

Contengono un breve riepilogo, le decisioni e le attività con i relativi responsabili, nella lingua della riunione, oltre a una o due sezioni specifiche per il tipo di riunione, come le obiezioni durante una chiamata di vendita. Per identificare correttamente nomi e ruoli, The Machine legge la trascrizione o, in sua assenza, le note dell’app, controlla chi è stato invitato secondo il tuo Graph e consulta le riunioni precedenti con quelle persone e le promesse ancora aperte.

I nomi trascritti in modo errato vengono corretti in base a quelli presenti nel tuo Graph. Se non è sicura, lo indica: «Dentrion (probabilmente Deltrian)». Ai partecipanti senza nome viene assegnato un nome solo quando la loro identità è chiara. Il lavoro o l’organizzazione di una persona, se menzionati nella riunione, compaiono in **Persone** e vengono aggiunti al tuo Graph.

**Verificato rispetto alla presentazione** elenca numeri, nomi o fatti citati durante la riunione che non corrispondono a un file condiviso. The Machine controlla i file inviati via email agli invitati nel periodo della riunione e i tuoi documenti pertinenti, in [Docs](docs.md), [Notion](notion.md) o [Obsidian](obsidian.md). Indica quali file ha controllato.

L’operazione viene eseguita una sola volta per riunione, usando il tuo modello in background più economico e nel rispetto dei limiti di utilizzo. Mentre scrive, la riunione mostra **Sto scrivendo le note…**. Se non è riuscita, compare **Riprova**.

Puoi chiedere anche a The Machine di aggiungerle. Chiedi in un’attività, per esempio «aggiungi questa trascrizione alla riunione di oggi sul consiglio di amministrazione». La trascrizione viene inserita in Trascrizione, il riepilogo in Note. Nel Calendario, una riunione con note o trascrizione mostra **Note** o **Trascrizione**.

The Machine legge entrambe per trovare le attività successive alla riunione. Sono classificate come Lavoro o Personale in base alla riunione e vengono condivise con il tuo team solo se lo è anche la riunione.

Puoi aprire i dettagli della riunione ovunque la trovi: nella cronologia, nei risultati di una ricerca nei messaggi o come fonte di un’attività. L’opzione **Invito originale** nel menu **⋮** in alto a destra mostra l’invito così come è arrivato. Sul telefono si apre in una schermata dedicata: tocca **Indietro** in alto a sinistra o usa il tasto Indietro del telefono per tornare alla schermata precedente.

## Aggiungi o modifica un evento

Da qui puoi modificare il tuo calendario Google. Outlook e gli altri calendari sono solo consultabili. **Nuovo evento** ne aggiunge uno (sul telefono si trova sotto **+** nella barra in alto): scegli il calendario, un titolo e l’orario. Fai clic su un evento senza invitati in quel calendario per modificarlo o per **Elimina** (tocca due volte).

**Luogo** suggerisce posti mentre scrivi: prima quelli che hai già usato e le tue organizzazioni, poi gli indirizzi di [OpenStreetMap](https://www.openstreetmap.org), una mappa gratuita. Per cercarli, vengono inviate solo le parole che scrivi. Scegli uno dei suggerimenti o lascia il testo che hai inserito.

**Invita** aggiunge persone dal tuo Graph o qualsiasi indirizzo email. È disponibile solo nel tuo calendario. I partecipanti che riceveranno un invito sono elencati sopra il pulsante, che indica quanti sono: **Aggiungi e invita 2**. Google invia gli inviti quando tocchi il pulsante, non prima. Se non ci sono invitati, nessuno riceve un invito o un aggiornamento.

Anche un’attività può proporti una modifica, per esempio l’aggiunta di un ritiro. Mostra esattamente cosa cambierà, e la modifica viene applicata solo se tocchi **Aggiungi**, **Salva** o **Elimina**.

Non hai ancora riunioni? Se non hai collegato un calendario, tocca **Collega il tuo calendario** per aprire Connessioni e collegare [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) o [un altro calendario](other-calendars.md).

## Conflitti con l’altro calendario

Quando una riunione di lavoro si sovrappone a qualcosa nel tuo calendario personale, o viceversa, The Machine crea un’attività relativa all’evento più recente. Può preparare un breve messaggio per spostarlo o proporti di rifiutare l’invito. Non viene inviato nulla finché non approvi.

Se un evento si sovrappone a più eventi, viene creata una sola attività relativa a quell’evento. Se si verifica una nuova sovrapposizione mentre l’attività è aperta, viene aggiunta alla stessa. Quando l’attività è completata o scartata, ricompare solo se una riunione viene creata o modificata in seguito.

Gli eventi che durano tutto il giorno, quelli con stato libero e quelli provvisori non vengono conteggiati; ogni conflitto viene segnalato una sola volta. Non vengono conteggiati neanche il luogo di lavoro, il tempo dedicato alla concentrazione e lo stato Fuori sede di Google. Lo stesso vale per un blocco creato da te che contiene altre riunioni, come una giornata in ufficio: possono entrare in conflitto solo le riunioni al suo interno. Un blocco senza altre persone e senza riunioni, come un volo, può invece entrare in conflitto con un evento a cui partecipano altre persone.

Un’attività di Lavoro indica solo che c’è un conflitto, così il tuo team non vede mai l’evento personale. Solo tu puoi vedere con cosa è in conflitto: i primi due eventi e il numero di quelli successivi. Se non fai nulla, un’attività si chiude automaticamente quando il conflitto riguarda un altro impegno o quando si scopre che non c’era alcun conflitto.

## Preparati alle riunioni

Prima di una riunione con persone esterne alla tua azienda, The Machine crea un’attività: **Preparati per** la riunione. È un breve briefing con:

- **Chi:** chi sono, secondo il tuo Graph, e qualche informazione sul loro percorso, se disponibile.
- **Organizzazione:** di cosa si occupa la loro azienda, per chi e a quale prezzo, se è pertinente alla riunione.
- **Finora:** cosa avete discusso, chiesto e offerto, e a che punto siete. Dopo la riunione, questi messaggi diventano fonti dell’attività.
- **Concordato in precedenza:**, **Modificato da allora:** e **Ancora aperto:** cosa è emerso dalle riunioni precedenti con le stesse persone. Ogni riga indica la riunione o il messaggio da cui proviene.
- **Promesse aperte:** cosa resta da fare a te o a loro, in base alle promesse presenti nella tua Machine.
- **Domande aperte:** cosa resta senza risposta.
- **Da decidere o portare:** cosa va deciso o portato e a cosa è probabile che tengano.

Il briefing arriva la mattina di un giorno lavorativo: il giorno stesso della riunione se si svolge nel pomeriggio, altrimenti il giorno lavorativo precedente. È da leggere e diventa **Fatto** una volta letto. Le promesse o le domande che richiedono un’azione hanno una propria attività.

Puoi fare domande sulla riunione nella sua chat o aggiungere ciò che sai: The Machine risponde oppure integra la tua nota nel briefing, per esempio in **Da decidere o portare**, e ne tiene conto in futuro. Dal briefing non viene inviato nulla.

**Esercitati con questa riunione** è un’anteprima iniziale, disattivata finché `meeting_practice` non la attiva nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Quando è attiva, se un briefing di Lavoro contiene informazioni storiche e qualcosa da decidere, scegli **Esercitati con questa riunione**. Se vuoi, aggiungi un obiettivo. Scrivi o usa il microfono, controlla il testo e tocca **Rispondi**. Una simulazione ti pone fino a tre domande basate sul briefing e sulle tue risposte. Non sa cosa pensano le altre persone. Se è disponibile una voce locale, può leggere le domande ad alta voce dopo che usi il microfono.

Dopo aver configurato [Parla dal vivo](talk-live.md), scegli **Esercitati a voce** per provare a parlare ad alta voce. La controparte simulata parla per prima e reagisce a ciò che dici, per un massimo di 10 minuti. Le sue battute sono contrassegnate con **Simulazione**. Nella chat dell’attività non viene conservato nulla di ciò che dici.

Dopo una risposta, scegli **Ricevi feedback** per scoprire un’occasione mancata e ricevere una risposta più efficace, se il briefing contiene informazioni sufficienti. L’esercitazione usa il modello e le impostazioni di input vocale che hai scelto. Non può approvare nulla, inviare messaggi, fare promesse o insegnare a The Machine. Chiudila per scartarla. Per le modifiche che vuoi conservare, usa la chat normale.

Le riunioni precedenti vengono considerate quando vi partecipa la stessa persona esterna, a prescindere dal nome della riunione o dall’indirizzo usato. The Machine legge le note disponibili nella tua Machine: le tue, quelle dell’app per riunioni o quelle che ti sono state inviate via email; se non ce ne sono, legge la trascrizione o le note dell’evento nel calendario. Le note più recenti hanno più peso e un punto risolto in seguito non viene mostrato come aperto.

Vengono considerate anche le note e i messaggi di [Storico](history.md), così il briefing include le riunioni precedenti al tuo arrivo.

Un briefing di Lavoro non legge note personali né contenuti della Machine di altre persone. Il testo resta a tua disposizione: non viene trasferito con un passaggio e non può essere inviato per una revisione. Se non ci sono note, queste sezioni non compaiono.

Il briefing usa le informazioni già presenti nella tua Machine. Per un primo incontro con una persona che lavora in un’azienda, legge anche la home page del sito dell’azienda.

Inoltre, cerca brevemente sul web informazioni sul nome della persona e sull’azienda. Usa il provider di ricerca che hai configurato in OpenClaw oppure, se non è disponibile, il tuo account ChatGPT o Claude. Quest’ultima opzione consuma una piccola parte del tuo piano. Se usi una chiave API di OpenAI o un altro modello e non hai configurato un provider, non viene effettuata alcuna ricerca. Per disattivare solo le ricerche tramite l’account, imposta `meeting_prep_signin_search` su `false` in `config.json`.

Alla ricerca vengono inviati solo il nome pubblico della persona, il nome dell’azienda e il suo sito web, mai i tuoi messaggi. I risultati includono un link e vengono riutilizzati per 30 giorni. Con ChatGPT, il modello indica il link ma non ne verifica il contenuto: aprilo prima di fare affidamento sulle informazioni riportate. La chat dell’attività mostra **Ha cercato sul web**.

Così, anche una prima riunione che hai accettato può avere un briefing prima che tu e l’altra persona abbiate scambiato una parola: cosa fa l’azienda, cosa significa per te e, se disponibile, chi è la persona. Se hai solo un nome, vengono conservate le informazioni trovate con la ricerca solo se rimandano a una sola persona. Se l’opzione **Cerca i contatti di lavoro** è disattivata in Impostazioni, Sicurezza, non vengono cercate né recuperate informazioni.

Una riunione ricorrente genera un briefing solo se è successo qualcosa dall’ultima volta: è arrivato un messaggio, ci sono nuove note o è stata fatta una promessa. Il briefing descrive le novità, non ripete quello precedente. Arriva dopo la fine dell’orario della riunione precedente, per un massimo di due riunioni ricorrenti al giorno.

Una riunione con solo persone del tuo team ha un briefing solo se le note precedenti della stessa serie, o di una riunione con lo stesso titolo e almeno una persona in comune, contengono un punto che ti riguarda: un’attività da svolgere, una domanda per te, una decisione ancora da prendere o una promessa che hai fatto. Le attività che spettano solo ai colleghi non bastano. The Machine non cerca informazioni sui tuoi colleghi e, quando possibile, il briefing arriva la mattina della riunione.

Se non c’è nulla di utile da segnalare, non viene creata un’attività. Le riunioni personali o rifiutate non ne hanno una. Se una riunione viene spostata, la sua attività viene mantenuta e aggiornata con il nuovo orario. Se viene scartata, non ricompare; l’attività di una riunione annullata si chiude da sola.

Se un aggiornamento modifica il contenuto di un briefing, quelli aperti relativi a riunioni future vengono riscritti una sola volta con le nuove informazioni. Il titolo, le fonti e la posizione nell’elenco restano invariati. Un briefing che hai modificato, posticipato o chiuso non cambia; lo stesso vale per uno relativo a una riunione che inizia tra pochi minuti.

I dettagli della riunione mostrano la relativa attività sotto **Attività**, raggiungibile con un tocco dalla chat.
