---
title: App per Wear OS
area: getting-started
summary: Aggiungi attività a voce, ricevi risposte immediate, parla con The Machine, registra note delle riunioni e ascolta tutto il giorno (in via sperimentale) dal tuo orologio Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 492895e17cb5d218
---
L’app companion per Wear OS è inclusa in [The Machine per Android](mobile-app.md) su Google Play (Wear OS 4 e versioni successive). Usa l’accesso già configurato sul telefono Android associato: non serve associare l’orologio né accedere di nuovo da lì.

L’orologio non conserva mai l’indirizzo della tua Machine, i cookie o le credenziali. Ogni richiesta passa dall’orologio all’app sul telefono tramite il livello dati indossabili di Google. Poi è il telefono a comunicare con la tua Machine.

## Configurazione

1. Installa The Machine sul telefono Android da Google Play e accedi.
2. Apri Google Play sull’orologio Wear OS e installa The Machine da App sul telefono.
3. Le tue attività arrivano automaticamente dal telefono, senza aprire l’app sul telefono. Finché non ne arriva nessuna, sull’orologio compare **Aggiornamento…**.
4. Facoltativo: aggiungi il riquadro **Aggiungi un’attività**, il riquadro **Parla**, il riquadro **Attività** e la complicazione **Attività** al quadrante dell’orologio.

## Aggiungere un’attività a voce

**Aggiungi un’attività** è il primo pulsante nella schermata principale dell’orologio e ha un riquadro dedicato. Premilo e dì cosa c’è da fare: l’orologio ascolta subito e, quando smetti di parlare, la tua Machine lo aggiunge come attività, proprio come fa **Nuova attività** nell’app. **Aggiunta** mostra il titolo. Per alcuni minuti, **Annulla** la rimuove come se non fosse mai stata aggiunta. Per scrivere, premi **Tastiera**. La prima volta, l’orologio chiede di usare il microfono.

Se il telefono non è nelle vicinanze, l’attività resta sull’orologio e arriva alla tua Machine quando il telefono torna vicino.

## Risposte immediate

Imposta The Machine come assistente digitale dell’orologio da aprire con una pressione prolungata, poi tieni premuto e fai una domanda. Alcune domande comuni ricevono risposta in circa un secondo, usando le attività e le riunioni già presenti sull’orologio, senza chiamare l’IA:

- «Cosa c’è nella mia lista?»: quante attività ci sono in **Per te** e le prime tre.
- «Qual è la prossima?»: la prima attività in **Per te**.
- «C’è qualcosa di urgente?»: le attività in scadenza oggi o in ritardo.
- «Qual è la mia prossima riunione?»: la prossima riunione nelle 24 ore successive e a che ora.
- «Aggiungi … alla mia lista» o «Ricordami di …»: aggiunge un’attività, proprio come **Aggiungi un’attività**.

L’orologio riconosce queste domande nella propria lingua. Tocca un’attività nella risposta per aprirla, oppure **Parla** per continuare. Qualsiasi altra domanda avvia subito **Parla**: ripetila lì. Se fai le stesse domande con **Aggiungi un’attività**, ricevi una risposta invece di creare un’attività.

## Parla in tempo reale dal polso

