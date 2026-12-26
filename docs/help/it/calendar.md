---
title: Calendario
area: calendar
summary: La settimana che ti aspetta, in un unico posto: riunioni, attività in scadenza, attività posticipate e promesse.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 5e21b7b7c1096954
---
## Cosa mostra

I tuoi giorni da oggi in poi, con:

- le riunioni dei calendari che hai collegato,
- le attività in scadenza quel giorno e quelle posticipate per il giorno in cui tornano,
- i promemoria sul lavoro che hai passato ad altri,
- le promesse con una data,
- [viaggi ed eventi](calendar.md#trips-and-events) dalle email di prenotazioni e biglietti.

Una riunione presente in due calendari compare una sola volta. Un calendario condiviso con te mostra gli eventi di chi l’ha condiviso in tono attenuato, con il suo nome; questi eventi non generano mai un’attività. Gli eventi di tutto il giorno o di più giorni sono indicati come eventi di tutto il giorno in ciascuno dei giorni interessati. In Agenda, un viaggio compare per primo in ciascuno dei suoi giorni; in Settimana e Mese appare come una barra che attraversa tutti i giorni, per esempio «Viaggio a Lisbona».

Un piano fatto insieme è un’unica promessa, indicata con «Con» e il nome dell’altra persona. Una promessa relativa a una riunione di quel giorno con la stessa persona compare nella riga della riunione.

**In ritardo** compare per primo. Una riunione con un’attività ancora aperta mostra il relativo stato: **Preparazione pronta**, **In preparazione** mentre The Machine ci lavora, oppure **Attività**. Un’attività che sembra completata, perché hai già risposto o perché l’esecuzione l’ha rilevata come completata, non compare come **Scadenza**.

## Agenda, settimana o mese

- **Agenda** elenca i singoli giorni. Scorri verso il basso per vedere i giorni successivi o verso l’alto, oppure tocca **Mostra giorni precedenti**, per vedere quelli precedenti. Torna indietro fino a una settimana prima del collegamento del calendario e mostra in alto una riga con il primo giorno visibile. Quando è disponibile la [cronologia](history.md), torna indietro di circa un anno.
- **Settimana** mostra una griglia da lunedì a domenica. Sul telefono mostra tre giorni.
- **Mese** mostra l’intero mese. Sul computer mostra fino a tre elementi al giorno; sul telefono mostra dei punti. Tocca un giorno per vedere l’elenco dei suoi eventi.

**Oggi**, ‹ e › in alto ti permettono di spostarti tra le settimane o i mesi. La vista scelta viene salvata su quel dispositivo.

Nella griglia settimanale, gli eventi alla stessa ora sono affiancati e restano leggibili. Gli altri sono indicati con **+N**. Toccalo per aprire quel giorno nell’agenda.

## Aprire un elemento

Fai clic su una riga per aprire la chat dell’attività, la promessa, il viaggio o l’evento, oppure la riunione. Una riunione che non puoi modificare qui, per esempio una di un’altra persona o con invitati, mostra i dettagli: quando, dove e chi partecipa. Le persone che il tuo Graph conosce, le organizzazioni e i progetti associati alla riunione rimandano alle rispettive pagine. Se l’invito non indica il nome di una persona, viene mostrato il nome che il tuo Graph le ha assegnato, oppure il suo indirizzo.

Se una riunione ha un’attività, fai clic sulla riga per aprire la riunione e sulla relativa etichetta (**Attività**, **Preparazione pronta**) per aprire l’attività. Sul telefono, apri la riunione e tocca l’attività sotto **Attività**.

**Apri in Google Calendar** (o **Apri in Outlook**) nel menu **⋮** in alto a destra apre la riunione nell’app corrispondente. Visualizzarla non apporta modifiche.

La sala riunioni prenotata per una riunione compare sotto «Dove», mai come persona o nel tuo Graph.

Il link della riunione mostra il servizio, per esempio Zoom, Google Meet o Teams, oppure **Videochiamata**. Apri la riunione per partecipare.

I file allegati a un invito di Google Calendar compaiono sotto **File**. Ognuno rimanda al file originale. La tua Machine conserva solo il titolo e il link, mai il file.

## Viaggi ed eventi

Quando ricevi un’email con la prenotazione di un volo, un hotel, una casa vacanze, un treno, un autobus, un traghetto, un’auto a noleggio, un taxi o un parcheggio in aeroporto, la tua Machine la aggiunge a un viaggio. Le prenotazioni dello stesso itinerario vengono raggruppate in un unico viaggio, anche se arrivano a caselle di posta diverse: il treno per l’aeroporto, i voli, l’auto, il soggiorno e il viaggio di ritorno. Le prenotazioni vengono raggruppate quando i loro giorni si sovrappongono o quando una termina dove inizia l’altra.

Il viaggio compare come un’unica barra che attraversa i suoi giorni. Aprilo per vedere le prenotazioni in ordine cronologico, con orari, indirizzo, codice di prenotazione e posto.

I biglietti per un concerto, una partita, un festival o una conferenza creano un evento per ciascun appuntamento, con luogo, codice di prenotazione, posto e numero di biglietti. Un secondo ordine per lo stesso evento viene aggiunto a quello esistente. Un evento prenotato dalla tua casella di posta di lavoro è di tipo Lavoro; altrimenti è Personale. I biglietti per un evento durante un viaggio vengono aggiunti al viaggio.

Per un viaggio futuro, la tua Machine indica cosa manca, per esempio **Nessun alloggio prenotato per 2 notti**, oppure nessuna prenotazione dall’aeroporto al tuo hotel. Queste righe sono in tono attenuato e contrassegnate con **Nessuna prenotazione**. Se per un viaggio non hai prenotato alcun soggiorno, non viene indicato nulla sulle notti.

- Ogni riga indica da chi proviene la prenotazione, per esempio **Da Example Tickets**, e apre l’email corrispondente.
- Se dall’email è stata creata un’attività, per esempio per pagare i biglietti, **Apri l’attività** la mostra.
- Le modifiche a una prenotazione aggiornano la relativa riga; le prenotazioni annullate vengono rimosse. Quando tutte le prenotazioni sono annullate, viene rimosso anche il viaggio o l’evento.
- Le prenotazioni per altre persone, per esempio il volo di un collega che ti è stato inoltrato, non vengono aggiunte ai tuoi viaggi.

La maggior parte delle conferme contiene i dettagli in un formato che la tua Machine legge senza IA. Se una conferma non è in quel formato, per esempio un’email inoltrata o proveniente da un piccolo sito di prenotazioni, il tuo [modello](model.md) legge l’email in background, poche alla volta, e si ferma quando sei vicino al limite di utilizzo. Quando è disponibile la [cronologia](history.md), le email di prenotazione dell’anno conservato dalla tua Machine vengono lette in background.

## Note e trascrizione delle riunioni

I dettagli di una riunione sono divisi in due parti. **Note** è il riepilogo: decisioni e attività da svolgere. **Trascrizione** riporta parola per parola ciò che è stato detto. All’inizio è chiusa e ne viene mostrata la durata; tocca **Mostra** per aprirla.

Se le note o la trascrizione non si caricano, la tua Machine riprova automaticamente per circa mezzo minuto. Dopo, tocca **Riprova**.

Ognuna ha le proprie opzioni **Aggiungi note** o **Aggiungi trascrizione**, **Carica file** per un file Markdown o di testo, **Modifica** e **Rimuovi** (tocca due volte). I contenuti aggiunti a una sezione restano lì. In una riunione che puoi modificare, tocca **Note** sotto il modulo per aprirle.

Se hai collegato [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) o [Notion](notion.md), le note del servizio compaiono in Note e la trascrizione in Trascrizione. Sono contrassegnate con **Da Zoom**, **Da Google Meet**, **Da Teams**, **Da Granola**, **Da Fireflies** o **Da Notion**. Non sostituiscono mai ciò che hai aggiunto: se sono presenti entrambi i contenuti, vengono mostrati entrambi.

Le note possono arrivare anche dall’evento della riunione nel calendario, se aggiunte dopo l’inizio, oppure via email da Zoom o Gemini. Al termine della riunione, The Machine crea attività dalle note solo quando indicano chiaramente i prossimi passi. Se le stesse note arrivano da due fonti, viene creata una sola attività, con la riunione come origine: «Origine: note di» seguito dalla riunione.

Le promesse fatte per te durante una riunione vengono considerate, anche se compaiono in note inoltrate da un collega. In due casi viene prima chiesta una conferma: se qualcuno con cui non hai mai avuto rapporti dice che hai accettato del lavoro gratuito, un prezzo più basso o un pagamento; oppure se viene chiesto di inviare qualcosa a un indirizzo che non hai mai usato.

Quando arrivano le note o la trascrizione di una riunione, The Machine scrive automaticamente le proprie note, contrassegnate con **The Machine, con contesto**. Compaiono accanto alle tue e a quelle dell’app, senza sostituirle.

Le note includono un breve riepilogo, le decisioni e le attività da svolgere con i relativi responsabili, nella lingua della riunione, oltre a una o due sezioni adatte al tipo di riunione, come le obiezioni durante una chiamata di vendita. Per individuare correttamente nomi e ruoli, The Machine legge la trascrizione (o, in sua assenza, le note dell’app), gli invitati come li conosce il tuo Graph, le riunioni precedenti con loro e le promesse ancora aperte.

I nomi trascritti in modo errato vengono scritti come li conosce il tuo Graph. Se non è sicura, The Machine lo indica: «Dentrion (probabilmente Deltrian)». Agli interlocutori senza nome viene assegnato un nome solo quando è chiaro chi sono. Il ruolo o l’organizzazione di una persona citati durante la riunione compaiono sotto **Persone** e vengono aggiunti a ciò che il tuo Graph sa.

**Verificato rispetto alla presentazione** elenca numeri, nomi o fatti citati durante la riunione che non corrispondono a quanto riportato in un file condiviso. The Machine controlla i file inviati via email agli invitati in prossimità della riunione e i tuoi documenti pertinenti, da [Documenti](docs.md), [Notion](notion.md) o [Obsidian](obsidian.md). Indica i file controllati.

Questa operazione viene eseguita una volta per riunione, usando il tuo modello in background meno costoso e nel rispetto dei limiti di utilizzo. Mentre scrive, la riunione mostra **Sto scrivendo le note…**. Se non riesce, compare **Riprova**.

Puoi aggiungere note e trascrizioni anche chiedendolo a The Machine. Per esempio, chiedi in un’attività: «Aggiungi questa trascrizione alla riunione di oggi sul consiglio di amministrazione». Una trascrizione viene aggiunta a Trascrizione, un riepilogo a Note. Nel Calendario, una riunione con note o trascrizione mostra **Note** o **Trascrizione**.

The Machine legge entrambi i contenuti per trovare i passaggi successivi della riunione. Sono di tipo Lavoro o Personale come la riunione e vengono condivisi con il tuo team solo se lo è anche la riunione.

Puoi aprire una riunione con questi dettagli ovunque la trovi: nella cronologia, nei risultati di una ricerca nei messaggi o come origine di un’attività. **Invito originale** nel menu **⋮** in alto a destra mostra l’invito così come è arrivato. Sul telefono si apre in una schermata dedicata: tocca **Indietro** in alto a sinistra o usa il pulsante Indietro del telefono per tornare alla schermata precedente.

## Aggiungere o modificare un evento

Puoi modificare qui il tuo calendario Google. Outlook e gli altri calendari sono di sola lettura. **Nuovo evento** ne aggiunge uno (sul telefono si trova sotto **+** nella barra superiore): scegli il calendario, un titolo e l’orario. Fai clic su un evento senza invitati in quel calendario per modificarlo o **Elimina** (tocca due volte).

**Dove** suggerisce i luoghi mentre scrivi: prima quelli che hai già usato e quelli delle tue organizzazioni, poi gli indirizzi di [OpenStreetMap](https://www.openstreetmap.org), una mappa gratuita. Per cercarli vengono inviate solo le parole che scrivi. Scegli un suggerimento o lascia il testo che hai inserito.

Con una Machine self-hosted puoi anche scegliere il servizio Photon per cercare gli indirizzi o disattivarlo: `place_search` in `config.json`.

**Invita** aggiunge persone dal tuo Graph o qualsiasi indirizzo email. L’opzione è disponibile solo nel tuo calendario. Le persone che riceveranno l’invito sono elencate sopra il pulsante, che indica anche il numero: **Aggiungi e invita 2**. Google invia gli inviti quando tocchi il pulsante, non prima. Se non aggiungi invitati, nessuno riceve inviti o aggiornamenti.

Un’attività può proporti una modifica, per esempio l’aggiunta di un ritiro. Mostra esattamente cosa cambierà e la modifica viene applicata solo quando tocchi **Aggiungi**, **Salva** o **Elimina**.

Non hai ancora riunioni? Se non hai collegato un calendario, **Collega il tuo calendario** apre Connessioni. Collega [Google Calendar](google-calendar.md), [Outlook Calendar](microsoft.md) o [un altro calendario](other-calendars.md).

## Conflitti con l’altro calendario

Quando una riunione di lavoro si sovrappone a un evento del tuo calendario personale, o viceversa, The Machine crea un’unica attività relativa all’evento più recente. Può preparare una breve nota per spostarlo oppure proporti di rifiutare l’invito. Non viene inviato nulla finché non approvi.

Se un evento si sovrappone a più impegni, viene creata un’unica attività per quell’evento. Se si verifica una nuova sovrapposizione mentre l’attività è aperta, viene aggiunta alla stessa attività. Dopo averla completata o scartata, ricompare solo se una riunione viene creata o modificata in seguito.

Gli eventi di tutto il giorno, gli eventi contrassegnati come libero e quelli provvisori non vengono considerati; ogni conflitto viene rilevato una sola volta. Non vengono considerati neanche la posizione di lavoro, il tempo di concentrazione e l’assenza dall’ufficio di Google. Sono esclusi anche i blocchi del calendario creati da te che contengono altre riunioni, come una giornata in ufficio: possono entrare in conflitto solo le riunioni al loro interno. Un blocco senza altre persone e senza riunioni, come un volo, può comunque entrare in conflitto con un evento a cui partecipano altre persone.

Un’attività di tipo Lavoro indica solo che c’è un conflitto, così il tuo team non vede mai l’evento personale. Solo tu puoi vedere con cosa è in conflitto: i primi due eventi e il numero di quelli successivi. Un’attività su cui non hai fatto nulla si chiude automaticamente se l’evento in conflitto è già stato aggiunto a un’altra attività o se non era un conflitto.

## Preparati per le riunioni

Prima di una riunione con persone esterne alla tua azienda, The Machine crea un’attività: **Preparati per** la riunione. È un breve riepilogo:

- **Chi:** chi sono, secondo il tuo Graph, con informazioni sul loro passato professionale, se disponibili.
- **Organizzazione:** di cosa si occupa la loro azienda, per chi lavora e a quale prezzo, se è pertinente alla riunione.
- **Finora:** di cosa avete discusso, cosa avete chiesto e proposto e a che punto siete. Dopo la riunione, questi messaggi diventano le fonti dell’attività.
- **Concordato in precedenza:**, **Modifiche da allora:** e **Ancora aperto:** cosa è emerso nelle riunioni precedenti con le stesse persone. Ogni riga rimanda alla riunione o al messaggio da cui proviene.
- **Promesse aperte:** cosa resta da fare a te o a loro, in base alle promesse sulla tua Machine.
- **Domande aperte:** cosa è ancora senza risposta.
- **Da decidere o portare:** cosa definire o portare con te e cosa probabilmente interessa agli altri.

Se in seguito arrivano nuovi messaggi sulla riunione, le informazioni che contengono compaiono in cima sotto **Modifiche da allora:**. Il resto del riepilogo rimane invariato.

Il riepilogo arriva la mattina di un giorno lavorativo: il giorno stesso della riunione se è nel pomeriggio, altrimenti il giorno lavorativo precedente. È da leggere: una volta letto, compare **Fatto**. Le promesse o le domande che richiedono un’azione hanno una propria attività.

Puoi chiedere informazioni sulla riunione nella sua chat oppure aggiungere ciò che sai. The Machine risponde o integra la tua nota nel riepilogo, per esempio sotto **Da decidere o portare**, e impara da ciò che aggiungi. Dal riepilogo non viene inviato nulla.

**Esercitati con questa riunione** è una funzione in anteprima, disattivata finché non la attivi con `meeting_practice` nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Dopo averla attivata, se un riepilogo di lavoro include la cronologia e c’è qualcosa da definire, scegli **Esercitati con questa riunione**. Se vuoi, aggiungi un obiettivo. Scrivi o usa il microfono, controlla il testo e tocca **Rispondi**. Una simulazione ti pone fino a tre domande basate sul riepilogo e sulle tue risposte. Non sa cosa pensano le altre persone. Se è disponibile una voce locale, dopo aver usato il microfono può leggere le domande ad alta voce.

Se hai appena scritto un’email sulla riunione, spesso c’è già un’attività e quindi non viene creato un riepilogo. In tal caso, **Esercitati con questa riunione** compare nell’attività fino all’inizio della riunione e usa le informazioni dell’attività e dei suoi messaggi.

Se hai configurato [Conversazione dal vivo](talk-live.md), scegli **Esercitati a voce** per fare le prove a voce. La parte simulata parla per prima e reagisce a ciò che dici, per un massimo di 10 minuti. Le sue battute sono indicate come **Simulazione**. Se non risponde, The Machine te lo dice entro pochi secondi: scegli **Riprova**. Ciò che viene detto non viene salvato nella chat dell’attività.

Dopo una risposta, scegli **Ricevi feedback** per scoprire un’opportunità che non hai colto e ricevere una risposta migliore, se il riepilogo contiene informazioni sufficienti. Per esercitarti vengono usate le impostazioni del modello e dell’input vocale. La funzione non può approvare o inviare nulla, fare promesse o insegnare a The Machine. Scegli **Esercitati di nuovo** per un altro tentativo oppure chiudi per eliminarlo. Per conservare le modifiche, usa la chat normale.

Le riunioni precedenti vengono considerate se vi ha partecipato almeno una persona esterna, indipendentemente dal nome della riunione e dall’indirizzo usato. The Machine legge le note conservate dalla tua Machine: le tue, quelle dell’app per riunioni o quelle che ti sono state inviate via email. Se non ci sono, legge la trascrizione o le note nell’evento del calendario. Le note più recenti hanno più peso e gli argomenti risolti in seguito non vengono più indicati come aperti.

Vengono considerate anche note e messaggi della [Storico](history.md), così il riepilogo include le riunioni precedenti al tuo primo accesso.

Un riepilogo di lavoro non legge note personali né contenuti della Machine di un’altra persona. Potresti leggerlo su uno schermo condiviso, quindi non include nemmeno le email della tua casella di lavoro che hanno generato solo attività personali, per esempio una domanda sulle foto di una festa. Il testo resta a tua disposizione: un passaggio di consegne non lo include e non può essere inviato per una revisione. Se non ci sono note, queste sezioni non compaiono.

Il riepilogo usa le informazioni già presenti sulla tua Machine. Se è la prima riunione con una persona di un’azienda, legge anche la pagina iniziale del sito web dell’azienda.

The Machine effettua anche una breve ricerca sul web sul nome della persona e sull’azienda. Usa il tuo account ChatGPT o Claude, consumando una piccola parte del relativo piano. Se hai configurato un provider di ricerca in OpenClaw, usa quello. Se usi una chiave API OpenAI o un altro modello senza aver configurato un provider, non viene effettuata alcuna ricerca. Per disattivare solo la ricerca tramite account, imposta `meeting_prep_signin_search` su `false` in `config.json`.

Alla ricerca vengono inviati solo il nome pubblico della persona, il nome dell’azienda e il sito web, mai i tuoi messaggi. I risultati includono un link e vengono riutilizzati per 30 giorni. Con ChatGPT, il modello indica la fonte e non ne verifica il contenuto: apri il link prima di fare affidamento su ciò che dice. Nella chat dell’attività compare **Ha cercato sul web**.

Così, una riunione che hai accettato può avere un riepilogo già prima che tu abbia scambiato una parola con l’altra persona: cosa fa la sua azienda, cosa significa per te e, se è possibile saperlo, chi è. Se è disponibile solo il nome, le informazioni trovate vengono usate solo se rimandano a una sola persona. Se **Cerca i contatti di lavoro** è disattivato in Impostazioni, Sicurezza, non viene cercato né consultato nulla.

Una riunione ricorrente riceve un riepilogo solo se ci sono novità dall’ultimo incontro: un messaggio, delle note o una promessa. Il riepilogo indica cosa è cambiato, non ripete quello precedente. Arriva una volta terminata la riunione precedente, per un massimo di due riunioni ricorrenti al giorno.

Una riunione solo con persone del tuo team riceve un riepilogo solo se le note di riunioni precedenti della stessa serie (o con lo stesso titolo, se presente in una delle riunioni) indicano qualcosa che devi fare: un tuo passaggio ancora aperto, una domanda rivolta a te, una decisione ancora da prendere o una promessa che hai fatto. I passaggi ancora da fare che spettano solo ai colleghi non bastano. The Machine non cerca informazioni sui colleghi e, quando possibile, il riepilogo arriva la mattina della riunione.

Se non c’è nulla di utile da dire, non viene creata un’attività. Le riunioni personali o rifiutate non ne ricevono una. Se una riunione viene spostata, mantiene la stessa attività all’orario aggiornato. Un’attività scartata non ricompare e quella di una riunione annullata si chiude da sola.

Se un aggiornamento modifica il contenuto di un riepilogo, i riepiloghi aperti delle riunioni future vengono riscritti una sola volta nella nuova versione. Titolo, fonti e posizione nell’elenco restano invariati. Un riepilogo che hai modificato, posticipato o chiuso non cambia; lo stesso vale per quello di una riunione che inizia tra pochi minuti.

I dettagli della riunione mostrano la relativa attività sotto **Attività**, a un tocco dalla sua chat.
