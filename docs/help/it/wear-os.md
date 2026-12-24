---
title: App Wear OS per smartwatch
area: getting-started
summary: Aggiungi attività a voce, ricevi risposte immediate, parla con The Machine, registra note delle riunioni e ascolta tutto il giorno (in via sperimentale) dal tuo smartwatch Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: f0720e7bb5b379dc
---
L’app companion per Wear OS è inclusa in [The Machine per Android](mobile-app.md) su Google Play (Wear OS 4 e versioni successive). Usa l’accesso già attivo sul telefono Android abbinato: non serve abbinare o accedere separatamente dallo smartwatch.

Lo smartwatch non conserva mai l’indirizzo della tua Machine, i cookie o le credenziali. Ogni richiesta passa dallo smartwatch all’app sul telefono tramite il Wearable Data Layer di Google, poi il telefono comunica con la tua Machine.

## Configurazione

1. Installa The Machine sul tuo telefono Android da Google Play e accedi.
2. Apri Google Play sullo smartwatch Wear OS e installa The Machine dalla sezione App sul telefono.
3. Le attività arrivano automaticamente dal telefono, senza aprire l’app. Finché non arriva la prima, lo smartwatch mostra **Aggiornamento…**.
4. Facoltativo: aggiungi il riquadro **Aggiungi un’attività**, il riquadro **Parla**, il riquadro **Attività**, la complicazione **Attività** del quadrante e il riquadro **The Machine** (la piccola Machine, più avanti).

## Aggiungere un’attività a voce

**Aggiungi un’attività** è il primo pulsante della schermata principale dello smartwatch e ha un riquadro dedicato. Premilo e di’ cosa c’è da fare: lo smartwatch inizia subito ad ascoltare e, quando smetti di parlare, la tua Machine aggiunge l’attività, come fa **Nuova attività** nell’app. **Aggiunta** mostra il titolo. Per alcuni minuti, **Annulla** la rimuove come se non fosse mai stata aggiunta. Per scrivere invece, premi **Tastiera**. La prima volta, lo smartwatch chiede l’accesso al microfono.

Se il telefono non è nelle vicinanze, l’attività resta sullo smartwatch e viene inviata alla tua Machine quando il telefono torna raggiungibile.

## Risposte immediate

Imposta The Machine come assistente digitale dello smartwatch da attivare con una pressione prolungata, poi tieni premuto e fai una domanda. Alcune domande comuni ricevono risposta in circa un secondo, usando le attività e le riunioni già presenti sullo smartwatch, senza chiamare l’IA:

- «Cosa c’è nella mia lista?»: quante attività ci sono in **Per te** e le prime tre.
- «Qual è la prossima?»: l’attività in cima a **Per te**.
- «C’è qualcosa di urgente?»: le attività in scadenza oggi o in ritardo.
- «Qual è la mia prossima riunione?»: la prossima riunione nelle 24 ore successive e a che ora.
- «Aggiungi … alla mia lista» o «Ricordami di …»: aggiunge un’attività, come fa **Aggiungi un’attività**.

Lo smartwatch riconosce queste richieste nella lingua impostata. Tocca un’attività nella risposta per aprirla oppure premi **Parla** per continuare. Qualsiasi altra domanda avvia subito **Parla**, quindi rifalla lì. Se fai le stesse domande con **Aggiungi un’attività**, ricevi una risposta invece di creare un’attività.

## Parla dal polso