Tocca **Parla** nella schermata principale o nel riquadro **Parla**, oppure fai un’altra domanda all’assistente con una pressione prolungata, per avviare la modalità Parla completa nella barra laterale. Ti guida una alla volta tra le attività in **Per te**, legge e modifica le bozze, posticipa le attività, le segna come fatte, ne aggiunge di nuove, cerca persone, progetti, riunioni e promesse, ricorda le conversazioni precedenti e supporta «fallo» e «segnala un bug». Scopri di più in [Parla dal vivo](talk-live.md#on-your-watch).

Quando un’altra app apre The Machine, Parla aspetta che tocchi **Parla**.

Apri un’attività sull’orologio e tocca **Parla** per parlare solo di quell’attività (fino a 10 minuti; la modalità Parla nella barra laterale dura fino a 30 minuti e mostra un conto alla rovescia nell’ultimo minuto).

L’audio usa il microfono e l’altoparlante dell’orologio oppure, se presenti, gli auricolari Bluetooth collegati. L’audio passa dal telefono Android associato. Puoi interrompere parlando. Il microfono dell’orologio è attivo solo quando è attiva la modalità **Dal vivo** e non è silenziato; l’audio non viene mai salvato. Un’attività in corso mantiene Parla attivo a schermo spento. Se saluti, la conversazione termina.

Se il collegamento al telefono si interrompe per qualche istante, sull’orologio compare **Riconnessione…** e la stessa conversazione riprende. Se Parla è già aperto sul computer, l’orologio propone **Termina e avvia qui**.

L’invio a voce segue le stesse regole della tua Machine: la bozza completa viene letta ad alta voce (destinatari, Cc, Ccn, oggetto, file e testo); l’invio avviene solo dopo un sì chiaro. **Annulla** mostra il conto alla rovescia sullo schermo dell’orologio e a voce. Le bozze troppo lunghe aspettano che tu usi lo schermo del telefono o del computer.

L’orologio non mostra le bozze e non le segna come lette. Puoi leggerle dal telefono o dal computer.

## Attività dal polso

Aggiungi la complicazione **Attività** al quadrante dell’orologio per vedere quante attività ci sono in **Per te**: è lo stesso numero mostrato in **Per te** nell’app. Toccala per aprire l’app sull’orologio. Il riquadro **Attività** mostra i primi 3 titoli; nell’app dell’orologio, **Per te** mostra l’elenco completo, nello stesso ordine dell’app. Le richieste della tua Fleet e le attività oltre le prime 100 restano sul telefono; alla fine dell’elenco è indicato quante sono.

Tocca un’attività per leggerne il titolo, il riepilogo di una riga e la scadenza («Scade domani», «Scade giovedì»). Poi tocca **Parla**, **Segna come fatto** o **Posticipa**. Sull’orologio non c’è un pulsante Invia diretto: per inviare, usa la lettura e la conferma di Parla oppure il telefono o il computer.

Per risparmiare batteria, l’orologio non controlla mai gli aggiornamenti a intervalli regolari. Il telefono invia le attività aggiornate quando la tua Machine manda un aggiornamento, dopo un’azione e ogni 15 minuti se l’orologio è associato, anche con l’app del telefono chiusa. Se apri l’app, il riquadro o la complicazione dell’orologio e le attività risalgono a più di 15 minuti prima, l’orologio chiede al telefono di aggiornarle.

## Registrare note di una riunione

Tocca **Registra riunione** sull’orologio (o nel riquadro **Parla**). Sullo schermo compare un promemoria per avvisare le persone presenti che la registrazione è attiva. La registrazione inizia solo quando premi **Avvia registrazione**.

Durante la registrazione, l’orologio mostra un timer in tempo reale, i pulsanti **Metti in pausa** e **Ferma** e un indicatore di attività sul quadrante. Puoi registrare fino a 2 ore. **Metti in pausa** spegne il microfono e ferma il timer. **Riprendi** continua la stessa registrazione.

Se la batteria dell’orologio si scarica, l’orologio si riavvia o si aggiorna durante la registrazione, le note vengono create da quanto registrato fino a quel momento (fino all’ultimo mezzo minuto), non appena l’orologio si riaccende e si trova vicino al telefono. Apri The Machine sull’orologio per inviare subito la registrazione.

L’audio viene inviato al telefono in clip da 30 secondi. La tua Machine lo trascrive come fa con [l’input vocale](voice-input.md), lo associa alla riunione di calendario con cui si sovrappone e crea note della riunione e attività di follow-up. Se ci sono più riunioni sovrapposte, viene scelta prima quella con altre persone, poi quella a cui partecipi da solo. Tra queste, viene scelta prima una riunione con un link Zoom, Meet o Teams. Se non c’è una riunione chiaramente corrispondente, le note vengono salvate come tue.

Quando le note sono pronte, sul telefono e sull’orologio compare **Note pronte**. Un’attività chiamata **Note dalla registrazione delle 14:02** (o **Note da** seguito dal nome della riunione) contiene il riepilogo completo. Tocca **Leggere le note** per aprirle. Se nessun altro si è occupato di un passaggio successivo, viene assegnato a te.

L’audio viene eliminato dall’orologio e dal telefono appena la tua Machine conferma di aver ricevuto ogni clip. Non viene inviato a terzi, al di fuori del provider di IA configurato per la tua Machine.

## Ascoltare tutto il giorno

È una funzione sperimentale, disattivata finché non la attivi tu con `"wear_listen_all_day": true` nelle `config.json` della tua Machine. Non è disponibile altrove. Quando la attivi, nella schermata principale dell’orologio compare **Ascolta tutto il giorno**.

Mentre l’orologio ascolta, **Ascolto tutto il giorno** è la prima voce nella schermata principale, con un punto rosso, e sul quadrante compare l’icona che indica che è attivo. Tocca una volta per mettere in pausa e spegnere il microfono. **Interrompi ascolto** lo disattiva.

L’orologio conserva solo la voce: i suoni con l’intonazione di una persona che parla, che varia come quella della voce. Ogni segmento di parlato, che termina dopo un minuto di silenzio o al raggiungimento di 10 minuti, viene inviato alla tua Machine. Se il segmento cade durante una riunione di calendario, viene aggiunto alle note della riunione.

Gli altri segmenti vengono conservati in modo discreto come conversazioni: quelli separati da pochi minuti o meno vengono uniti in un’unica conversazione, con una trascrizione e un insieme di note. Vengono usati per la ricerca, il tuo Graph e la memoria, proprio come le altre tue fonti, ma non creano un’attività «Note dalla tua registrazione». Solo un vero passaggio successivo diventa un’attività, per esempio una promessa fatta da te o una richiesta rivolta a te, con la conversazione come fonte.

Il silenzio, i rumori come fruscii, passi o traffico, i ronzii continui come quelli di un ventilatore o di un frigorifero e i suoni brevi non lasciano mai l’orologio. Lo stesso vale per i segmenti in cui c’è poca voce e per la musica con poche pause, come molta musica pop. Le conversazioni in TV o con musica di sottofondo a basso volume vengono conservate; quelle con musica quasi altrettanto alta potrebbero non esserlo. L’audio di ogni segmento viene eliminato dall’orologio e dal telefono non appena la tua Machine lo riceve.

Dopo un aggiornamento dell’app, il riavvio dell’orologio o un’interruzione per liberare memoria, Android non permette a un’app di riattivare il microfono da sola. In questi casi, sul quadrante e nelle notifiche compare **Ascolto interrotto dopo un aggiornamento** (o dopo un riavvio). Tocca una volta per riprendere l’ascolto. Se lo hai messo in pausa o interrotto, resta così e non viene mostrato alcun avviso.

Tenere il microfono acceso consuma batteria. Perciò, durante il silenzio, l’orologio ascolta solo a intervalli: mezzo secondo ogni 5 secondi, con il microfono spento e l’orologio in pausa nel frattempo. Non appena rileva qualcosa che potrebbe essere una voce, il microfono resta acceso fino alla fine del segmento. Di solito, quindi, i primi 2 o 3 secondi di una conversazione non vengono acquisiti, a volte fino a circa 5 secondi. I commenti brevi, in ogni caso, non sarebbero stati conservati.

Il microfono si spegne automaticamente anche quando l’orologio non è al polso, è in modalità Riposo o in modalità Teatro. In questi casi, nella schermata principale compare **Fuori dal polso: microfono spento** o **Modalità Riposo: microfono spento**. L’ascolto riprende automaticamente quando rimetti l’orologio al polso. Non tutti gli orologi comunicano alle app quando vengono tolti.

Per ridurre i costi di invio, l’orologio comprime l’audio a circa un decimo delle dimensioni originali (se l’app sul telefono è aggiornata) e lo invia in blocchi ogni pochi minuti, anziché ogni 30 secondi, oppure subito quando è in carica. Per questo le note arrivano qualche minuto dopo.

Un secondo esperimento, `"listen_richer_notes": true`, arricchisce le note. Un segmento viene associato solo a una riunione a cui parteciperai: mai a una riunione rifiutata, a quella di un collega su un calendario condiviso a cui non partecipi o a un blocco di concentrazione. Se la riunione ha una sua trascrizione, da Google Meet, Zoom o un’altra app per riunioni, le note vengono create da quella trascrizione una volta terminata la riunione.

Se attivi questa funzione, una conversazione che non avviene durante una riunione riceve un titolo breve che descrive l’argomento, al posto di «Conversazione».

Un terzo esperimento, `"listen_voice_labels": true`, indica chi ha detto cosa. La tua Machine distingue da sola le persone che parlano: i tuoi interventi sono indicati come «Tu», gli altri come «Voce 2», «Voce 3» e così via. Nelle note, ogni promessa viene attribuita a chi l’ha fatta. Se gli invitati alla riunione o un nome pronunciato ad alta voce aiutano a identificare una persona, nelle note viene usato quel nome.

La tua Machine impara a riconoscere la tua voce solo dal tuo input vocale: usalo prima per circa un minuto in totale. Ciò che ha imparato resta sulla tua Machine. In **Impostazioni**, **Generale**, **La tua voce**, **Elimina** puoi cancellarlo. Le voci delle altre persone vengono conservate solo durante l’elaborazione di un segmento e non vengono mai salvate. Per questa funzione, l’audio non lascia la tua Machine. Le etichette possono essere sbagliate, soprattutto per gli interventi brevi.

Sotto **Interrompi ascolto**, dopo 15 minuti l’orologio mostra il consumo orario, poi il livello della batteria all’inizio dell’ascolto e quello attuale. Il tempo sul caricabatterie non viene conteggiato: il calcolo riparte quando togli l’orologio dal caricabatterie. Dopo aver interrotto l’ascolto, l’ultimo dato resta visibile. Avvisa chi ti sta intorno quando la funzione è attiva.

## Quando il telefono non è vicino

Se il telefono non è nelle vicinanze, sull’orologio compare **Telefono non connesso**. Per usare **Parla** in tempo reale serve il telefono, quindi la funzione non si avvia finché non si ricollega. Le azioni come **Aggiungi un’attività**, **Segna come fatto**, **Posticipa** e le clip delle riunioni registrate restano in coda sull’orologio, in privato, e vengono inviate automaticamente quando il telefono si ricollega. Se non è possibile raggiungere la tua Machine, restano in coda e l’invio viene ritentato.

Una registrazione in attesa di invio non viene mai eliminata automaticamente. In **Registra riunione** compare con le opzioni **Invia ora** e **Scarta**.

Tutto ciò che è in attesa appartiene alla Machine a cui era collegato il telefono quando l’hai creato. Se ora il telefono è collegato a un’altra Machine, l’orologio elimina gli elementi in coda e te lo segnala, invece di inviarli a quella Machine.
