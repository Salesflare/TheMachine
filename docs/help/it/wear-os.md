---
title: App per Wear OS
area: getting-started
summary: Aggiungi attività con la voce, ricevi risposte immediate, parla con The Machine, registra note delle riunioni e ascolta tutto il giorno (un esperimento) dal tuo orologio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 0d3f6cbaac4b34d6
---
L’app complementare per Wear OS è inclusa in [The Machine per Android](mobile-app.md) su Google Play (Wear OS 4 e versioni successive). Usa l’accesso già effettuato sul tuo telefono Android associato, senza bisogno di associare o accedere separatamente dall’orologio.

L’orologio non conserva mai l’indirizzo della tua Machine, i cookie o le credenziali. Ogni richiesta passa dall’orologio all’app del telefono tramite Wearable Data Layer di Google, poi il telefono comunica con la tua Machine.

## Configurazione

1. Installa The Machine sul tuo telefono Android da Google Play e accedi.
2. Apri Google Play sull’orologio Wear OS e installa The Machine da App sul tuo telefono.
3. Le attività arrivano da sole dal telefono, senza dover aprire l’app. Finché non ne arriva una, sull’orologio compare **Aggiornamento…**.
4. Facoltativo: aggiungi il riquadro **Aggiungi un’attività**, il riquadro **Parla**, il riquadro **Attività** e la complicazione **Attività** al quadrante.

## Aggiungi un’attività con la voce

**Aggiungi un’attività** è il primo pulsante nella schermata principale dell’orologio e ha un riquadro dedicato. Premilo e dì cosa c’è da fare: l’orologio inizia subito ad ascoltare e, quando smetti di parlare, la tua Machine la aggiunge come attività, proprio come fa **Nuova attività** nell’app. **Aggiunta** mostra il titolo. Per alcuni minuti, **Annulla** la rimuove come se non fosse mai stata aggiunta. Per scrivere invece, premi **Tastiera**. La prima volta, l’orologio chiede l’autorizzazione a usare il microfono.

Se il telefono non è nelle vicinanze, l’attività resta sull’orologio e viene inviata alla tua Machine quando il telefono torna disponibile.

## Risposte immediate

Imposta The Machine come app assistente digitale dell’orologio, tieni premuto il pulsante e fai una domanda. Alcune domande comuni ricevono risposta in circa un secondo, usando le attività e le riunioni già presenti sull’orologio, senza chiamare l’IA:

- «Cosa c’è nella mia lista?»: quante attività ci sono in **Per te** e le prime tre.
- «Qual è la prossima?»: la prima attività in **Per te**.
- «C’è qualcosa di urgente?»: le attività in scadenza oggi o in ritardo.
- «Quand’è la prossima riunione?»: la prossima riunione nelle 24 ore successive e a che ora.
- «Aggiungi … alla mia lista» o «Ricordami di …»: aggiunge un’attività, come fa **Aggiungi un’attività**.

L’orologio riconosce queste domande nella propria lingua. Tocca un’attività nella risposta per aprirla oppure **Parla** per continuare. Qualsiasi altra domanda avvia subito **Parla**, così puoi ripeterla lì. Se fai le stesse domande con **Aggiungi un’attività**, ricevi una risposta invece di creare un’attività.

## Parla dal vivo al polso