Tocca **Parla** nella schermata principale o nel riquadro **Parla**, oppure fai un’altra domanda all’assistente con una pressione prolungata, per avviare la conversazione completa nella barra laterale. Passa in rassegna **Per te**, una voce alla volta, legge e modifica le bozze, le posticipa, le segna come completate, aggiunge attività, cerca persone, progetti, riunioni e promesse, ricorda le conversazioni precedenti e supporta richieste come «fallo» e «segnala un bug». Scopri di più in [Conversazione dal vivo](talk-live.md#on-your-watch).

Quando un’altra app apre The Machine, la conversazione attende che tu tocchi **Parla**.

Apri un’attività sullo smartwatch e tocca **Parla** per parlarne solo con l’assistente (fino a 10 minuti; la conversazione nella barra laterale dura fino a 30 minuti e mostra un conto alla rovescia nell’ultimo minuto).

L’audio usa il microfono e l’altoparlante dello smartwatch oppure, se presenti, gli auricolari Bluetooth collegati. Viene trasmesso tramite il telefono Android abbinato. Puoi interrompere l’assistente parlando. Il microfono dello smartwatch è attivo solo mentre **Dal vivo** è attivo e l’audio non è mai disattivato. Il microfono dello smartwatch è attivo solo mentre **Dal vivo** è attivo e non è silenziato. L’audio non viene mai salvato. Un’attività in corso mantiene attiva la conversazione a schermo spento; per terminarla, saluta.

Se la connessione al telefono si interrompe per un momento, lo smartwatch mostra **Riconnessione…** e riprende la stessa conversazione. Se la conversazione è già aperta sul computer, lo smartwatch propone **Chiudilo e inizia qui**.

L’invio a voce segue le stesse regole della tua Machine: la bozza completa viene letta ad alta voce (destinatari, Cc, Ccn, oggetto, file e testo), viene inviata solo dopo un sì chiaro, **Annulla** mostra un conto alla rovescia sullo schermo dello smartwatch e a voce, e le bozze troppo lunghe restano in attesa sul telefono o sul computer.

Lo smartwatch non mostra le bozze e non le segna come lette. Puoi leggere le bozze dal telefono o dal computer.

## Attività dal polso

Aggiungi la complicazione **Attività** al quadrante per vedere quante attività ci sono in **Per te**: il numero è lo stesso mostrato nell’app accanto a **Per te**. Toccala per aprire l’app sullo smartwatch. Il riquadro **Attività** mostra i primi 3 titoli, mentre l’app sullo smartwatch elenca tutte le voci di **Per te** nell’ordine dell’app. Le richieste provenienti dalla tua Fleet e le attività successive alle prime 100 restano sul telefono; in fondo alla lista ne viene indicato il numero.

Tocca un’attività per leggerne il titolo, il riepilogo di una riga e la scadenza («Scade domani», «Scade gio»), poi tocca **Parla**, **Segna come completata** o **Posticipa**. Sullo smartwatch non c’è un pulsante per inviare direttamente: l’invio avviene solo dopo la lettura e la conferma tramite Parla, oppure dal telefono o dal computer.

Per risparmiare batteria, lo smartwatch non controlla mai gli aggiornamenti a intervalli regolari. Il telefono invia le attività aggiornate quando la tua Machine manda un aggiornamento, dopo un’azione e ogni 15 minuti se è abbinato uno smartwatch, anche con l’app del telefono chiusa. Se apri l’app, il riquadro o la complicazione delle attività dopo che sono trascorsi più di 15 minuti dall’ultimo aggiornamento, lo smartwatch chiede al telefono di inviarne di nuove.

## La piccola Machine

Aggiungi il riquadro **The Machine** per vedere il robot della tua Machine al polso. Il viso a LED mostra come va: è tranquillo e indica quante cose richiedono la tua attenzione, ogni tanto pensa mentre lavora a un **Fallo**, è felice quando tutto è fatto e dorme se il telefono non ha effettuato l’accesso o non ha ancora risposto. Toccala per aprire l’app sullo smartwatch.

Se si addormenta perché il telefono non ha risposto, riprova da sola e si sveglia quando il telefono risponde. Non serve aprire l’app.

Sugli altri quadranti, la nostra complicazione è **Attività**: mostra quante cose richiedono la tua attenzione e funziona su qualsiasi quadrante.

### Il quadrante The Machine

Su Wear OS 6, l’app dello smartwatch include il suo quadrante. Compare nell’elenco dei quadranti quando installi l’app, ma il quadrante attuale non cambia finché non lo scegli tu. Per usarlo, premi **Usa il quadrante The Machine** in fondo all’app dello smartwatch oppure tieni premuto il quadrante e scegli **The Machine**. Wear OS chiede una volta se l’app può cambiare il quadrante; se hai risposto di no, selezionalo dall’elenco.

Il pulsante compare solo finché non hai scelto questo quadrante.

Il quadrante mostra l’ora e la data, la piccola Machine al centro con un indicatore di ciò che richiede la tua attenzione e la batteria in basso. The Machine fa parte del quadrante, non è una complicazione che puoi cambiare; toccala per aprire l’app dello smartwatch. Quando tutto è fatto, festeggia e poi si riposa per risparmiare batteria.

Quando qualcosa richiede la tua attenzione, la piccola Machine assume una posa alla volta e si muove un po’ quando guardi lo smartwatch: saluta, legge, si stiracchia, prende un caffè o ascolta musica. Ogni tre minuti cambia posa. In tarda serata sbadiglia e sceglie pose più tranquille; nel fine settimana passa una farfalla.

Quando la tua Machine lavora a un **Fallo**, ogni tanto la vedi all’opera: scrive, ragiona o legge il giornale. Il numero resta visibile. Si ferma quando il lavoro è finito o dopo 10 minuti, se l’esecuzione dura più a lungo.

Puoi scegliere cosa mostrare nei due anelli laterali: inizialmente indicano il meteo (o i passi se non è disponibile) e la frequenza cardiaca. Tieni premuto il quadrante e premi **Personalizza** per cambiarli. Tocca un anello per aprire l’app corrispondente; l’anello della frequenza cardiaca apre l’app della frequenza cardiaca dello smartwatch.

Con lo schermo sempre attivo, il quadrante diventa grigio e si scurisce: niente luce, colori o movimento. La piccola Machine mantiene la posa e l’umore che ha in quel momento: tranquilla con il suo numero, festeggia oppure dorme. L’ora, la batteria, gli anelli e il numero delle tue attività continuano ad aggiornarsi.

## Registrare le note di una riunione

Tocca **Registra riunione** sullo smartwatch (o nel riquadro **Parla**). Sullo schermo compare un promemoria per avvisare le persone presenti che la registrazione è attiva. La registrazione inizia solo quando premi **Avvia registrazione**.

Durante la registrazione, lo smartwatch mostra un timer in tempo reale, i pulsanti **Metti in pausa** e **Ferma** e un indicatore di attività sul quadrante. La registrazione può durare fino a 2 ore. **Metti in pausa** disattiva il microfono e ferma il timer. **Riprendi** continua la stessa registrazione.

Se la batteria dello smartwatch si esaurisce, si riavvia o si aggiorna durante la registrazione, le note includono ciò che è stato registrato fino a quel momento, fino all’ultimo mezzo minuto, quando lo smartwatch si riaccende ed è vicino al telefono. Apri The Machine sullo smartwatch per inviarle subito.

L’audio viene trasmesso al telefono in segmenti di 30 secondi. La tua Machine lo trascrive come descritto in [Inserimento vocale](voice-input.md), lo associa alla riunione di calendario con cui coincide e crea note della riunione e attività di follow-up. Se ci sono più riunioni contemporanee, viene prima quella con altre persone, poi quella a cui partecipi da solo; tra queste, viene prima quella con un link Zoom, Meet o Teams. Se non c’è una riunione chiaramente identificabile, le note vengono salvate come personali.

Quando le note sono pronte, il telefono e lo smartwatch mostrano **Note pronte**. Un’attività chiamata **Note della registrazione delle 14:02** (o **Note di** seguito dal nome della riunione) include il riepilogo completo; **Leggere le note** le apre. Un’attività successiva di cui nessun altro si è occupato viene assegnata a te.

L’audio viene eliminato dallo smartwatch e dal telefono non appena la tua Machine conferma di aver ricevuto ogni segmento. Non viene inviato a terzi, tranne che al provider IA configurato per la tua Machine.

## Ascoltare tutto il giorno

È una funzione sperimentale, disattivata finché non la attivi tu con `"wear_listen_all_day": true` nelle `config.json` della tua Machine. Non è disponibile altrove. A quel punto, la schermata principale dello smartwatch mostra **Ascolta tutto il giorno**.

Quando l’ascolto è attivo, **Ascolto tutto il giorno** è la prima voce nella schermata principale, accompagnata da un punto rosso, e il quadrante mostra l’icona di attività. Tocca una volta per mettere in pausa e disattivare il microfono. **Interrompi ascolto** termina l’ascolto.

Lo smartwatch conserva solo la voce: suoni con l’intonazione di una persona che parla, che varia come quella della voce. Ogni segmento di parlato, che termina dopo un minuto di silenzio o dopo 10 minuti, viene inviato alla tua Machine. Se avviene durante una riunione di calendario, viene aggiunto alle note della riunione.

Il resto viene conservato senza avvisi come conversazioni: i segmenti separati da pochi minuti o meno vengono uniti in un’unica conversazione, con una trascrizione e un set di note. Vengono inclusi nella ricerca, nel tuo Graph e nella memoria, come le altre fonti, ma non creano un’attività «Note della registrazione». Solo un vero follow-up diventa un’attività, per esempio una promessa che hai fatto o una richiesta che hai ricevuto, con la conversazione come fonte.

Il silenzio, i rumori come fruscii, passi o traffico, i ronzii costanti come quelli di un ventilatore o di un frigorifero e i suoni brevi non lasciano mai lo smartwatch. Lo stesso vale per i segmenti con pochissima voce e per la musica con poche pause, come molta musica pop. Le conversazioni in TV o con musica di sottofondo a basso volume vengono conservate; quelle con musica quasi altrettanto alta potrebbero non esserlo. L’audio di ogni segmento viene eliminato dallo smartwatch e dal telefono quando la tua Machine lo riceve.

Dopo un aggiornamento dell’app, il riavvio dello smartwatch o se lo smartwatch la interrompe per liberare memoria, Android non consente all’app di riattivare il microfono da sola. Lo smartwatch mostra quindi **Ascolto interrotto dopo un aggiornamento** (o dopo un riavvio) sul quadrante e nelle notifiche. Tocca una volta per riprendere l’ascolto. Se lo hai messo in pausa o interrotto, resta così e non compare alcun avviso.

Tenere il microfono attivo consuma batteria, quindi quando è tutto tranquillo lo smartwatch fa solo dei campionamenti: ascolta per mezzo secondo ogni 5 secondi, con il microfono spento e lo smartwatch in standby nel frattempo. Appena rileva qualcosa che potrebbe essere una voce, il microfono resta attivo finché il segmento di parlato non termina. Perciò di solito i primi 2 o 3 secondi di una conversazione non vengono registrati, a volte fino a circa 5 secondi. I commenti brevi non venivano comunque conservati.

Il microfono si disattiva automaticamente anche quando lo smartwatch non è al polso, è in modalità Riposo o in modalità Teatro. In quel caso, la schermata principale mostra **Fuori dal polso: microfono spento** o **Modalità Riposo: microfono spento**. L’ascolto riprende automaticamente quando lo smartwatch torna al polso. Non tutti gli smartwatch comunicano alle app quando vengono tolti.

Per ridurre i costi di invio, lo smartwatch comprime l’audio a circa un decimo delle dimensioni originali (con l’app del telefono aggiornata) e lo invia in batch ogni pochi minuti, invece che ogni 30 secondi, oppure subito se è in carica. Per questo le note arrivano qualche minuto dopo.

Un secondo esperimento aggiuntivo, `"listen_richer_notes": true`, rende le note più dettagliate. Un segmento viene associato solo a una riunione a cui parteciperai: mai a una che hai rifiutato, a quella di un collega in un calendario condiviso a cui non partecipi o a un blocco di concentrazione. Se per la riunione esiste una trascrizione proveniente da Google Meet, Zoom o un’altra app per riunioni, le note vengono create a partire da quella una volta terminata la riunione.

Se attivi questa opzione, una conversazione al di fuori di una riunione riceve un titolo breve che ne indica l’argomento, al posto di «Conversazione».

Un terzo esperimento, `"listen_voice_labels": true`, indica chi ha detto cosa. La tua Machine distingue da sola le persone che parlano: i tuoi interventi sono indicati come «Tu», gli altri come «Speaker 2», «Speaker 3» e così via. Nelle note, ogni promessa viene attribuita alla persona che l’ha fatta. Se gli invitati alla riunione o un nome pronunciato ad alta voce permettono di identificare qualcuno, nelle note viene usato il suo nome.

La tua Machine impara a riconoscere la tua voce solo dai tuoi input vocali: usala per circa un minuto in totale prima. Ciò che ha imparato resta sulla tua Machine e puoi eliminarlo da **Impostazioni**, **Generale**, **La tua voce**, **Elimina**. Le altre persone che parlano vengono considerate solo durante l’elaborazione di un segmento, non vengono mai salvate e per questa funzione nessun audio lascia la tua Machine. A volte le etichette possono essere sbagliate, soprattutto per gli interventi brevi.

Sotto **Interrompi ascolto**, lo smartwatch mostra il consumo orario dopo i primi 15 minuti, poi il livello della batteria all’inizio dell’ascolto e quello attuale. Il tempo trascorso in carica non viene conteggiato: il calcolo riparte quando togli lo smartwatch dalla carica. Dopo aver interrotto l’ascolto, l’ultimo valore resta visibile. Avvisa le persone che hai intorno quando la funzione è attiva.

## Quando il telefono non è vicino

Se il telefono non è nelle vicinanze, lo smartwatch mostra **Telefono non connesso**. **Parla** in diretta richiede il telefono e non si avvia finché non si riconnette. Le azioni come **Aggiungi un’attività**, **Segna come completata**, **Posticipa** e i segmenti delle riunioni registrate restano in coda privata sullo smartwatch e vengono inviati automaticamente quando il telefono si riconnette. Se la tua Machine non è raggiungibile, restano in coda e l’invio viene ritentato.

Una registrazione in attesa di invio non viene mai eliminata automaticamente. **Registra riunione** la mostra con le opzioni **Invia ora** e **Scarta**.

Tutto ciò che è in attesa è associato alla Machine su cui avevi effettuato l’accesso dal telefono quando l’hai creato. Se ora il telefono è connesso a un’altra Machine, lo smartwatch elimina gli elementi in attesa e te lo comunica, invece di inviarli alla nuova Machine.
