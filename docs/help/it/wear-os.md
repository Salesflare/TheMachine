---
title: App per Wear OS
area: getting-started
summary: Aggiungi attività con la voce, ricevi risposte immediate, parla con The Machine, registra note delle riunioni e ascolta tutto il giorno (un esperimento) dal tuo orologio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 122c7cb2dd8ed9dc
---
L’app companion per Wear OS è inclusa in [The Machine per Android](mobile-app.md) su Google Play (Wear OS 4 e versioni successive). Funziona usando l’accesso già attivo sul tuo telefono Android associato, senza dover associare o accedere separatamente dall’orologio.

L’orologio non conserva mai l’indirizzo della tua Machine, i cookie o le credenziali. Ogni richiesta passa dall’orologio all’app sul telefono tramite il Wearable Data Layer di Google, poi il telefono comunica con la tua Machine.

## Configurazione

1. Installa The Machine sul tuo telefono Android da Google Play e accedi.
2. Apri Google Play sul tuo orologio Wear OS e installa The Machine da App sul telefono.
3. Le tue attività arrivano automaticamente dal telefono, senza dover aprire l’app sul telefono. Finché non ne arriva la prima, sull’orologio compare **Aggiornamento…**.
4. Facoltativo: aggiungi il riquadro **Aggiungi un’attività**, il riquadro **Parla**, il riquadro **Attività** e la complicazione **Attività** al quadrante dell’orologio.

## Aggiungere un’attività con la voce

**Aggiungi un’attività** è il primo pulsante nella schermata principale dell’orologio e ha un riquadro dedicato. Premilo e dì cosa c’è da fare: l’orologio ascolta subito e, quando smetti di parlare, la tua Machine aggiunge il contenuto come attività, proprio come **Nuova attività** nell’app. **Aggiunta** mostra il titolo. Per alcuni minuti, **Annulla** la rimuove come se non fosse mai stata aggiunta. Per scrivere, premi **Tastiera**. La prima volta, l’orologio chiede l’autorizzazione per usare il microfono.

Se il telefono non è nelle vicinanze, l’attività resta sull’orologio e viene inviata alla tua Machine quando il telefono torna vicino.

## Risposte immediate

Imposta The Machine come app assistente digitale dell’orologio da avviare tenendo premuto, poi tieni premuto e fai una domanda. Alcune domande comuni ricevono risposta in circa un secondo, usando le attività e le riunioni già presenti sull’orologio, senza chiamare l’IA:

- «Cosa c’è nella mia lista?»: il numero di attività in **Per te** e le prime tre.
- «Qual è la prossima?»: la prima attività in **Per te**.
- «C’è qualcosa di urgente?»: le attività in scadenza oggi o già scadute.
- «Qual è la prossima riunione?»: la prossima riunione nelle 24 ore successive e l’orario.
- «Aggiungi … alla mia lista» o «Ricordami di …»: aggiunge un’attività, proprio come **Aggiungi un’attività**.

L’orologio riconosce queste domande nella sua lingua. Tocca un’attività nella risposta per aprirla oppure **Parla** per continuare. Qualsiasi altra domanda avvia subito **Parla**, quindi ripetila lì. Se pronunci le stesse domande in **Aggiungi un’attività**, ricevi una risposta invece di creare un’attività.

## Parla dal vivo dal polso

