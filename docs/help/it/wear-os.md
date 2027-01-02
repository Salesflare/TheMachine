---
title: App per smartwatch Wear OS
area: getting-started
summary: Aggiungi attività con la voce, ricevi risposte immediate, parla con The Machine, registra note delle riunioni e ascolta tutto il giorno (in via sperimentale) dal tuo smartwatch Wear OS.
covers: wear-os
code: machine/app/wear.py, machine/voice/voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 8ba59dca74f71ed5
---
L’app complementare per Wear OS è inclusa in [The Machine per Android](mobile-app.md) su Google Play (Wear OS 4 e versioni successive). Usa l’accesso già attivo sul tuo telefono Android associato, senza bisogno di un’associazione o di un accesso separati sullo smartwatch.

Lo smartwatch non conserva mai l’indirizzo della tua Machine, i cookie o le credenziali. Ogni richiesta passa dallo smartwatch all’app sul telefono tramite il Wearable Data Layer di Google, poi il telefono comunica con la tua Machine.

## Configurazione

1. Installa The Machine sul tuo telefono Android da Google Play e accedi.
2. Apri Google Play sullo smartwatch Wear OS e installa The Machine dalla sezione App sul telefono.
3. Le tue attività arrivano automaticamente dal telefono, senza bisogno di aprire l’app. Finché non ne arriva nessuna, sullo smartwatch compare **Aggiornamento…**.
4. Facoltativo: aggiungi il riquadro **Aggiungi un’attività**, il riquadro **Parla**, il riquadro **Attività**, la complicazione **Attività** sul quadrante e il riquadro **The Machine** (la piccola Machine, qui sotto).

## Aggiungere un’attività con la voce

**Aggiungi un’attività** è il primo pulsante nella schermata principale dello smartwatch e ha un riquadro dedicato. Premilo e di’ cosa c’è da fare: lo smartwatch ascolta subito e, quando smetti di parlare, la tua Machine la aggiunge come attività, proprio come fa **Nuova attività** nell’app. **Aggiunta** mostra il titolo. Per alcuni minuti puoi premere **Annulla** per rimuoverla, come se non l’avessi mai aggiunta. Per scrivere invece, premi **Tastiera**. La prima volta, lo smartwatch chiede l’autorizzazione per il microfono.

Se il telefono non è vicino, lo smartwatch conserva l’attività e la invia alla tua Machine quando il telefono torna disponibile.

## Risposte immediate

Imposta The Machine come app assistente digitale da avviare con una pressione prolungata sullo smartwatch, tieni premuto e fai una domanda. Alcune domande comuni ricevono risposta in circa un secondo, usando le attività e le riunioni già presenti sullo smartwatch, senza chiamare l’IA:

- «Cosa c’è nella mia lista?»: quante attività ci sono in **Per te** e le prime tre.
- «Qual è la prossima?»: la prima attività in **Per te**.
- «C’è qualcosa di urgente?»: le attività in scadenza oggi o scadute.
- «Qual è la mia prossima riunione?»: la prossima riunione nelle 24 ore successive e a che ora.
- «Aggiungi … alla mia lista» o «Ricordami di …»: aggiunge un’attività, proprio come **Aggiungi un’attività**.

Lo smartwatch riconosce queste domande nella propria lingua. Tocca un’attività nella risposta per aprirla oppure premi **Parla** per continuare. Qualsiasi altra domanda avvia subito **Parla**, quindi ripetila lì. Se pronunci le stesse domande con **Aggiungi un’attività**, ricevi una risposta invece di creare un’attività.

## Parla dal vivo dal polso