Tocca **Parla** nella schermata principale o nel riquadro **Parla**, oppure chiedi qualcos’altro all’assistente che si apre tenendo premuto il pulsante, per avviare la conversazione completa nella barra laterale. Scorre **Per te** un’attività alla volta, legge e modifica bozze, posticipa le attività, le segna come fatte, ne aggiunge di nuove, cerca persone, progetti, riunioni e promesse, ricorda le conversazioni precedenti e supporta «fallo» e «segnala un bug». Vedi [Parla dal vivo](talk-live.md#on-your-watch).

Se un’altra app apre The Machine, la conversazione aspetta che tu tocchi **Parla**.

Apri un’attività sull’orologio e tocca **Parla** per parlarne da sola (fino a 10 minuti; la conversazione nella barra laterale dura fino a 30 minuti e mostra un conto alla rovescia nell’ultimo minuto).

L’audio usa il microfono e l’altoparlante dell’orologio oppure, se presenti, gli auricolari Bluetooth collegati. Passa in streaming attraverso il telefono Android associato. Puoi interrompere parlando. Il microfono dell’orologio è attivo solo durante **Dal vivo** e quando l’audio non è disattivato; l’audio non viene mai salvato. Un’attività in corso mantiene attiva la conversazione anche a schermo spento. Per terminarla, saluta.

Se il collegamento al telefono si interrompe per un momento, sull’orologio compare **Riconnessione…** e la stessa conversazione riprende. Se la conversazione è già aperta sul computer, l’orologio propone **Termina e inizia qui**.

L’invio vocale segue le stesse regole della tua Machine: l’intera bozza viene letta ad alta voce (destinatari, Cc, Ccn, oggetto, file e testo), l’invio avviene solo dopo un sì chiaro, **Annulla** mostra il conto alla rovescia sullo schermo dell’orologio e tramite la voce, e le bozze troppo lunghe aspettano che tu usi lo schermo del telefono o del computer.

L’orologio non mostra le bozze e non le segna come lette. Puoi leggere le bozze dal telefono o dal computer.

## Attività al polso

Aggiungi la complicazione **Attività** al quadrante per vedere quante attività ci sono in **Per te**: il numero è lo stesso che vedi in **Per te** nell’app. Toccala per aprire l’app sull’orologio. Il riquadro **Attività** mostra i titoli delle prime 3 attività, mentre l’app sull’orologio elenca tutte le attività di **Per te** nell’ordine usato dall’app. Le richieste della tua Fleet e le attività oltre le prime 100 restano sul telefono; in fondo alla lista ne viene indicato il numero.

Tocca un’attività per leggerne il titolo, il riepilogo in una riga e la scadenza («Scade domani», «Scade giovedì»), poi tocca **Parla**, **Segna come fatto** o **Posticipa**. Sull’orologio non c’è un pulsante per inviare direttamente: l’invio avviene solo tramite la lettura e la conferma di Parla, oppure dal telefono o dal computer.

Per risparmiare batteria, l’orologio non controlla mai la presenza di aggiornamenti a intervalli regolari. Il telefono invia le attività aggiornate quando la tua Machine invia un aggiornamento, dopo un’azione e ogni 15 minuti se l’orologio è associato, anche quando l’app del telefono è chiusa. Se apri l’app, il riquadro o la complicazione e le attività risalgono a più di 15 minuti prima, l’orologio chiede al telefono di aggiornarle.

## Registra le note di una riunione

Tocca **Registra riunione** sull’orologio (o nel riquadro **Parla**). Sullo schermo compare un promemoria per avvisare le persone presenti che la registrazione è attiva. La registrazione inizia solo quando premi **Avvia registrazione**.

Durante la registrazione, l’orologio mostra un timer dal vivo, i pulsanti **Metti in pausa** e **Ferma** e un indicatore di attività in corso sul quadrante. La registrazione può durare fino a 2 ore. **Metti in pausa** spegne il microfono e ferma il timer. **Riprendi** continua la stessa registrazione.

L’audio viene inviato al telefono in clip di 30 secondi. La tua Machine lo trascrive come descritto in [Inserimento vocale](voice-input.md), lo associa alla riunione di calendario con cui si sovrappone (solo se ce n’è una sola) e crea note della riunione e attività di follow-up. Se non c’è nessuna riunione sovrapposta, le note vengono salvate come tue.

Quando le note sono pronte, il telefono e l’orologio mostrano **Note pronte** e viene creata un’attività **Note dalla registrazione delle 14:02** (o **Note da** seguito dal nome della riunione), con il riepilogo completo. Tocca **Leggere le note** per aprirle. Un passaggio successivo che nessun altro ha preso in carico diventa un’attività per te.

L’audio viene eliminato dall’orologio e dal telefono non appena la tua Machine conferma di aver ricevuto ogni clip. Nulla viene inviato a terze parti, al di fuori del provider IA configurato per la tua Machine.

## Ascolta tutto il giorno

È un esperimento, disattivato a meno che non lo attivi tu con `"wear_listen_all_day": true` nelle impostazioni della tua Machine `config.json`. Non è disponibile altrove. Una volta attivato, nella schermata principale dell’orologio compare **Ascolta tutto il giorno**.

Mentre ascolta, **Ascolto tutto il giorno** è la prima voce nella schermata principale, con un punto rosso, e sul quadrante compare l’icona di attività in corso. Un tocco mette in pausa l’ascolto e spegne il microfono. **Interrompi ascolto** lo termina.

L’orologio conserva solo le voci: suoni con un tono simile a quello di chi parla e che varia come la voce. Ogni segmento di parlato, che termina dopo un minuto di silenzio o dopo 10 minuti, viene inviato alla tua Machine. Se avviene durante una riunione di calendario, il segmento viene aggiunto alle note della riunione.

Il resto viene conservato in modo discreto come conversazioni: i segmenti distanti pochi minuti o meno vengono uniti in una sola conversazione, con un’unica trascrizione e un’unica serie di note. Alimentano la ricerca, il tuo Graph e la memoria come le altre fonti, ma non creano un’attività «Note dalla registrazione». Solo un vero follow-up diventa un’attività, per esempio una cosa che hai promesso o che qualcuno ti ha chiesto, con la conversazione come fonte.

Il silenzio, i rumori come fruscii, passi o traffico, un ronzio costante come quello di un ventilatore o di un frigorifero e i suoni brevi non lasciano mai l’orologio. Lo stesso vale per i segmenti con pochissima voce e per la musica con poche pause, come molta musica pop. Le conversazioni che arrivano dalla TV o che avvengono con musica di sottofondo a basso volume vengono conservate; quelle sopra una musica quasi altrettanto forte potrebbero non esserlo. L’audio di ogni segmento viene eliminato dall’orologio e dal telefono non appena la tua Machine lo riceve.

Dopo l’aggiornamento dell’app, il riavvio dell’orologio o l’arresto dell’app da parte dell’orologio per liberare memoria, Android non consente all’app di riattivare il microfono da sola. Sul quadrante e nelle notifiche compare **Ascolto interrotto dopo un aggiornamento** (o dopo un riavvio). Basta un tocco per riprendere l’ascolto. Se l’hai messo in pausa o l’hai interrotto, resta così e non compare alcun messaggio.

Tenere il microfono aperto consuma batteria, quindi quando c’è silenzio l’orologio ascolta solo per brevi intervalli: mezzo secondo ogni 5 secondi, con il microfono spento e l’orologio inattivo nel frattempo. Appena rileva qualcosa che potrebbe essere una voce, il microfono resta acceso fino alla fine del segmento di parlato. Di solito si perdono i primi 2 o 3 secondi di conversazione, a volte fino a circa 5. In ogni caso, i commenti brevi non venivano conservati.

Il microfono si spegne anche da solo quando togli l’orologio dal polso o attivi la modalità Riposo o Teatro. Nella schermata principale compare **Fuori dal polso: microfono spento** o **Modalità Riposo: microfono spento**. Quando rimetti l’orologio al polso, l’ascolto riprende da solo. Non tutti gli orologi avvisano le app quando li togli.

Per ridurre il consumo di dati, l’orologio comprime l’audio a circa un decimo delle dimensioni originali (se l’app del telefono è aggiornata) e lo invia a blocchi ogni pochi minuti, invece che ogni 30 secondi, oppure subito mentre è in carica. Per questo le note arrivano qualche minuto dopo.

Un secondo esperimento, `"listen_richer_notes": true`, arricchisce le note. Un segmento viene associato solo a una riunione a cui parteciperai, mai a una che hai rifiutato, a quella di un collega in un calendario condiviso a cui non partecipi o a un blocco di concentrazione. Se per quella riunione esiste già una trascrizione, da Google Meet, Zoom o un’altra app per riunioni, le note vengono create usando quella trascrizione, al termine della riunione.

Sotto **Interrompi ascolto**, dopo 15 minuti l’orologio mostra il consumo orario e poi il livello della batteria all’inizio dell’ascolto e quello attuale. Il tempo passato sul caricabatterie non viene conteggiato: il calcolo riparte da zero quando togli l’orologio dalla carica. Dopo aver interrotto l’ascolto, l’ultimo valore resta visibile. Avvisa le persone intorno a te quando l’ascolto è attivo.

## Quando il telefono non è vicino

Se il telefono non è nelle vicinanze, sull’orologio compare **Telefono non connesso**. **Parla** dal vivo richiede il telefono e non si avvia finché non si riconnette. Le azioni come **Aggiungi un’attività**, **Segna come fatto**, **Posticipa** e le clip delle riunioni registrate restano in coda sull’orologio, senza essere condivise, e vengono inviate automaticamente quando il telefono si riconnette. Se la tua Machine non è raggiungibile, restano in coda e l’orologio riprova.

Una registrazione in attesa di essere inviata non viene mai eliminata automaticamente. In **Registra riunione** puoi selezionarla e scegliere **Invia ora** o **Scarta**.

Tutto ciò che è in attesa appartiene alla Machine a cui eri connesso dal telefono quando l’hai creato. Se nel frattempo hai effettuato l’accesso dal telefono a un’altra Machine, l’orologio lo elimina e ti avvisa, invece di inviarlo a quella Machine.
