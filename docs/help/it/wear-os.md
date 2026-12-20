---
title: App per smartwatch Wear OS
area: getting-started
summary: Aggiungi attività con la voce, ricevi risposte immediate, parla con The Machine, registra note delle riunioni e ascolta tutto il giorno (è una funzione sperimentale) dal tuo smartwatch Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: bba8e55fd4e6ab49
---
L’app complementare per Wear OS è inclusa in [The Machine per Android](mobile-app.md) su Google Play (Wear OS 4 e versioni successive). Usa l’accesso già attivo sul tuo telefono Android associato, senza bisogno di associare o accedere separatamente dallo smartwatch.

Lo smartwatch non memorizza mai l’indirizzo della tua Machine, i cookie o le credenziali. Ogni richiesta passa dallo smartwatch all’app sul telefono tramite il livello dati Wearable di Google, poi il telefono comunica con la tua Machine.

## Configurazione

1. Installa The Machine sul tuo telefono Android da Google Play e accedi.
2. Apri Google Play sul tuo smartwatch Wear OS e installa The Machine dalla sezione App sul telefono.
3. Le tue attività arrivano automaticamente dal telefono, senza dover aprire l’app. Finché non ne arriva nessuna, sullo smartwatch compare **Aggiornamento…**.
4. Facoltativo: aggiungi il riquadro **Aggiungi un’attività**, il riquadro **Parla**, il riquadro **Attività** e la complicazione **Attività** al quadrante.

## Aggiungi un’attività con la voce

**Aggiungi un’attività** è il primo pulsante nella schermata principale dello smartwatch e ha un riquadro dedicato. Premilo e di’ cosa c’è da fare: lo smartwatch ascolta subito e, quando smetti di parlare, la tua Machine lo aggiunge come attività, proprio come fa **Nuova attività** nell’app. **Aggiunta** mostra il titolo. Per alcuni minuti, **Annulla** la rimuove come se non fosse mai stata aggiunta. Per scrivere, premi **Tastiera**. La prima volta, lo smartwatch chiede il permesso di usare il microfono.

Se il telefono non è nelle vicinanze, l’attività resta sullo smartwatch e viene inviata alla tua Machine quando il telefono torna disponibile.

## Risposte immediate

Imposta The Machine come assistente digitale dello smartwatch, tieni premuto il pulsante e fai una domanda. Alcune domande comuni ricevono risposta in circa un secondo, usando le attività e le riunioni già presenti sullo smartwatch, senza una chiamata all’IA:

- «Cosa c’è nella mia lista?»: quante attività ci sono in **Per te** e le prime tre.
- «Qual è la prossima?»: la prima attività in **Per te**.
- «C’è qualcosa di urgente?»: le attività in scadenza oggi o in ritardo.
- «Qual è la mia prossima riunione?»: la prossima riunione nelle 24 ore successive e a che ora.
- «Aggiungi … alla mia lista» o «Ricordami di …»: aggiunge un’attività, proprio come **Aggiungi un’attività**.

Lo smartwatch riconosce queste domande nella propria lingua. Tocca un’attività nella risposta per aprirla, oppure tocca **Parla** per continuare. Qualsiasi altra domanda avvia subito **Parla**, quindi ripetila lì. Se fai le stesse domande usando **Aggiungi un’attività**, ricevi una risposta invece di aggiungere un’attività.

## Parla in tempo reale dal polso