Tocca **Parla** nella schermata principale o nel riquadro **Parla**, oppure fai un’altra domanda all’assistente tenendo premuto, per avviare la conversazione completa nella barra laterale. Esamina **Per te** un’attività alla volta, legge e modifica le bozze, posticipa le attività, le segna come fatte, aggiunge attività, cerca persone, progetti, riunioni e promesse, ricorda le conversazioni precedenti e supporta i comandi «fallo» e «segnala un bug». Vedi [Parla dal vivo](talk-live.md#on-your-watch).

Quando un’altra app apre The Machine, la conversazione attende che tocchi **Parla**.

Apri un’attività sull’orologio e tocca **Parla** per parlare solo di quell’attività (fino a 10 minuti; la conversazione nella barra laterale dura fino a 30 minuti e mostra un conto alla rovescia nell’ultimo minuto).

L’audio usa il microfono e l’altoparlante dell’orologio oppure gli auricolari Bluetooth collegati, se presenti, e passa dal telefono Android associato. Puoi interrompere parlando. Il microfono dell’orologio è attivo solo quando la conversazione è **Dal vivo** e non è silenziato, e l’audio non viene mai salvato. Un’attività in corso mantiene la conversazione attiva a schermo spento. Per terminarla, dì «arrivederci».

Se la connessione al telefono si interrompe per un momento, sull’orologio compare **Riconnessione…** e la stessa conversazione riprende. Se la conversazione è già aperta sul computer, l’orologio propone **Termina e inizia qui**.

L’invio vocale segue le stesse regole della tua Machine: la bozza completa viene letta ad alta voce (destinatari, Cc, Ccn, oggetto, file e testo), serve un sì chiaro per inviare, **Annulla** avvia un conto alla rovescia sullo schermo dell’orologio e tramite voce, e le bozze troppo lunghe attendono sullo schermo del telefono o del computer.

L’orologio non mostra le bozze e non le segna come visualizzate. Puoi leggerle sul telefono o sul computer.

## Attività al polso

Aggiungi la complicazione **Attività** al quadrante per vedere quante attività ci sono in **Per te**: il numero è lo stesso mostrato in **Per te** nell’app. Toccala per aprire l’app sull’orologio. Il riquadro **Attività** mostra i titoli delle prime 3 attività, mentre l’app dell’orologio elenca tutte le attività di **Per te** nell’ordine dell’app. Le richieste dalla tua Fleet e le attività successive alle prime 100 restano sul telefono; in fondo alla lista è indicato quante sono.

Tocca un’attività per leggerne il titolo, il riepilogo di una riga e la scadenza («Scade domani», «Scade gio»), poi tocca **Parla**, **Segna come fatta** o **Posticipa**. Sull’orologio non c’è un pulsante per inviare direttamente: l’invio avviene solo tramite la lettura e la conferma di Parla, oppure dal telefono o dal computer.

Per risparmiare batteria, l’orologio non controlla mai gli aggiornamenti a intervalli regolari. Il telefono invia nuove attività quando la tua Machine trasmette un aggiornamento, dopo un’azione e ogni 15 minuti se l’orologio è associato, anche quando l’app sul telefono è chiusa. Se le attività sono meno recenti, aprendo l’app, il riquadro o la complicazione sull’orologio viene chiesto al telefono di inviarne di nuove.

## Registrare note di una riunione

Tocca **Registra riunione** sull’orologio (o nel riquadro **Parla**). Sullo schermo compare un promemoria che ti invita a dire ai partecipanti che la registrazione è attiva. La registrazione inizia solo quando premi **Avvia registrazione**.

Durante la registrazione, l’orologio mostra un timer in tempo reale, i pulsanti **Metti in pausa** e **Ferma** e un indicatore di attività sul quadrante. Puoi registrare fino a 2 ore. **Metti in pausa** spegne il microfono e ferma il timer. **Riprendi** continua la stessa registrazione.

L’audio viene inviato al telefono in clip di 30 secondi. La tua Machine lo trascrive come per [l’inserimento vocale](voice-input.md), lo associa alla riunione di calendario che si sovrappone alla registrazione (solo se ce n’è una sola) e crea note della riunione e attività di follow-up. Se non c’è nessuna riunione sovrapposta, le note vengono salvate come personali.

Quando le note sono pronte, sul telefono e sull’orologio compare **Note pronte**. Un’attività chiamata **Note dalla registrazione delle 14:02** (o **Note da** seguito dal nome della riunione) contiene il riepilogo completo, mentre **Leggere le note** le apre. Un’attività successiva di cui nessun altro si è occupato spetta a te.

L’audio viene eliminato dall’orologio e dal telefono non appena la tua Machine conferma di aver ricevuto ogni clip. Non viene inviato a terze parti, al di fuori del provider IA configurato per la tua Machine.

## Ascoltare tutto il giorno

È un esperimento, disattivato finché non lo attivi tu con `"wear_listen_all_day": true` nella tua Machine `config.json`. Non è disponibile altrove. A quel punto, sulla schermata principale dell’orologio compare **Ascolta tutto il giorno**.

Durante l’ascolto, **In ascolto tutto il giorno** è la prima voce nella schermata principale, con un punto rosso, e sul quadrante compare l’icona di attività in corso. Un tocco mette in pausa e spegne il microfono. **Interrompi ascolto** lo termina.

L’orologio conserva solo le voci: suoni con il tono di una persona che parla, un tono che varia come quello di una voce. Ogni segmento di conversazione, che termina dopo un minuto di silenzio o dopo 10 minuti, viene inviato alla tua Machine. Se un segmento avviene durante una riunione in calendario, viene aggiunto alle note della riunione.

Gli altri segmenti vengono conservati in modo discreto come conversazioni: quelli a pochi minuti di distanza o meno vengono uniti in un’unica conversazione, con una trascrizione e un insieme di note. Alimentano la ricerca, il tuo Graph e la memoria come le altre fonti, ma non creano un’attività «Note dalla registrazione». Solo un vero follow-up diventa un’attività, per esempio qualcosa che hai promesso o che qualcuno ti ha chiesto di fare, con la conversazione come fonte.

Il silenzio, i rumori come fruscii, passi o traffico, un ronzio costante come quello di un ventilatore o di un frigorifero e i suoni brevi non lasciano mai l’orologio. Lo stesso vale per i segmenti in cui si sente pochissimo la voce. L’audio di ogni segmento viene eliminato dall’orologio e dal telefono non appena la tua Machine lo riceve.

Dopo l’aggiornamento di un’app, il riavvio dell’orologio o l’interruzione dell’ascolto da parte dell’orologio per liberare memoria, Android non consente a un’app di riattivare il microfono autonomamente. In questi casi, sul quadrante e nelle notifiche compare **Ascolto interrotto dopo un aggiornamento** (o dopo un riavvio). Basta un tocco per riattivare l’ascolto. Se l’hai messo in pausa o interrotto tu, resta così e non compare alcun messaggio.

Tenere il microfono aperto consuma batteria. Perciò, quando c’è silenzio, l’orologio ascolta solo a intervalli: mezzo secondo ogni 2,5 secondi, con il microfono spento nel frattempo. Appena rileva un possibile segnale vocale, il microfono resta acceso fino alla fine del segmento di conversazione. Di solito si perde circa il primo secondo di una conversazione, a volte qualche secondo. I commenti brevi non venivano comunque conservati.

Il microfono si spegne anche automaticamente quando l’orologio non è al polso, in modalità riposo o in modalità teatro. Sulla schermata principale compare **Fuori dal polso: microfono spento** oppure **Modalità riposo: microfono spento**. Quando rimetti l’orologio al polso, l’ascolto riprende automaticamente. Non tutti gli orologi informano le app quando vengono tolti.

Per ridurre i costi di invio, l’orologio comprime l’audio a circa un decimo della dimensione originale (con l’app aggiornata sul telefono) e lo invia in blocchi ogni pochi minuti, invece che ogni 30 secondi. Quando l’orologio è in carica, lo invia subito. Perciò le note arrivano con qualche minuto di ritardo.

Sotto **Interrompi ascolto**, dopo 15 minuti l’orologio mostra il consumo orario, poi il livello della batteria all’inizio dell’ascolto e quello attuale. Il tempo sul caricabatterie non viene conteggiato: il calcolo riparte da zero quando togli l’orologio dalla carica. Dopo aver interrotto l’ascolto, l’ultimo dato resta visibile. Avvisa chi ti sta intorno quando l’ascolto è attivo.

## Quando il telefono non è vicino

Se il telefono non è nelle vicinanze, sull’orologio compare **Telefono non connesso**. **Parla** dal vivo richiede il telefono e non si avvia finché non si riconnette. Le azioni come **Aggiungi un’attività**, **Segna come fatta**, **Posticipa** e le clip delle riunioni registrate restano in coda in modo privato sull’orologio e vengono inviate automaticamente quando il telefono si riconnette. Se non riescono a raggiungere la tua Machine, restano in coda e riprovano.

Una registrazione in attesa di invio non viene mai eliminata automaticamente. **Registra riunione** la mostra con le opzioni **Invia ora** e **Scarta**.

Tutto ciò che è in attesa appartiene alla Machine a cui era connesso il telefono quando l’hai creato. Se ora il telefono è connesso a un’altra Machine, l’orologio lo elimina e te lo comunica, invece di inviarlo lì.