Tocca **Parla** nella schermata principale o nel riquadro **Parla**, oppure fai un’altra domanda all’assistente avviato con una pressione prolungata, per avviare la stessa conversazione vocale di [Chat](main-chat.md#talk-with-it).

Le ultime righe di Chat compaiono sopra la conversazione, con uno stile più discreto. Ci sono anche quelle che hai scritto nell’app, su Slack o Telegram: gira la corona per leggerle. Vengono lette quando avvii Parla, quindi i messaggi che arrivano altrove durante una conversazione vocale compaiono la volta successiva. Quando termini Parla, il testo resta visibile finché non chiudi la schermata. Una conversazione vocale su una sola attività si avvia senza queste righe.

Esamina una per una le attività in **Per te**, legge e modifica le bozze, posticipa le attività, le segna come fatte, aggiunge attività, cerca persone, progetti, riunioni e promesse, ricorda le conversazioni precedenti e supporta i comandi «fallo» e «segnala un bug». Scopri di più in [Parla dal vivo](talk-live.md#on-your-watch).

Se un’altra app apre The Machine, la conversazione attende che tu tocchi **Parla**.

Apri un’attività sullo smartwatch e tocca **Parla** per parlare solo di quell’attività (fino a 10 minuti; la conversazione vocale su tutto dura fino a 30 minuti, con un conto alla rovescia nell’ultimo minuto).

L’audio usa il microfono e l’altoparlante dello smartwatch oppure, se sono connessi, gli auricolari Bluetooth. Lo streaming passa dal telefono Android associato. Puoi interrompere la conversazione parlando. Il microfono dello smartwatch è attivo solo quando **Dal vivo** è attivo e l’audio non è disattivato. L’audio non viene mai salvato. Un’attività in corso mantiene attiva la conversazione a schermo spento; per terminarla, basta salutare.

Il robot indica a chi tocca: ascolta mentre parli, parla quando risponde la tua Machine e legge mentre cerca qualcosa.

Se il collegamento al telefono si interrompe per un momento o il servizio vocale termina la chiamata, sullo smartwatch compare **Riconnessione…** e riprende la stessa conversazione vocale. Se al termine della chiamata c’era una bozza in attesa della tua conferma, si apre sullo smartwatch con il pulsante **Invia**. Se Parla è già aperto sul computer, sullo smartwatch compare **Chiudilo e inizia qui**.

L’invio tramite voce segue le stesse regole della tua Machine: la bozza viene letta per intero (destinatari, Cc, Ccn, oggetto, file e testo), per inviarla serve un sì chiaro, **Annulla** avvia un conto alla rovescia sullo schermo dello smartwatch e tramite voce, mentre le bozze troppo lunghe attendono sul telefono o sul computer.

Lo smartwatch non mostra le bozze e non le segna come lette. Puoi leggerle dal telefono o dal computer.

## Attività al polso

Aggiungi la complicazione **Attività** al quadrante per vedere quante attività ci sono in **Per te**: il numero è lo stesso mostrato in **Per te** nell’app. Toccalo per aprire l’app sullo smartwatch. Il riquadro **Attività** mostra i primi 3 titoli, mentre l’app sullo smartwatch elenca tutte le attività in **Per te** nell’ordine dell’app. Le richieste della tua Fleet e le attività oltre le prime 100 restano sul telefono; in fondo alla lista viene indicato quante sono.

Tocca un’attività per leggerne il titolo, il riepilogo di una riga e la scadenza («In scadenza domani», «In scadenza gio»), poi tocca **Parla**, **Segna come fatto** o **Posticipa**. Sullo smartwatch non c’è un pulsante Invia: l’invio avviene solo dopo la lettura e la conferma in Parla, oppure dal telefono o dal computer.

Per risparmiare batteria, lo smartwatch non controlla mai gli aggiornamenti a intervalli regolari. Il telefono invia nuove attività quando la tua Machine manda un aggiornamento, dopo un’azione e ogni 15 minuti se uno smartwatch è associato, anche quando l’app sul telefono è chiusa. Se apri l’app, il riquadro o la complicazione e le attività risalgono a più di 15 minuti prima, lo smartwatch chiede al telefono di aggiornarle.

## La piccola Machine

Aggiungi il riquadro **The Machine** per vedere il robot della tua Machine al polso. Il suo volto a LED mostra come vanno le cose: è tranquillo con il conteggio di ciò che richiede la tua attenzione, ogni tanto pensa mentre lavora a un’attività **Fallo**, è felice quando tutto è fatto e dorme se sul telefono non hai effettuato l’accesso o se il telefono non ha ancora risposto. Toccalo per aprire l’app sullo smartwatch.

Se si addormenta perché il telefono non ha risposto, riprova automaticamente e si sveglia quando il telefono risponde. Non serve aprire l’app.

Sugli altri quadranti, la nostra complicazione è **Attività**: mostra il numero di cose che richiedono la tua attenzione e funziona su qualsiasi quadrante.

### Il quadrante The Machine

Su Wear OS 6, l’app per smartwatch include un quadrante. Compare nell’elenco dei quadranti quando installi l’app, ma il quadrante che usi non cambia finché non lo scegli. Per usarlo, premi **Usa il quadrante The Machine** in fondo all’app sullo smartwatch, oppure tieni premuto il quadrante e scegli **The Machine**. Wear OS chiede una volta se l’app può cambiare il quadrante; se hai risposto di no, selezionalo dall’elenco.

Il pulsante compare solo se non hai ancora scelto questo quadrante.

Il quadrante mostra ora e data, la piccola Machine al centro con un indicatore di ciò che richiede la tua attenzione e il livello della batteria in basso. The Machine fa parte del quadrante, non è una complicazione sostituibile. Toccala per aprire l’app sullo smartwatch. Si rallegra quando tutto è fatto, poi si riposa per risparmiare batteria.

Quando qualcosa richiede la tua attenzione, la Machine assume una posa alla volta e si muove un po’ quando guardi lo smartwatch: saluta, legge, si stiracchia, prende un caffè o ascolta musica. Ogni tre minuti assume una posa diversa. In tarda serata sbadiglia e mantiene le pose più tranquille; nel fine settimana passa una farfalla.

Quando la tua Machine lavora a un’attività **Fallo**, ogni tanto la vedi all’opera: scrive, ragiona o legge il giornale. Il conteggio rimane visibile. Smette quando il lavoro è finito o dopo 10 minuti, se l’esecuzione dura più a lungo.

Puoi scegliere cosa mostrare nei due cerchi ai lati: inizialmente indicano il meteo (o i passi, se non ci sono dati meteo) e la frequenza cardiaca. Tieni premuto il quadrante e premi **Personalizza** per cambiarli. Tocca un cerchio per aprire la relativa app; quello della frequenza cardiaca apre l’app dedicata sullo smartwatch.

Subito dopo l’avvio dello smartwatch, il cerchio a destra mostra la frequenza cardiaca oppure «--» finché non è disponibile, mentre lo smartwatch carica l’opzione che hai scelto. Se hai scelto **Vuoto**, la frequenza cardiaca ricompare al riavvio dello smartwatch.

Sullo schermo sempre attivo, il quadrante diventa grigio e più scuro: niente luce, colori o movimento. La piccola Machine mantiene la posa e l’umore che aveva: tranquilla con il suo conteggio, felice o addormentata. Ora, batteria, cerchi e conteggio delle attività continuano ad aggiornarsi.

## Registrare note di riunione

Tocca **Registra riunione** sullo smartwatch o nel riquadro **Parla**. Sullo schermo compare un promemoria per avvisare le persone presenti che la registrazione è attiva. La registrazione inizia solo quando premi **Avvia registrazione**.

Durante la registrazione, lo smartwatch mostra un timer in tempo reale, i pulsanti **Metti in pausa** e **Ferma** e un indicatore di attività sul quadrante. Puoi registrare fino a 2 ore. **Metti in pausa** spegne il microfono e ferma il timer. **Riprendi** continua la stessa registrazione.

Lo smartwatch ha esaurito la batteria, si è riavviato o aggiornato durante la registrazione? Le note includono ciò che è stato registrato fino a quel momento, fino all’ultimo mezzo minuto, una volta che lo smartwatch si riaccende e si trova vicino al telefono. Apri The Machine sullo smartwatch per inviarle subito.

L’audio viene trasmesso al telefono in segmenti di 30 secondi. La tua Machine lo trascrive come per [l’input vocale](voice-input.md), lo associa alla riunione di calendario con cui coincide e crea note della riunione e attività di follow-up. Se ci sono più riunioni in contemporanea, quella con altre persone viene prima di quella a cui partecipi da solo, e quella con un link Zoom, Meet o Teams prima di una senza. Se non c’è una riunione chiaramente identificabile, le note vengono salvate come tue.

Quando le note sono pronte, il telefono e lo smartwatch mostrano **Note pronte**. Un’attività intitolata **Note dalla registrazione delle 14:02** (oppure **Note da** seguito dal nome della riunione) contiene il riepilogo completo; **Leggere le note** lo apre. Se nessun altro si è fatto carico di un passaggio successivo, viene assegnato a te. Se raggiungi il limite di utilizzo dell’IA, le note arrivano entro 3 giorni, non appena il limite si azzera.

L’audio viene eliminato dallo smartwatch e dal telefono non appena la tua Machine conferma di aver ricevuto ogni segmento. Non viene inviato a terzi, al di fuori del provider IA configurato per la tua Machine.

## Ascoltare tutto il giorno

È una funzione sperimentale, disattivata finché non la attivi tu con `"wear_listen_all_day": true` nel file `config.json` della tua Machine. Non è disponibile altrove. A quel punto, nella schermata principale dello smartwatch compare **Ascolta tutto il giorno**.

Mentre ascolta, **In ascolto tutto il giorno** è la prima voce nella schermata principale, con un punto rosso; sul quadrante compare l’icona di attività. Un tocco mette in pausa e spegne il microfono. **Interrompi ascolto** termina l’ascolto.

Lo smartwatch conserva solo la voce: suoni con il tono di una persona che parla, un tono che varia come quello di una voce. Ogni segmento di parlato, che termina dopo un minuto di silenzio o al raggiungimento dei 10 minuti, viene inviato alla tua Machine. Se il segmento si verifica durante una riunione di calendario, viene aggiunto alle note della riunione.

Gli altri segmenti vengono conservati in modo discreto come conversazioni: quelli separati da pochi minuti o meno vengono uniti in un’unica conversazione, con una sola trascrizione e un solo insieme di note. Contribuiscono alla ricerca, al tuo Graph e alla memoria come le altre fonti, ma non creano un’attività «Note dalla registrazione». Solo un vero passaggio successivo diventa un’attività, per esempio una promessa fatta o una richiesta ricevuta, con la conversazione come fonte.

Ogni conversazione compare anche come una riga sottile nel [Calendario](calendar.md#conversations-outside-a-meeting), dove puoi aprirla o eliminarla. Chiedi a [Chat](main-chat.md) «Di cosa ho parlato ieri sera?» e ne farà un riepilogo.

Il silenzio, i rumori come fruscii, passi o traffico, un ronzio continuo come quello di un ventilatore o di un frigorifero e i suoni brevi non lasciano mai lo smartwatch. Lo stesso vale per i segmenti con poca voce e per la musica con poche pause, come molti brani pop. Le voci dalla TV o con musica di sottofondo a basso volume vengono conservate; quelle con musica quasi altrettanto forte potrebbero non esserlo. Ogni segmento audio viene eliminato dallo smartwatch e dal telefono non appena la tua Machine lo riceve.

Dopo un aggiornamento dell’app o un riavvio dello smartwatch, oppure se lo smartwatch interrompe l’app per risparmiare memoria, Android non permette all’app di riattivare il microfono da sola. Sul quadrante e nelle notifiche compare **Ascolto interrotto dopo un aggiornamento** (o dopo un riavvio). Tocca una volta per riprendere l’ascolto. Se l’hai messo in pausa o interrotto, rimane così e non compare alcun messaggio.

Tenere il microfono aperto consuma batteria, quindi nei momenti di silenzio lo smartwatch ascolta solo per brevi intervalli: mezzo secondo ogni 5 secondi, con il microfono spento e lo smartwatch in standby negli intervalli. Non appena rileva un possibile segnale vocale, il microfono resta acceso fino alla fine del segmento di parlato. Di solito i primi 2 o 3 secondi di una conversazione non vengono registrati, talvolta fino a circa 5 secondi. I commenti brevi, in ogni caso, non venivano conservati.

Il microfono si spegne automaticamente anche quando lo smartwatch non è al polso, in modalità riposo o in modalità teatro. La schermata principale mostra **Fuori dal polso: microfono spento** o **Modalità riposo: microfono spento**. Quando rimetti lo smartwatch al polso, l’ascolto riprende automaticamente. Non tutti gli smartwatch comunicano alle app quando vengono tolti.

Perché l’invio consumi meno, lo smartwatch comprime l’audio fino a circa un decimo delle dimensioni, se l’app sul telefono è aggiornata, e lo invia in blocchi ogni pochi minuti invece che ogni 30 secondi. Se lo smartwatch è in carica, l’invio avviene subito. Perciò le note arrivano qualche minuto dopo.

Un secondo esperimento, `"listen_richer_notes": true`, arricchisce le note. Un segmento viene associato solo a una riunione a cui parteciperai: mai a una riunione che hai rifiutato, a quella di un collega su un calendario condiviso a cui non partecipi o a un blocco di concentrazione. Se la riunione ha una propria trascrizione da Google Meet, Zoom o un’altra app per riunioni, le note vengono create usando quella trascrizione, al termine della riunione.

Se attivi questa opzione, una conversazione fuori da una riunione riceve un titolo breve che ne descrive l’argomento, al posto di «Conversazione».

Un terzo esperimento, `"listen_voice_labels": true`, indica chi ha detto cosa. La tua Machine distingue autonomamente le persone che parlano: i tuoi interventi vengono indicati come «Tu», gli altri come «Interlocutore 2», «Interlocutore 3» e così via. Nelle note, ogni promessa viene attribuita a chi l’ha fatta. Se gli invitati alla riunione o un nome pronunciato permettono di identificare chiaramente una persona, nelle note viene usato il suo nome.

La tua Machine impara a riconoscere la tua voce solo dal tuo input vocale: prima usalo per circa un minuto in totale. Ciò che impara rimane sulla tua Machine; per cancellarlo, vai in **Impostazioni**, **Generale**, **La tua voce**, **Elimina**. Le altre voci vengono conservate solo durante l’elaborazione di un segmento, mai salvate; per farlo, l’audio non lascia la tua Machine. Le etichette possono essere imprecise, soprattutto per i commenti brevi.

Sotto **Interrompi ascolto**, dopo 15 minuti lo smartwatch mostra il consumo della batteria per ora, poi il livello della batteria all’inizio dell’ascolto e quello attuale. Il tempo trascorso in carica non conta: il conteggio riparte quando togli lo smartwatch dalla carica. Dopo aver interrotto l’ascolto, rimane visibile l’ultima lettura. Avvisa chi ti sta intorno quando l’ascolto è attivo.

## Quando il telefono non è vicino

Se il telefono non è vicino, sullo smartwatch compare **Telefono non connesso**. Per usare **Parla** dal vivo serve il telefono, quindi la conversazione non inizia finché non si ristabilisce la connessione. Le azioni come **Aggiungi un’attività**, **Segna come fatto**, **Posticipa** e i segmenti registrati delle riunioni restano in coda sullo smartwatch e vengono inviati automaticamente quando il telefono si riconnette. Se non è possibile raggiungere la tua Machine, rimangono in coda e riprovano.

Una registrazione in attesa di essere inviata non viene mai eliminata automaticamente. In **Registra riunione** la trovi con le opzioni **Invia ora** e **Scarta**.

Tutto ciò che è in attesa appartiene alla Machine a cui era collegato il telefono quando l’hai creato. Se ora il telefono è collegato a un’altra Machine, lo smartwatch lo elimina e te lo comunica, invece di inviarlo all’altra Machine.
