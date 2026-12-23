---
title: App Wear OS
area: getting-started
summary: Aggiungi attività con la voce, ricevi risposte immediate, parla con The Machine, registra le note delle riunioni e ascolta tutto il giorno (una funzione sperimentale) dal tuo orologio Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: b275977e07c3c42d
---
L’app complementare per Wear OS è inclusa in [The Machine per Android](mobile-app.md) su Google Play (Wear OS 4 e versioni successive). Usa l’accesso già attivo sul telefono Android associato, senza bisogno di associare o accedere separatamente dall’orologio.

L’orologio non conserva mai l’indirizzo, i cookie o le credenziali della tua Machine. Ogni richiesta passa dall’orologio all’app sul telefono tramite Wearable Data Layer di Google, poi il telefono comunica con la tua Machine.

## Configurazione

1. Installa The Machine sul tuo telefono Android da Google Play e accedi.
2. Apri Google Play sul tuo orologio Wear OS e installa The Machine dalla sezione App sul tuo telefono.
3. Le tue attività arrivano automaticamente dal telefono, senza bisogno di aprire l’app sul telefono. Finché non ne arriva nessuna, sull’orologio compare **Aggiornamento…**.
4. Facoltativo: aggiungi il riquadro **Aggiungi un’attività**, il riquadro **Parla**, il riquadro **Attività**, la complicazione **Attività** sul quadrante e il riquadro **The Machine** (la piccola Machine, qui sotto).

## Aggiungere un’attività con la voce

**Aggiungi un’attività** è il primo pulsante nella schermata principale dell’orologio e ha un riquadro dedicato. Premilo e di’ cosa c’è da fare: l’orologio inizia subito ad ascoltare. Quando smetti di parlare, la tua Machine aggiunge un’attività, proprio come fa **Nuova attività** nell’app. **Aggiunta** mostra il titolo. Per qualche minuto, puoi premere **Annulla** per rimuoverla come se non fosse mai stata aggiunta. Per scrivere, premi **Tastiera**. La prima volta, l’orologio ti chiederà di accedere al microfono.

Se il telefono non è vicino, l’orologio conserva l’attività e la invia alla tua Machine quando il telefono torna disponibile.

## Risposte immediate

Imposta The Machine come app assistente digitale dell’orologio da avviare tenendo premuto, poi tieni premuto e fai una domanda. Alcune domande comuni ricevono risposta in circa un secondo, usando le attività e le riunioni già presenti sull’orologio, senza chiamare l’IA:

- «Cosa c’è nella mia lista?»: il numero di attività in **Per te** e le prime tre.
- «Qual è la prossima?»: la prima attività in **Per te**.
- «C’è qualcosa di urgente?»: le attività in scadenza oggi o già scadute.
- «Qual è la mia prossima riunione?»: la prossima riunione nelle 24 ore successive e il suo orario.
- «Aggiungi … alla mia lista» o «Ricordami di …»: aggiunge un’attività, proprio come **Aggiungi un’attività**.

L’orologio riconosce queste richieste nella sua lingua. Tocca un’attività nella risposta per aprirla oppure premi **Parla** per continuare. Qualsiasi altra domanda avvia subito **Parla**, quindi ripetila lì. Se fai queste stesse domande con **Aggiungi un’attività**, ricevi una risposta invece di aggiungere un’attività.

## Parla in diretta dal polso