Tocca **Parla** nella schermata principale o nel riquadro **Parla**, oppure fai un’altra domanda all’assistente tenendo premuto il pulsante, per avviare la conversazione completa nella barra laterale. Scorre **Per te** un’attività alla volta, legge e modifica le bozze, posticipa le attività, le segna come fatte, aggiunge attività, cerca persone, progetti, riunioni e promesse, ricorda le conversazioni precedenti e supporta «fallo» e «segnala un bug». Scopri di più in [Parla dal vivo](talk-live.md#on-your-watch).

Quando un’altra app apre The Machine, la conversazione resta in attesa finché non tocchi **Parla**.

Apri un’attività qualsiasi sullo smartwatch e tocca **Parla** per parlare solo di quell’attività (fino a 10 minuti; la conversazione nella barra laterale dura fino a 30 minuti e mostra un conto alla rovescia nell’ultimo minuto).

L’audio usa il microfono e l’altoparlante dello smartwatch oppure, se presenti, gli auricolari Bluetooth connessi. Viene trasmesso tramite il telefono Android associato. Parla per interrompere. Il microfono dello smartwatch è attivo solo quando **Dal vivo** è attivo e l’audio non è disattivato. Le registrazioni audio non vengono mai salvate. Un’attività in corso mantiene attiva la conversazione a schermo spento. Per terminarla, saluta.

Se la connessione al telefono si interrompe per un momento, sullo smartwatch compare **Riconnessione…** e la stessa conversazione riprende. Se **Parla** è già aperto sul computer, lo smartwatch propone **Termina e avvia qui**.

L’invio vocale segue le stesse regole della tua Machine: l’intera bozza viene letta ad alta voce (destinatari, Cc, Ccn, oggetto, file e testo), l’invio avviene solo dopo un sì chiaro e **Annulla** mostra un conto alla rovescia sullo schermo dello smartwatch e a voce. Le bozze troppo lunghe restano in attesa finché non usi il telefono o il computer.

Lo smartwatch non mostra le bozze e non le segna come lette. Puoi leggerle sul telefono o sul computer.

## Attività al polso

Aggiungi la complicazione **Attività** al quadrante per vedere quante attività ci sono in **Per te**: il numero è lo stesso che mostra **Per te** nell’app. Tocca la complicazione per aprire l’app sullo smartwatch. Il riquadro **Attività** mostra i titoli delle prime 3 attività, mentre l’app sullo smartwatch mostra tutte quelle in **Per te**, nello stesso ordine dell’app. Le richieste della tua Fleet e le attività oltre le prime 100 restano sul telefono; in fondo alla lista viene indicato quante sono.

Tocca un’attività per leggerne il titolo, il riepilogo in una riga e la scadenza («Scade domani», «Scade gio»). Poi tocca **Parla**, **Segna come fatto** o **Posticipa**. Sullo smartwatch non c’è un pulsante **Invia** diretto: l’invio avviene solo tramite lettura e conferma con Parla, oppure dal telefono o dal computer.

Per risparmiare batteria, lo smartwatch non controlla mai gli aggiornamenti a intervalli fissi. Il telefono invia le attività aggiornate quando la tua Machine manda un aggiornamento, dopo un’azione e ogni 15 minuti se uno smartwatch è associato, anche quando l’app sul telefono è chiusa. Se apri l’app, il riquadro o la complicazione e le attività risalgono a più di 15 minuti prima, viene chiesto al telefono di inviarne di aggiornate.

## Registra le note di una riunione

Tocca **Registra riunione** sullo smartwatch o nel riquadro **Parla**. Sullo schermo compare un promemoria che ti invita ad avvisare le persone presenti che la registrazione è attiva. La registrazione inizia solo quando premi **Avvia registrazione**.

Durante la registrazione, lo smartwatch mostra un timer in tempo reale, i pulsanti **Metti in pausa** e **Ferma** e un indicatore di attività in corso sul quadrante. Puoi registrare fino a 2 ore. **Metti in pausa** spegne il microfono e ferma il timer. **Riprendi** continua la stessa registrazione.

L’audio viene trasmesso al telefono in clip di 30 secondi. La tua Machine lo trascrive come fa con l’[input vocale](voice-input.md), lo associa alla riunione di calendario che si sovrappone alla registrazione, solo se ce n’è una sola, e scrive le note della riunione e le attività da svolgere. Se non c’è nessuna riunione sovrapposta, le note vengono salvate come tue.

Quando le note sono pronte, sul telefono e sullo smartwatch compare **Note pronte**. Un’attività chiamata **Note dalla registrazione delle 14:02** (o **Note da** seguito dal nome della riunione) contiene il riepilogo completo. Tocca **Leggere le note** per aprirle. Se c’è un’attività da svolgere che nessun’altra persona ha preso in carico, viene assegnata a te.

L’audio viene eliminato dallo smartwatch e dal telefono appena la tua Machine conferma di aver ricevuto ogni clip. Nulla viene inviato a terzi, al di fuori del provider IA configurato per la tua Machine.

## Ascolta tutto il giorno

È una funzione sperimentale, disattivata a meno che tu non la attivi con `"wear_listen_all_day": true` nelle impostazioni della tua Machine `config.json`. Non è disponibile in altri punti. Quando è attiva, nella schermata principale dello smartwatch compare **Ascolta tutto il giorno**.

Mentre l’ascolto è attivo, **Ascolto tutto il giorno** compare in cima alla schermata principale, con un punto rosso, e sul quadrante compare l’icona di attività in corso. Tocca una volta per mettere in pausa e spegnere il microfono. **Interrompi ascolto** termina l’ascolto.

Lo smartwatch conserva solo la voce: suoni con il tono di una persona che parla e con variazioni di tono simili a quelle della voce. Ogni segmento di parlato, che termina dopo un minuto di silenzio o al raggiungimento di 10 minuti, viene inviato alla tua Machine. Se avviene durante una riunione di calendario, il segmento viene aggiunto alle note di quella riunione.

Gli altri segmenti vengono conservati in forma discreta come conversazioni: quelli distanti pochi minuti o meno vengono uniti in un’unica conversazione, con una sola trascrizione e un unico insieme di note. Alimentano la ricerca, il tuo Graph e la memoria, come le altre fonti, ma non creano un’attività «Note dalla tua registrazione». Solo un vero impegno successivo diventa un’attività, per esempio qualcosa che hai promesso o che qualcuno ti ha chiesto, con la conversazione come fonte.

Il silenzio, i rumori come fruscii, passi o traffico, un ronzio costante come quello di un ventilatore o di un frigorifero e i suoni brevi non lasciano mai lo smartwatch. Lo stesso vale per un segmento con poca voce o per la musica con poche pause, come molta musica pop. Le conversazioni provenienti da una TV o accompagnate da musica di sottofondo a basso volume vengono conservate; quelle con musica quasi altrettanto forte potrebbero non esserlo. L’audio di ogni segmento viene eliminato dallo smartwatch e dal telefono non appena la tua Machine lo riceve.

Dopo un aggiornamento dell’app, il riavvio dello smartwatch o un’interruzione per liberare memoria, Android non consente all’app di riattivare il microfono da sola. Sul quadrante e nelle notifiche compare **Ascolto interrotto dopo un aggiornamento** (o dopo un riavvio). Tocca una volta per riavviare l’ascolto. Se lo hai messo in pausa o interrotto tu, resta così e non compare alcun messaggio.

Tenere il microfono aperto consuma batteria, quindi nei momenti di silenzio lo smartwatch campiona l’audio: ascolta per mezzo secondo ogni 5 secondi, con il microfono spento e lo smartwatch in modalità sospensione nel frattempo. Non appena rileva qualcosa che potrebbe essere una voce, il microfono resta acceso fino alla fine del segmento di parlato. Perciò di solito non vengono rilevati i primi 2 o 3 secondi di una conversazione, a volte fino a circa 5 secondi. In ogni caso, le frasi brevi non venivano mai conservate.

Il microfono si spegne automaticamente anche quando lo smartwatch non è al polso, è in modalità riposo o in modalità teatro. In questi casi, nella schermata principale compare **Fuori dal polso: microfono spento** o **Modalità riposo: microfono spento**. L’ascolto riprende automaticamente quando rimetti lo smartwatch al polso. Non tutti gli smartwatch segnalano alle app quando vengono tolti.

Per ridurre i dati inviati, con un’app aggiornata sul telefono lo smartwatch comprime l’audio a circa un decimo delle dimensioni iniziali e lo invia in blocchi ogni pochi minuti, invece che ogni 30 secondi, oppure subito quando è in carica. Perciò le note arrivano qualche minuto dopo.

Sotto **Interrompi ascolto**, dopo 15 minuti lo smartwatch mostra il consumo della batteria all’ora, poi il livello della batteria all’inizio dell’ascolto e quello attuale. Il tempo sul caricabatterie non viene conteggiato: il conteggio riparte quando togli lo smartwatch dalla carica. Dopo aver interrotto l’ascolto, viene mantenuta l’ultima lettura. Avvisa le persone intorno a te quando l’ascolto è attivo.

## Quando il telefono non è disponibile

Se il telefono non è nelle vicinanze, sullo smartwatch compare **Telefono non connesso**. **Parla** in tempo reale richiede il telefono e non si avvia finché non viene ristabilita la connessione. Le azioni come **Aggiungi un’attività**, **Segna come fatto**, **Posticipa** e le clip delle riunioni registrate restano in coda sullo smartwatch e vengono inviate automaticamente quando il telefono si riconnette. Se non è possibile raggiungere la tua Machine, restano in coda e riprovano.

Una registrazione in attesa di invio non viene mai eliminata automaticamente. In **Registra riunione** la trovi con le opzioni **Invia ora** e **Scarta**.

Tutto quello che è in attesa appartiene alla Machine a cui era connesso il telefono quando l’hai creato. Se ora il telefono è connesso a un’altra Machine, lo smartwatch elimina gli elementi in attesa e te lo comunica, invece di inviarli a quella Machine.
