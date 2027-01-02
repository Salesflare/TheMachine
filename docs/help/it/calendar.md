---
title: Calendario
area: calendar
summary: La settimana che ti aspetta, tutto in un unico posto: riunioni, attività in scadenza, attività posticipate e promesse.
covers: tab:calendar
code: dashboard.html, dashboard/todos-trips.js, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py, machine/app/plan_todos.py, machine/app/plan_later.py, dashboard/todos-cal-edit.js, dashboard/calendar-conversations.js, machine/meetings/conversations.py
order: 1
translated: e84b8d21f2bf83d6
---
## Cosa mostra

I tuoi giorni da oggi in poi, con:

- le riunioni dei calendari che hai collegato,
- le attività in scadenza quel giorno e quelle posticipate nel giorno in cui tornano,
- i punti da verificare sul lavoro che hai passato ad altri,
- le promesse con una data,
- [viaggi ed eventi](calendar.md#trips-and-events) dai messaggi di prenotazioni e biglietti.

Una riunione presente in due calendari viene mostrata una sola volta. Un calendario condiviso da qualcuno mostra i suoi eventi in tono attenuato, con il suo nome, e non genera mai attività. Gli eventi di un’intera giornata o di più giorni sono mostrati come eventi di un’intera giornata per ciascun giorno interessato. In Agenda, un viaggio è il primo elemento di ciascuno dei suoi giorni; in Settimana e Mese, è una fascia che li attraversa, per esempio «Viaggio a Lisbona».

Un programma concordato insieme è una sola promessa, contrassegnata da «Con» e dal nome dell’altra persona. Una promessa relativa a una riunione di quel giorno con la stessa persona appare nella riga della riunione.

**In ritardo** viene mostrato per primo. Una riunione con un’attività ancora aperta mostra lo stato: **Preparazione pronta**, **In preparazione** mentre The Machine ci lavora, oppure **Attività**. Un’attività che sembra completata, perché hai già risposto o perché l’esecuzione l’ha trovata completata, non viene mostrata come **Scadenza**.

## Agenda, settimana o mese

- **Agenda** elenca i giorni uno dopo l’altro. Scorri verso il basso per i giorni successivi o verso l’alto (oppure tocca **Mostra giorni precedenti**) per quelli precedenti. Risale fino a una settimana prima di quando hai collegato il calendario; una riga in alto indica da quale giorno. Quando è disponibile la [cronologia](history.md) del calendario, la vista risale a circa un anno. Il calendario viene letto fino a 30 giorni in avanti. I giorni successivi vengono letti quando li apri, in qualsiasi visualizzazione. Se in quel momento non è possibile leggere un calendario, ne appare il nome con **Riprova**.
- **Settimana** mostra una griglia dal lunedì alla domenica. Sul telefono mostra tre giorni.
- **Mese** mostra l’intero mese. Sul computer mostra fino a tre elementi al giorno; sul telefono mostra dei punti. Tocca un giorno per vedere l’elenco degli eventi.

**Oggi**, ‹ e › in alto ti permettono di spostarti tra le settimane o i mesi. La visualizzazione scelta viene ricordata su quel dispositivo.

Nella griglia settimanale, gli eventi alla stessa ora sono affiancati e restano leggibili. Gli altri sono indicati con **+N**. Toccalo per aprire quel giorno nell’agenda.

## Aprire un elemento

Fai clic su una riga per aprire la chat dell’attività, la promessa, il viaggio o l’evento, oppure la riunione. Una riunione che non puoi modificare qui, per esempio perché appartiene a qualcun altro o ha degli invitati, mostra i suoi dettagli: quando, dove e chi. Le persone che Graph conosce e le organizzazioni e i progetti associati alla riunione sono link alle rispettive pagine. Se nell’invito non è indicato il nome di qualcuno, viene mostrato il nome che Graph gli ha assegnato, se disponibile, altrimenti il suo indirizzo.

Se una riunione ha un’attività, la riga apre la riunione e la sua etichetta (**Attività**, **Preparazione pronta**) apre l’attività. Sul telefono, apri la riunione e tocca l’attività sotto **Attività**.

**Apri in Google Calendar** (o **Apri in Outlook**) nel menu **⋮** in alto a destra apre la riunione nel relativo servizio. La consultazione non apporta modifiche.

Una sala riunioni prenotata per una riunione appare sotto «Dove», mai come persona o in Graph.

Un link a una riunione mostra il nome del servizio, per esempio Zoom, Google Meet o Teams, oppure **Videochiamata**. Apri la riunione per partecipare.

I file allegati a un invito di Google Calendar appaiono sotto **File**. Ognuno è un link al file nella sua posizione originale. La tua Machine conserva solo il titolo e il link, mai il file.

## Viaggi ed eventi

Quando nella tua posta arriva una prenotazione di un volo, hotel, casa vacanze, treno, autobus, traghetto, auto a noleggio, taxi o parcheggio in aeroporto, la tua Machine la aggiunge a un viaggio. Le prenotazioni di uno stesso itinerario vengono raggruppate in un unico viaggio, da qualsiasi tua casella email: il treno per l’aeroporto, i voli, l’auto, il soggiorno e il viaggio di ritorno. Le prenotazioni vengono raggruppate quando i giorni si sovrappongono o quando una termina dove inizia l’altra.

Il viaggio appare come una fascia che attraversa i suoi giorni. Aprilo per vedere ogni prenotazione in ordine cronologico, con orari, indirizzo, codice di prenotazione e posto.

I biglietti per concerti, partite, festival o conferenze creano un evento, uno per ciascun evento, con il luogo, il codice di prenotazione, il posto e il numero di biglietti. Un secondo ordine per lo stesso evento viene aggiunto all’evento esistente. Un biglietto prenotato dalla tua casella di lavoro è di lavoro, altrimenti è personale. I biglietti per un evento durante un viaggio vengono aggiunti al viaggio.

Per un viaggio non ancora iniziato, la tua Machine indica cosa manca, per esempio **Nessun alloggio prenotato per 2 notti**, oppure che non hai prenotato nulla dall’aeroporto all’hotel. Queste righe sono in tono attenuato e contrassegnate da **Nessuna prenotazione**. Se non hai prenotato alcun alloggio, nella pagina del viaggio appare solo **Nessun alloggio trovato nelle tue email**, perché potresti soggiornare da amici.

- Ogni riga indica da chi proviene la prenotazione, per esempio **Da Example Tickets**, e apre il relativo messaggio.
- Se dal messaggio è stata creata un’attività, per esempio per pagare i biglietti, **Apri l’attività** la mostra.
- Se una prenotazione cambia, la relativa riga si aggiorna; se viene annullata, scompare. Quando tutte le prenotazioni vengono annullate, scompare anche il viaggio o l’evento.
- Una prenotazione per qualcun altro, per esempio il volo di un collega inoltrato a te, non viene aggiunta ai tuoi viaggi.

### Il prossimo viaggio sopra le tue attività

La funzione è ancora in fase di test ed è disattivata. Su una Machine che gestisci autonomamente, impostando `trip_line` in `config.json` puoi attivarla.

Dalla settimana che precede un viaggio fino alla sua conclusione, una riga sopra le tue attività lo mostra: le date e poi il volo, treno, autobus o traghetto di domani o di oggi, con orario e posto. Se un messaggio modifica un orario, per due giorni la riga mostra sia il nuovo orario sia quello precedente.

Se hai un alloggio solo per alcune notti, la riga appare due settimane prima e indica quante notti non hai prenotato, per esempio **1 notte senza alloggio**. Anche la fascia del Calendario mostra questo conteggio.

Se questa riga è attiva, nella pagina del viaggio vengono mostrati anche gli annullamenti:

- Una prenotazione annullata resta nella pagina, in tono attenuato, con l’etichetta **Annullata: …**, mentre il resto del viaggio prosegue.
- Un [rimborso](promises.md#refunds) promesso per una prenotazione appare nella riga corrispondente: viene indicato quando è previsto, se è in ritardo o se è arrivato. Per un rimborso in ritardo viene creata un’attività che indica il viaggio. **Apri l’attività** la apre.

Tocca la riga per aprire il viaggio. **×** lo nasconde per quel viaggio su tutti i tuoi dispositivi. Non è un’attività e non invia mai notifiche.

### Come vengono lette le prenotazioni

La maggior parte delle conferme include i dettagli in un formato che la tua Machine può leggere senza IA. Se una conferma non è in quel formato, per esempio un messaggio inoltrato o proveniente da un piccolo sito di prenotazioni, il tuo [modello](model.md) legge il messaggio in background, pochi alla volta, e aspetta se sei vicino al limite di utilizzo. Quando la [cronologia](history.md) è disponibile, i messaggi di prenotazione dell’anno che la tua Machine conserva vengono letti in background.

## Note e trascrizione delle riunioni

I dettagli di una riunione hanno due parti. **Note** è il riepilogo, con decisioni e attività da svolgere. **Trascrizione** riporta parola per parola ciò che è stato detto. All’inizio è compressa e ne viene mostrata la durata; **Mostra** la apre.

Se non si caricano, la riunione riprova da sola per circa mezzo minuto. Dopo, tocca **Riprova**.

Ognuna ha le proprie opzioni **Aggiungi note** o **Aggiungi trascrizione**, **Carica file** per un file Markdown o di testo, **Modifica** e **Rimuovi** (tocca due volte). Il contenuto di una sezione resta lì. In una riunione che puoi modificare, apri le note con **Note** sotto il modulo.

Se hai collegato [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), le note del servizio appaiono in Note e la trascrizione in Trascrizione, con l’etichetta **Da Zoom**, **Da Google Meet**, **Da Teams**, **Da Granola**, **Da Fireflies** o **Da Notion**. Non sostituiscono mai ciò che hai aggiunto: se sono presenti entrambe, vengono mostrate entrambe.

Le note possono anche arrivare dall’evento della riunione nel calendario, se aggiunte dopo l’inizio, oppure via email da Zoom o Gemini. Al termine della riunione, The Machine crea attività dalle note solo per i passaggi successivi espliciti. Se le stesse note arrivano da due fonti, viene creata una sola attività, con la riunione come fonte: «Fonte: note di» seguito dalla riunione.

Le promesse fatte per te durante una riunione vengono considerate, anche se sono contenute in note inoltrate da un collega. Prima vengono verificati due casi: qualcuno con cui non hai mai avuto contatti dice che hai accettato un lavoro gratuito, un prezzo più basso o un pagamento; oppure viene chiesto di inviare qualcosa a un indirizzo che non hai mai usato.

Quando arrivano le note o la trascrizione di una riunione, The Machine scrive automaticamente le proprie note, contrassegnate da **The Machine, con contesto**. Appaiono accanto alle tue e a quelle dell’app, senza sostituirle.

Includono un breve riepilogo, le decisioni e le attività da svolgere con i nomi di chi se ne occupa, nella lingua della riunione, più una o due sezioni specifiche per quel tipo di riunione, come le obiezioni durante una chiamata di vendita. Per identificare correttamente nomi e ruoli, legge la trascrizione (oppure le note dell’app), gli invitati che Graph conosce, le riunioni precedenti con loro e le promesse ancora aperte.

I nomi interpretati male nella trascrizione vengono scritti come appaiono in Graph. Se non è sicura, lo dice: «Dentrion (probabilmente Deltrian)». Ai partecipanti non identificati viene assegnato un nome solo quando è chiaro chi siano. Il ruolo o l’organizzazione di qualcuno, se menzionati durante la riunione, appaiono sotto **Persone** e vengono aggiunti a Graph.

**Verificato rispetto alla presentazione** elenca numeri, nomi o fatti menzionati durante la riunione che non corrispondono a un file condiviso. Controlla i file inviati via email agli invitati prima o dopo la riunione e i tuoi documenti pertinenti in [Docs](docs.md), [Notion](notion.md) o [Obsidian](obsidian.md). Indica i file controllati.

L’operazione viene eseguita una volta per riunione, con il tuo modello in background meno costoso e nel rispetto dei limiti di utilizzo. Mentre scrive, la riunione mostra **Sto scrivendo le note…**. Se non è riuscita, trovi **Riprova**.

Puoi chiedere anche a The Machine di aggiungerle. Per esempio, chiedi in un’attività: «aggiungi questa trascrizione alla riunione di oggi del consiglio». La trascrizione viene aggiunta in Trascrizione e il riepilogo in Note. Nel Calendario, una riunione con queste informazioni mostra **Note** o **Trascrizione**.

The Machine legge entrambe per individuare le attività successive della riunione. Sono di lavoro o personali come la riunione e vengono condivise con il tuo team solo se lo è anche la riunione.

Puoi aprire i dettagli della riunione ovunque la trovi: nella cronologia, nei risultati di una ricerca nei messaggi o come fonte di un’attività. **Invito originale** nel menu **⋮** in alto a destra mostra l’invito così come è arrivato. Sul telefono si apre in una schermata dedicata: tocca **Indietro** in alto a sinistra o il tasto Indietro del telefono per tornare alla schermata precedente.

### Conversazioni al di fuori di una riunione

Una registrazione dal tuo orologio, telefono o computer che non corrisponde a una riunione appare nel giorno e all’ora in cui è iniziata, come una riga sottile in tono attenuato con il titolo. Non occupa spazio agli eventi, non ti segnala come occupato e non viene conteggiata nel totale del giorno. Nella griglia mensile non appare. La vedi solo tu, anche se condividi un calendario.

Se in un giorno ce ne sono più di tre, vengono raccolte in una riga, per esempio **12 conversazioni**. Fai clic per vedere le singole conversazioni.

Fai clic su una conversazione per aprire le note, con **Trascrizione** compressa sotto. **Elimina** nel menu **⋮** rimuove insieme le note e la trascrizione, oltre ai contenuti che le citano. Ti viene chiesta conferma una sola volta. Se trovi una registrazione in una ricerca, si apre allo stesso modo.

## Aggiungere o modificare un evento

Puoi modificare il tuo calendario Google solo se il relativo accesso consente di apportare modifiche. I calendari configurati da The Machine sono di sola lettura, quindi gli eventi vanno modificati direttamente in Google Calendar. [Quali accessi consentono di apportare modifiche](google-calendar.md#what-it-can-do). Outlook e gli altri calendari sono di sola lettura.

Con un accesso che consente di apportare modifiche, **Nuovo evento** ne crea uno (sul telefono lo trovi sotto **+** nella barra superiore): scegli il calendario, un titolo e l’orario. Fai clic su un evento senza invitati in quel calendario per modificarlo o per **Elimina** (tocca due volte).

Quando inizi a digitare, **Dove** suggerisce dei luoghi: prima quelli che hai già usato e le tue organizzazioni, poi gli indirizzi di [OpenStreetMap](https://www.openstreetmap.org), una mappa gratuita. Per cercare vengono inviate solo le parole che digiti. Scegli un suggerimento o lascia il testo che hai scritto.

Con una Machine self-hosted puoi anche scegliere il servizio Photon per cercare gli indirizzi o disattivarlo: `place_search` in `config.json`.

**Invita** aggiunge persone da Graph o qualsiasi indirizzo email. È disponibile solo nel tuo calendario. Gli invitati sono elencati sopra il pulsante, che indica chi o quante persone inviterà: **Aggiungi e invita Kim** oppure **Aggiungi e invita 2**. Google invia gli inviti quando tocchi il pulsante, non prima. Se non ci sono invitati, nessuno riceve un invito o un aggiornamento.

Anche un’attività può suggerire una modifica, per esempio l’aggiunta di un ritiro. Mostra esattamente cosa cambierà e la modifica viene applicata solo se tocchi **Aggiungi**, **Salva** o **Elimina**. Nel tuo calendario Google puoi anche [invitare persone](google-calendar.md#invite-people-from-a-to-do) da un’attività.

Con **Modifica** puoi cambiare prima il titolo, il giorno, l’ora, il luogo o le note e, per un nuovo evento, anche il calendario. Quando tocchi il pulsante, viene aggiunto ciò che vedi sullo schermo. Se inserisci un’ora di inizio senza un’ora di fine, l’evento dura un’ora. Se chiudi senza aggiungerlo, l’attività mostra **Modificato, non aggiunto**: riaprila per ritrovare le modifiche.

**Invita** nello stesso modulo aggiunge persone, proprio come nella pagina Calendario: per un nuovo evento e per un evento che organizzi tu e che non ha ancora invitati. Tocca × per rimuovere una persona. Se un calendario non può inviare inviti, te lo segnala e non aggiunge gli invitati.

Per un evento **Personale**, ti propone fino a due persone che inviti di solito, per esempio **Invita Kim**: il tuo partner, se hai detto alla tua Machine chi è, e la persona che hai invitato più spesso nell’ultimo anno. Non viene inviato nulla finché non tocchi **Aggiungi e invita Kim**.

Non hai ancora riunioni? Se non hai collegato un calendario, **Collega il tuo calendario** apre Connessioni. Puoi collegare [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) o [un altro calendario](other-calendars.md).

## Giorni di scuola

Quando un’email della scuola, dell’asilo nido, di un club o di un campeggio dice che la scuola è chiusa, che chiuderà prima o che tuo figlio ha una gita, una partita o uno spettacolo, la tua Machine può segnare il giorno. Legge anche queste email quando te le inoltra il tuo partner. Il giorno compare qui nel Calendario, per esempio come «Scuola chiusa» o «Gita alla fattoria Willow». Il riepilogo del mattino include gli eventi di oggi e domani.

Ricevi un’attività se un giorno di chiusura coincide con uno dei tuoi giorni lavorativi o se per quel giorno c’è qualcosa da fare: andare a prendere tuo figlio prima, portare qualcosa, firmare o pagare. Arriva due settimane prima, una volta sola, e non se da quell’email hai già ricevuto un’altra attività.

Lo stesso giorno indicato in più email compare una sola volta. Se un’email successiva modifica la data o annulla l’evento, il Calendario si aggiorna e un’attività su cui non hai fatto nulla si chiude automaticamente. Se la tua Machine conosce la classe di tuo figlio, perché gliel’hai detto, esclude le altre classi. Altrimenti, il giorno indica la classe menzionata nell’email. Non fa mai supposizioni su quale figlio si tratti.

Fai clic su un giorno per leggere l’email. È sempre **Personale** e non viene mai condiviso con il tuo team. Questi giorni non vengono mai aggiunti automaticamente al tuo calendario Google o Outlook.

La funzione è ancora in fase di test ed è disattivata. Su una Machine che gestisci autonomamente, impostando `school_days` in `config.json` puoi attivarla. Vengono lette al massimo cinque email al giorno, usando il [modello](model.md) che usi per il lavoro oppure, con IA inclusa, il modello più grande, fino al raggiungimento dell’80% dell’utilizzo mensile. La funzione non è disponibile con un modello piccolo.

## Programmi dalle tue chat

La funzione è ancora in fase di test ed è disattivata. Su una Machine che gestisci autonomamente, impostando `chat_plans` in `config.json` puoi attivarla.

Quando in una chat concordi con qualcuno di fare qualcosa in un certo giorno, per esempio «sabato alle 14 da noi» e «sì!», la tua Machine può creare un’attività che ti propone di aggiungerla a Google Calendar. Mostra il giorno per esteso, per esempio «martedì 12 gennaio», accanto al messaggio da cui proviene. **Aggiungi al calendario** la aggiunge. Non viene aggiunto nulla finché non tocchi il pulsante e nessuno viene invitato, a meno che tu non lo aggiunga con **Invita**.

Nella stessa chat, serve una domanda da una persona e un sì dall’altra, e una delle due devi essere tu. Un forse, una battuta o un impegno tra altre persone in un gruppo non crea nulla. Due impegni nella stessa chat creano due attività. Ogni impegno viene proposto una sola volta, e non viene proposto se è già presente in un calendario. Se l’impegno viene annullato o spostato, oppure lo aggiungi tu, la relativa attività si chiude. Un evento che hai già aggiunto resta nel calendario: modificalo lì.

Se un messaggio successivo indica o modifica l’ora o il luogo, l’attività aperta si aggiorna e mostra una riga con la fonte, per esempio «Sam: le 13 vanno bene». Se era solo una proposta e non hai ancora risposto, la riga indica che è stata proposta. Un rifiuto la rimuove.

Se hai modificato l’evento, la tua versione resta e un pulsante ti propone quella dell’altra persona, per esempio **Sposta alle 13:00**. Se hai già aggiunto l’evento, una nuova attività ti propone di modificare lo stesso evento.

Alcune espressioni possono indicare due giorni diversi: «in 8 days» in tedesco, francese e olandese indica una settimana da oggi. In quel caso, l’attività ti chiede quale giorno avete concordato. Scegline uno e comparirà **Aggiungi al calendario**.

Se non avete stabilito quanto durerà, dura un’ora. Se non avete indicato un orario, dura tutto il giorno. Una scelta su cui non avete trovato un accordo, come «al parco o in piscina?», resta senza risposta. Mentre GPT-6.2 Sol legge i tuoi messaggi, l’attività mostra che la domanda è ancora aperta. Un’emoji in un messaggio può indicare un sì, ma non sceglie mai tra due opzioni.

La funzione è disponibile mentre GPT-6.2 Sol legge i tuoi messaggi o con [IA inclusa](model.md), usando i [modelli](model.md) che hanno ottenuto risultati sufficienti nei nostri test. Con IA inclusa, una chat che potrebbe contenere un appuntamento viene letta una seconda volta. Questo consumo rientra nell’utilizzo mensile e si interrompe quando raggiunge l’80%.

## Conflitti con gli altri calendari

Quando una riunione di lavoro si sovrappone a un evento nel tuo calendario personale, o viceversa, The Machine crea un’attività relativa a quello dei due eventi creato più di recente. Può preparare una breve nota per spostarlo o proporti di rifiutare l’invito. Non viene inviato nulla finché non approvi.

Se un evento si sovrappone a più elementi, viene creata una sola attività relativa a quell’evento. Se si verifica un’altra sovrapposizione mentre l’attività è aperta, viene aggiunta alla stessa attività. Dopo averla completata o scartata, l’attività viene ricreata solo se una riunione viene creata o modificata in seguito.

Gli eventi di un’intera giornata, contrassegnati come liberi o provvisori, non contano. Ogni conflitto viene segnalato una sola volta, a meno che non scompaia e si ripresenti.

Non contano nemmeno la località di lavoro, il tempo di concentrazione e l’assenza fuori sede di Google. Non conta neanche un blocco creato da te che contiene altre riunioni, come una giornata in ufficio: possono creare conflitti solo le riunioni al suo interno. Un blocco senza altre persone né riunioni, come un volo, può comunque entrare in conflitto con un evento che coinvolge altre persone.

Un’attività di Lavoro indica solo che c’è un conflitto, così il tuo team non vede mai l’evento personale. Solo tu vedi con cosa entra in conflitto: i primi due elementi e il numero di quelli successivi. Un’attività su cui non hai fatto nulla si chiude automaticamente se sposti, annulli o rifiuti uno dei due eventi, se il conflitto è già segnalato in un’altra attività o se non si trattava di un conflitto.

## Preparati alle riunioni

Prima di una riunione con persone esterne alla tua azienda, The Machine crea un’attività: **Preparati per** la riunione. È un breve resoconto:

- **Chi:** chi sono, secondo Graph, con qualche informazione sul loro percorso, se disponibile.
- **Organizzazione:** di cosa si occupa la loro azienda, per chi e a quale prezzo, se è rilevante per la riunione.
- **Finora:** cosa avete discusso, chiesto e proposto e a che punto siete. Dopo la riunione, questi messaggi diventano fonti dell’attività.
- **Concordato in precedenza:**, **Modifiche recenti:** e **Ancora aperto:** ciò che è emerso nelle riunioni precedenti con le stesse persone. Ogni riga indica la riunione o il messaggio da cui proviene.
- **Promesse aperte:** ciò che tu o loro dovete ancora fare, secondo le promesse registrate sulla tua Machine.
- **Questioni aperte:** ciò che è ancora senza risposta.
- **Da decidere o portare:** cosa definire o portare con te e cosa probabilmente interessa agli altri partecipanti.

Se in seguito arrivano nuovi messaggi sulla riunione, le informazioni che contengono appaiono in alto sotto **Modifiche recenti:**. Il resto del resoconto rimane invariato.

L’attività arriva la mattina di un giorno lavorativo: il giorno stesso della riunione se si svolge di pomeriggio, altrimenti il giorno lavorativo precedente. È da leggere: quando l’hai letta, tocca **Fatto**. Se contiene una promessa o una domanda su cui devi intervenire, viene creata un’attività separata.

Fai una domanda sulla riunione nella relativa chat oppure aggiungi le informazioni che hai. The Machine risponde o integra la tua nota nel resoconto, per esempio in **Da decidere o portare**, e ne tiene conto. Dal resoconto non viene inviato nulla.

Le riunioni precedenti vengono considerate se hanno in comune una persona esterna, indipendentemente dal titolo della riunione o dall’indirizzo usato. The Machine legge le note disponibili sulla tua Machine: le tue, quelle dell’app per riunioni o quelle ricevute via email. In mancanza di queste, legge la trascrizione o le note nell’evento del calendario. Le note più recenti contano di più; un punto risolto in seguito non viene mostrato come aperto.

Vengono considerate anche le note e i messaggi della [Storico](history.md), così il resoconto può includere riunioni precedenti all’inizio del tuo utilizzo.

Un resoconto di lavoro non legge note personali né informazioni dalla Machine di qualcun altro. Potresti consultarlo su uno schermo condiviso, quindi non include neanche i messaggi della tua casella di lavoro da cui sono derivate solo attività personali, come una domanda sulle foto di una festa. Il resoconto resta privato: un passaggio non lo include e non può essere inviato per una revisione. Se non ci sono note, queste sezioni non vengono mostrate.

Usa le informazioni già presenti sulla tua Machine. Per una prima riunione con una persona di un’azienda, consulta anche la pagina iniziale del sito dell’azienda.

The Machine cerca anche brevemente sul web il nome della persona e dell’azienda. Usa il tuo accesso a ChatGPT o Claude, consumando una piccola parte del relativo piano. Se hai configurato un servizio di ricerca in OpenClaw, usa quello. Con IA inclusa, una chiave API di OpenAI o un altro modello e senza un servizio di ricerca, non viene effettuata alcuna ricerca. Per disattivare solo la ricerca tramite il tuo accesso, imposta `meeting_prep_signin_search` su `false` in `config.json`.

Alla ricerca vengono inviati solo il nome pubblico della persona, il nome dell’azienda e il sito web, mai i tuoi messaggi. I risultati includono un link e vengono riutilizzati per 30 giorni. Con ChatGPT, il modello sceglie il link e non ne viene verificata l’affidabilità: aprilo prima di fare affidamento sulle informazioni. La chat dell’attività mostra **Ha cercato sul web**.

Così puoi ricevere un resoconto per una prima riunione che hai accettato, prima ancora di aver scambiato una parola: di cosa si occupa l’azienda, cosa significa per te e, se possibile, chi è la persona. Se hai solo il nome, conserva i risultati della ricerca solo se indicano una persona specifica. Se **Cerca i contatti di lavoro** è disattivato (in Impostazioni, Sicurezza), non vengono cercati contatti né fatte ricerche sul web.

Una riunione ricorrente genera un resoconto solo se è successo qualcosa dall’ultima volta: un messaggio, delle note o una promessa. Il resoconto indica le novità, non ripete quello precedente. Arriva una volta terminata la riunione precedente, per un massimo di due riunioni ricorrenti al giorno.

Una riunione con il solo team genera un resoconto solo se nelle note precedenti della stessa serie (o con lo stesso titolo, se è presente qualcuno del team) c’è un punto che ti riguarda: un’attività che spetta a te, una domanda rivolta a te, una decisione da prendere o una promessa che hai fatto. Le attività che spettano solo ai colleghi non ne generano uno. Non cerca informazioni sui tuoi colleghi e, quando possibile, arriva la mattina stessa della riunione.

Se non c’è nulla di utile da segnalare, non viene creata alcuna attività. Per le riunioni personali o rifiutate non ne viene creata nessuna. Se una riunione viene spostata, la sua attività resta e viene aggiornata con il nuovo orario. Un’attività scartata non ricompare; se rifiuti o annulli una riunione, la relativa attività si chiude automaticamente.

Se un aggiornamento modifica le informazioni del resoconto, i resoconti aperti delle riunioni future vengono riscritti una sola volta nella nuova versione. Titolo, fonti e posizione nell’elenco rimangono invariati. Un resoconto che hai modificato, posticipato o chiuso resta com’è, così come quello di una riunione che inizia nei prossimi minuti.

I dettagli della riunione mostrano la relativa attività sotto **Attività**, a un tocco di distanza dalla sua chat.