Tocca **Parla** nella schermata principale o nel riquadro **Parla**, oppure fai un’altra domanda all’assistente tenendo premuto, per avviare la modalità **Parla** completa nella barra laterale. Scorre le attività in **Per te** una alla volta, legge e modifica le bozze, posticipa le attività, le segna come fatte, aggiunge attività, cerca persone, progetti, riunioni e promesse, ricorda le conversazioni precedenti e supporta richieste come «fallo» e «segnala un bug». Scopri di più in [Parla dal vivo](talk-live.md#on-your-watch).

Se un’altra app apre The Machine, **Parla** resta in attesa finché non la tocchi.

Apri un’attività sull’orologio e tocca **Parla** per parlarne soltanto (fino a 10 minuti; la modalità **Parla** nella barra laterale dura fino a 30 minuti e mostra un conto alla rovescia nell’ultimo minuto).

L’audio usa il microfono e l’altoparlante dell’orologio oppure, se presenti, gli auricolari Bluetooth collegati. Il flusso passa dal telefono Android associato. Puoi interrompere parlando. Il microfono dell’orologio è attivo solo durante **Dal vivo** e quando non è disattivato. L’audio non viene mai salvato. Un’attività in corso mantiene aperta la modalità **Parla** anche a schermo spento. Per terminarla, basta salutare.

Se il collegamento al telefono si interrompe per un momento, sull’orologio compare **Riconnessione…** e la stessa conversazione riprende. Se **Parla** è già aperta sul computer, l’orologio propone **Chiudilo e inizia qui**.

L’invio con la voce segue le stesse regole della tua Machine: la bozza completa viene letta ad alta voce (destinatari, Cc, Ccn, oggetto, file e testo), l’invio avviene solo dopo un sì chiaro, **Annulla** mostra un conto alla rovescia sullo schermo dell’orologio e a voce, mentre le bozze troppo lunghe restano in attesa sul telefono o sul computer.

L’orologio non mostra le bozze né le segna come lette. Puoi leggere le bozze dal telefono o dal computer.

## Attività al polso

Aggiungi la complicazione **Attività** al quadrante per vedere quante attività ti aspettano in **Per te**: il numero è lo stesso che vedi nell’app in **Per te**. Toccalo per aprire l’app sull’orologio. Il riquadro **Attività** mostra i primi 3 titoli, mentre nell’app sull’orologio trovi tutte le attività in **Per te**, nell’ordine usato dall’app. Le richieste della tua Fleet e le attività oltre le prime 100 restano sul telefono. In fondo alla lista è indicato quante sono.

Tocca un’attività per leggerne il titolo, il riepilogo in una riga e la scadenza («Scade domani», «Scade gio»). Poi tocca **Parla**, **Segna come fatto** o **Posticipa**. Sull’orologio non c’è un pulsante per inviare direttamente. Puoi inviare solo tramite la lettura e la conferma di **Parla**, oppure dal telefono o dal computer.

Per risparmiare batteria, l’orologio non controlla mai la presenza di aggiornamenti a intervalli fissi. Il telefono invia le attività aggiornate quando la tua Machine manda un aggiornamento, dopo un’azione e ogni 15 minuti se un orologio è associato, anche se l’app sul telefono è chiusa. Se apri l’app sull’orologio, il riquadro o la complicazione quando le attività non vengono aggiornate da un po’, l’orologio chiede al telefono di inviarne di nuove.

## La piccola Machine

Aggiungi il riquadro **The Machine** per vedere il robot della tua Machine al polso. Il suo volto a LED mostra cosa succede: è tranquillo e indica quante cose richiedono la tua attenzione, ogni tanto si mette a ragionare mentre lavora a un **Fallo**, è felice quando tutto è fatto e dorme se il telefono ha effettuato la disconnessione o non ha ancora risposto. Toccalo per aprire l’app sull’orologio.

Se si addormenta perché il telefono non ha risposto, riprova automaticamente e si sveglia quando il telefono torna disponibile. Non devi aprire l’app.

Sugli altri quadranti, la nostra complicazione è **Attività**: mostra quante cose richiedono la tua attenzione e funziona su qualsiasi quadrante.

### Il quadrante The Machine

Con Wear OS 6, l’app sull’orologio include un suo quadrante. Lo trovi nell’elenco dei quadranti quando installi l’app, ma il quadrante che usi non cambia finché non lo scegli. Per usarlo, premi **Usa il quadrante The Machine** in fondo all’app sull’orologio, oppure tocca e tieni premuto il quadrante e scegli **The Machine**. Wear OS ti chiede una volta se l’app può cambiare il quadrante. Se hai risposto di no, sceglilo dall’elenco.

Il pulsante compare solo se non hai ancora scelto questo quadrante.

Il quadrante mostra l’ora e la data, la piccola Machine al centro con un indicatore di ciò che richiede la tua attenzione e il livello della batteria in basso. La Machine fa parte del quadrante, non è una complicazione che puoi cambiare. Tocca la Machine per aprire l’app sull’orologio. Quando tutto è fatto, festeggia e poi si riposa per risparmiare batteria.

Quando qualcosa richiede la tua attenzione, ogni volta che guardi l’orologio la vedi fare qualcosa di diverso per circa tre secondi: salutare, guardarsi intorno, fare stretching o leggere. Al mattino prende un caffè, la sera sbadiglia e nel fine settimana ascolta musica o annaffia una pianta. Quando restano una o due attività, dondola. Ogni tanto c’è una sorpresa.

Quando la tua Machine lavora a un **Fallo**, circa una volta ogni tre o quattro volte che guardi l’orologio la vedrai al lavoro: scrive, ragiona o legge il giornale. Il numero di attività non cambia. Smette quando il lavoro è finito oppure, se ci mette di più, dopo 10 minuti.

Puoi scegliere cosa mostrare nei due anelli laterali: inizialmente mostrano il meteo (o i passi se non ci sono dati meteo) e la frequenza cardiaca. Tocca e tieni premuto il quadrante, poi premi **Personalizza** per modificarli. Tocca un anello per aprire la relativa app. L’anello della frequenza cardiaca apre l’app per la frequenza cardiaca dell’orologio.

Con lo schermo sempre attivo, il quadrante diventa grigio e si oscura: niente luce, colori o movimento. La piccola Machine mantiene il suo stato d’animo, ferma in una delle sue pose con il numero di attività, mentre festeggia o dorme. L’ora, la batteria, gli anelli e il numero di attività continuano ad aggiornarsi.

## Registrare le note di una riunione

Tocca **Registra riunione** sull’orologio (o nel riquadro **Parla**). Sullo schermo compare un promemoria per avvisare le altre persone che la registrazione è attiva. La registrazione inizia solo quando premi **Avvia registrazione**.

Durante la registrazione, l’orologio mostra un timer in tempo reale, i pulsanti **Metti in pausa** e **Ferma** e un indicatore di attività sul quadrante. Puoi registrare fino a 2 ore. **Metti in pausa** spegne il microfono e ferma il timer. **Riprendi** continua la stessa registrazione.

La batteria dell’orologio si è scaricata, si è riavviato o si è aggiornato durante la registrazione? Le note vengono create da quello che è stato registrato fino a quel momento, fino all’ultimo mezzo minuto. Per riceverle, l’orologio deve essere acceso e vicino al telefono. Apri The Machine sull’orologio per inviarle subito.

L’audio viene trasmesso al telefono in clip di 30 secondi. La tua Machine lo trascrive come descritto in [Inserimento vocale](voice-input.md), lo associa alla riunione in calendario con cui si sovrappone e crea le note della riunione e le attività di follow-up. Se più riunioni si sovrappongono, ha la precedenza una riunione con altre persone rispetto a una a cui partecipi da solo, e una con un link Zoom, Meet o Teams rispetto a una senza link. Se non c’è una riunione chiaramente corrispondente, le note vengono salvate come personali.

Quando le note sono pronte, sul telefono e sull’orologio compare **Note pronte**. Un’attività chiamata **Note dalla registrazione delle 14:02** (o **Note da** seguito dal nome della riunione) contiene il riepilogo completo. Tocca **Leggere le note** per aprirle. I passaggi successivi che nessun altro ha preso in carico spettano a te.

L’audio viene eliminato dall’orologio e dal telefono non appena la tua Machine conferma di aver ricevuto ogni clip. Non viene inviato a terzi, al di fuori del provider IA configurato per la tua Machine.

## Ascoltare tutto il giorno

È una funzione sperimentale, disattivata finché non la attivi con `"wear_listen_all_day": true` nelle `config.json` della tua Machine. Non è disponibile in nessun altro punto. Una volta attivata, nella schermata principale dell’orologio compare **Ascolta tutto il giorno**.

Quando è in ascolto, **In ascolto tutto il giorno** è la prima voce nella schermata principale, con un punto rosso, e sul quadrante compare l’icona che indica l’attività. Tocca una volta per mettere in pausa e spegnere il microfono. **Interrompi l’ascolto** lo disattiva.

L’orologio conserva solo la voce: suoni con l’altezza tipica di una persona che parla e con variazioni simili a quelle della voce. Ogni segmento di parlato, che termina dopo un minuto di silenzio o al raggiungimento di 10 minuti, viene inviato alla tua Machine. Se un segmento si verifica durante una riunione in calendario, viene aggiunto alle relative note.

Gli altri segmenti vengono conservati in privato come conversazioni: quelli separati da pochi minuti o meno vengono uniti in una sola conversazione, con un’unica trascrizione e un solo insieme di note. Vengono inclusi nella ricerca, nel tuo Graph e nella memoria, come le altre fonti, ma non creano un’attività «Note dalla tua registrazione». Solo un vero follow-up diventa un’attività, per esempio qualcosa che hai promesso o che qualcuno ti ha chiesto, con la conversazione indicata come fonte.

Il silenzio, i rumori come fruscii, passi o traffico, un ronzio costante come quello di un ventilatore o di un frigorifero e i suoni brevi non lasciano mai l’orologio. Lo stesso vale per i segmenti con pochissima voce e per la musica con poche pause, come molta musica pop. Le conversazioni davanti a una TV o con musica di sottofondo a basso volume vengono conservate. Quelle con musica quasi altrettanto forte potrebbero non essere conservate. L’audio di ogni segmento viene eliminato dall’orologio e dal telefono non appena la tua Machine lo riceve.

Dopo un aggiornamento dell’app, il riavvio dell’orologio o un’interruzione dell’app da parte dell’orologio per liberare memoria, Android non consente all’app di riattivare il microfono da sola. Sul quadrante e nelle notifiche compare **Ascolto interrotto dopo un aggiornamento** (o dopo un riavvio). Tocca una volta per riattivare l’ascolto. Se lo hai messo in pausa o interrotto tu, resta disattivato e non compare alcun messaggio.

Tenere il microfono attivo consuma batteria. Perciò, quando c’è silenzio, l’orologio fa solo brevi rilevazioni: ascolta per mezzo secondo ogni 5 secondi, con il microfono spento e l’orologio in modalità sospensione nel frattempo. Non appena rileva un possibile segnale vocale, il microfono resta acceso fino alla fine del segmento. Di solito si perdono i primi 2 o 3 secondi di conversazione, a volte fino a circa 5. Tanto i commenti brevi non vengono conservati.

Il microfono si spegne automaticamente anche quando l’orologio non è al polso, è in modalità Riposo o in modalità Teatro. In questi casi, nella schermata principale compare **Fuori dal polso: microfono spento** o **Modalità Riposo: microfono spento**. L’ascolto riprende automaticamente quando rimetti l’orologio al polso. Non tutti gli orologi comunicano alle app quando vengono tolti.

Per ridurre il consumo di dati, con l’app aggiornata sul telefono l’orologio comprime l’audio a circa un decimo delle dimensioni iniziali e lo invia in blocchi ogni pochi minuti, invece che ogni 30 secondi. Quando è in carica, lo invia subito. Le note arrivano quindi qualche minuto dopo.

Una seconda funzione sperimentale, `"listen_richer_notes": true`, arricchisce le note. Un segmento viene associato solo a una riunione a cui parteciperai, mai a una che hai rifiutato, a una riunione di un collega in un calendario condiviso a cui non partecipi o a un blocco di concentrazione. Se la riunione ha una trascrizione, creata da Google Meet, Zoom o un’altra app per riunioni, le note vengono scritte usando quella trascrizione, una volta terminata la riunione.

Quando è attiva, una conversazione avvenuta fuori da una riunione riceve un titolo breve che ne descrive l’argomento invece di «Conversazione».

Una terza funzione sperimentale, `"listen_voice_labels": true`, indica chi ha detto cosa. La tua Machine distingue da sola le persone che parlano: i tuoi interventi sono indicati come «Tu», gli altri come «Interlocutore 2», «Interlocutore 3» e così via. Le note attribuiscono ogni promessa a chi l’ha fatta. Se gli invitati alla riunione o un nome pronunciato rendono chiaro chi sta parlando, le note riportano il nome.

La funzione impara come suona la tua voce solo dai tuoi input vocali. Usala per circa un minuto in totale. Ciò che impara resta sulla tua Machine. Per cancellarlo, vai in **Impostazioni**, **Generale**, **La tua voce** e premi **Elimina**. Le altre persone vengono considerate solo durante l’elaborazione di un segmento e non vengono mai salvate. Per questa funzione, l’audio non lascia mai la tua Machine. A volte le etichette possono essere sbagliate, soprattutto per i commenti brevi.

Sotto **Interrompi l’ascolto**, l’orologio mostra il consumo per ora dopo i primi 15 minuti, poi il livello della batteria all’inizio dell’ascolto e quello attuale. Il tempo in carica non viene conteggiato: il calcolo riparte da zero quando togli l’orologio dalla carica. Dopo aver interrotto l’ascolto, viene mostrato l’ultimo dato. Avvisa le persone intorno a te quando la funzione è attiva.

## Quando il telefono non è vicino

Se il telefono non è vicino, sull’orologio compare **Telefono non connesso**. Per usare **Parla** in diretta serve il telefono, quindi non si avvia finché non si riconnette. Le azioni come **Aggiungi un’attività**, **Segna come fatto**, **Posticipa** e le clip delle riunioni registrate restano in coda sull’orologio e vengono inviate automaticamente quando il telefono si riconnette. Se non è possibile raggiungere la tua Machine, restano in coda e l’invio viene riprovato.

Una registrazione in attesa di invio non viene mai eliminata automaticamente. In **Registra riunione** la trovi con le opzioni **Invia ora** e **Scarta**.

Tutto ciò che è in attesa appartiene alla Machine su cui avevi effettuato l’accesso dal telefono quando l’hai creato. Se ora dal telefono hai effettuato l’accesso a un’altra Machine, l’orologio elimina gli elementi in attesa e te lo comunica, invece di inviarli alla nuova Machine.
