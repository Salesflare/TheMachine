---
title: App per Wear OS
area: getting-started
summary: Aggiungi attività con la voce, ricevi risposte immediate, parla con The Machine, registra le note delle riunioni e ascolta tutto il giorno (una funzione sperimentale) dal tuo orologio Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 8d6665e21140dd3c
---
L’app complementare per Wear OS è inclusa in [The Machine per Android](mobile-app.md) su Google Play (Wear OS 4 e versioni successive). Usa l’accesso già configurato sul telefono Android associato, senza bisogno di associare l’orologio o accedere di nuovo.

L’orologio non conserva mai l’indirizzo della tua Machine, i cookie o le credenziali. Ogni richiesta passa dall’orologio all’app sul telefono tramite Wearable Data Layer di Google, poi il telefono comunica con la tua Machine.

## Configurazione

1. Installa The Machine sul tuo telefono Android da Google Play e accedi.
2. Apri Google Play sul tuo orologio Wear OS e installa The Machine dalla sezione App sul telefono.
3. Le tue attività arrivano automaticamente dal telefono, senza bisogno di aprire l’app. Prima che ne arrivi una, sull’orologio compare **Aggiornamento…**.
4. Facoltativo: aggiungi il riquadro **Aggiungi un’attività**, il riquadro **Parla**, il riquadro **Attività**, la complicazione **Attività** sul quadrante e il riquadro **The Machine** (la piccola Machine, più avanti).

## Aggiungere un’attività con la voce

**Aggiungi un’attività** è il primo pulsante nella schermata principale dell’orologio e ha un riquadro dedicato. Premilo e di’ cosa c’è da fare: l’orologio inizia subito ad ascoltare e, quando smetti di parlare, la tua Machine aggiunge un’attività, come fa **Nuova attività** nell’app. **Aggiunta** mostra il titolo. Per alcuni minuti, **Annulla** la rimuove come se non fosse mai stata aggiunta. Per scrivere, premi **Tastiera**. Al primo utilizzo, l’orologio chiede l’autorizzazione per il microfono.

Se il telefono non è nelle vicinanze, l’attività resta sull’orologio e viene inviata alla tua Machine quando il telefono torna disponibile.

## Risposte immediate

Imposta The Machine come app di assistenza digitale da attivare con una pressione prolungata sull’orologio, poi tieni premuto e fai una domanda. Alcune domande comuni ricevono risposta in circa un secondo, usando le attività e le riunioni già presenti sull’orologio, senza una chiamata all’IA:

- «Cosa c’è nella mia lista?»: quante attività ci sono in **Per te** e le prime tre.
- «Qual è la prossima?»: la prima attività in **Per te**.
- «C’è qualcosa di urgente?»: le attività in scadenza oggi o scadute.
- «Qual è la mia prossima riunione?»: la prossima riunione nelle 24 ore successive e a che ora.
- «Aggiungi … alla mia lista» o «Ricordami di …»: aggiunge un’attività, come fa **Aggiungi un’attività**.

L’orologio riconosce queste domande nella propria lingua. Tocca un’attività nella risposta per aprirla, oppure tocca **Parla** per continuare. Qualsiasi altra domanda avvia subito **Parla**: ripetila lì. Se fai le stesse domande con **Aggiungi un’attività**, ricevi una risposta invece di creare un’attività.

## Parla dal vivo dal polso

Tocca **Parla** nella schermata principale o nel riquadro **Parla**, oppure fai un’altra domanda all’assistente con una pressione prolungata, per avviare la conversazione completa nella barra laterale. Scorre le attività in **Per te** una per una, legge e modifica le bozze, le posticipa, le segna come fatte, aggiunge attività, cerca persone, progetti, riunioni e promesse, ricorda le conversazioni precedenti e supporta «fallo» e «segnala un bug». Scopri di più in [Conversazione dal vivo](talk-live.md#on-your-watch).

Quando un’altra app apre The Machine, la conversazione aspetta che tocchi **Parla**.

Apri un’attività sull’orologio e tocca **Parla** per parlarne soltanto (fino a 10 minuti; la conversazione nella barra laterale dura fino a 30 minuti, con un conto alla rovescia nell’ultimo minuto).

L’audio usa il microfono e l’altoparlante dell’orologio oppure, se presenti, gli auricolari Bluetooth collegati; viene trasmesso tramite il telefono Android associato. Puoi interrompere la conversazione parlando. Il microfono dell’orologio è attivo solo quando **Dal vivo** è attivo e l’audio non è disattivato. L’audio non viene mai salvato. Un’attività in corso mantiene la conversazione attiva anche a schermo spento. Per terminarla, saluta.

Se il collegamento al telefono si interrompe per un momento, sull’orologio compare **Riconnessione…** e la stessa conversazione riprende. Se hai già aperto Parla sul computer, l’orologio propone **Chiudilo e inizia qui**.

L’invio vocale segue le stesse regole della tua Machine: la bozza completa viene letta ad alta voce (destinatari, Cc, Ccn, oggetto, file e testo), per inviarla serve un sì chiaro, **Annulla** mostra il conto alla rovescia sullo schermo dell’orologio e a voce, mentre le bozze troppo lunghe aspettano che tu usi il telefono o il computer.

L’orologio non mostra le bozze né le segna come lette. Puoi leggerle dal telefono o dal computer.

## Attività al polso

Aggiungi la complicazione **Attività** al quadrante per vedere quante attività ci sono in **Per te**: il numero è lo stesso che appare in **Per te** nell’app. Tocca la complicazione per aprire l’app sull’orologio. Il riquadro **Attività** mostra i primi 3 titoli e l’app sull’orologio elenca tutte le attività in **Per te**, nell’ordine dell’app. Le richieste della tua Fleet e le attività oltre le prime 100 restano sul telefono; alla fine della lista trovi il numero totale.

Tocca un’attività per leggerne il titolo, il riepilogo di una riga e la scadenza («Scade domani», «Scade giovedì»), poi tocca **Parla**, **Segna come fatto** o **Posticipa**. Sull’orologio non c’è un pulsante per inviare direttamente: puoi inviare solo tramite la lettura e la conferma in Parla, oppure dal telefono o dal computer.

Per risparmiare batteria, l’orologio non cerca mai aggiornamenti a intervalli regolari. Il telefono invia le attività aggiornate quando la tua Machine manda un aggiornamento, dopo un’azione e ogni 15 minuti se c’è un orologio associato, anche quando l’app sul telefono è chiusa. Se apri l’app, il riquadro o la complicazione quando le attività hanno più di 15 minuti, l’orologio chiede al telefono di aggiornarle.

## La piccola Machine

Aggiungi il riquadro **The Machine** per vedere il robot della tua Machine al polso. Il suo viso a LED mostra come va: tranquillo con il conteggio di ciò che richiede la tua attenzione, ogni tanto intento a ragionare mentre lavora a un **Fallo**, felice quando è tutto fatto e addormentato se hai effettuato la disconnessione sul telefono o se non ha ancora ricevuto risposta. Toccalo per aprire l’app sull’orologio.

Se si addormenta perché il telefono non ha risposto, riprova da solo e si risveglia quando il telefono risponde. Non serve aprire l’app.

Sugli altri quadranti, la nostra complicazione si chiama **Attività**: mostra il conteggio di ciò che richiede la tua attenzione e funziona con qualsiasi quadrante.

### Il quadrante The Machine

Su Wear OS 6, l’app per l’orologio include il proprio quadrante. Compare nell’elenco dei quadranti quando installi l’app, ma il quadrante attuale non cambia finché non lo scegli. Per usarlo, premi **Usa il quadrante The Machine** in fondo all’app per l’orologio, oppure tocca e tieni premuto il quadrante e scegli **The Machine**. Wear OS chiede una volta se l’app può cambiare il quadrante. Se hai risposto di no, scegli il quadrante dall’elenco.

Il pulsante compare solo se non hai ancora scelto il quadrante.

Il quadrante mostra l’ora e la data, la piccola Machine al centro con un badge per ciò che richiede la tua attenzione e il livello della batteria in basso. La Machine fa parte del quadrante e non è una complicazione sostituibile. Toccalo per aprire l’app sull’orologio. Quando è tutto fatto, festeggia, poi si riposa per risparmiare batteria.

Quando qualcosa richiede la tua attenzione, la Machine si muove quando guardi l’orologio: saluta, legge, si stiracchia o fa giochi di prestigio. Quando torni a guardare, riprende da dove si era fermata. Al mattino prende un caffè, a tarda sera sbadiglia e nel fine settimana ascolta musica o annaffia una pianta.

Quando la tua Machine lavora a un **Fallo**, ogni tanto la vedrai al lavoro: digita, ragiona o legge il giornale. Il conteggio resta visibile. Smette quando ha finito oppure dopo 10 minuti, se ci mette più tempo.

Puoi scegliere cosa mostrare nei due anelli ai lati: all’inizio mostrano il meteo (o i passi se non è disponibile) e la frequenza cardiaca. Tocca e tieni premuto il quadrante, poi premi **Personalizza** per cambiarli. Tocca un anello per aprire la relativa app; l’anello della frequenza cardiaca apre l’app dedicata dell’orologio.

Quando lo schermo sempre attivo è in uso, il quadrante diventa grigio e scuro: niente luce, colori o movimento. La piccola Machine mantiene il suo stato: tranquilla con il conteggio, festante o addormentata. L’ora, la batteria, gli anelli e il conteggio delle attività continuano ad aggiornarsi.

## Registrare le note di una riunione

Tocca **Registra riunione** sull’orologio o nel riquadro **Parla**. Sullo schermo compare un promemoria per avvisare le persone presenti che la registrazione è attiva. La registrazione inizia solo quando premi **Avvia registrazione**.

Durante la registrazione, l’orologio mostra un timer in tempo reale, i pulsanti **Metti in pausa** e **Ferma** e un indicatore di attività sul quadrante. Puoi registrare fino a 2 ore. **Metti in pausa** disattiva il microfono e ferma il timer. **Riprendi** continua la stessa registrazione.

La batteria dell’orologio si è esaurita, si è riavviato o aggiornato durante la registrazione? Le note includono ciò che è stato registrato fino a quel momento, fino agli ultimi 30 secondi, non appena l’orologio si riaccende ed è vicino al telefono. Apri The Machine sull’orologio per inviarle subito.

L’audio viene trasmesso al telefono in clip di 30 secondi. La tua Machine lo trascrive come descritto in [Input vocale](voice-input.md), lo associa alla riunione di calendario che si sovrappone alla registrazione e crea le note della riunione e le attività successive. Se più riunioni si sovrappongono, viene data precedenza a una riunione con altre persone rispetto a una da solo, e a una con un link Zoom, Meet o Teams rispetto a una senza link. Se non c’è una riunione chiaramente identificabile, le note vengono salvate come personali.

Quando le note sono pronte, il telefono e l’orologio mostrano **Note pronte**. Un’attività chiamata **Note dalla registrazione delle 14:02** (oppure **Note da** seguito dal nome della riunione) contiene il riepilogo completo. Tocca **Leggere le note** per aprirle. Un’attività successiva di cui nessun altro si è occupato viene assegnata a te.

L’audio viene eliminato dall’orologio e dal telefono non appena la tua Machine conferma di aver ricevuto ogni clip. Non viene inviato a terzi, ad eccezione del provider IA configurato per la tua Machine.

## Ascoltare tutto il giorno

È una funzione sperimentale, disattivata a meno che non la attivi tu con `"wear_listen_all_day": true` nelle `config.json` della tua Machine. Non è disponibile altrove. Quando la attivi, nella schermata principale dell’orologio compare **Ascolta tutto il giorno**.

Mentre ascolta, **In ascolto tutto il giorno** è la prima voce nella schermata principale, con un punto rosso, e sul quadrante compare l’icona di attività. Un tocco mette in pausa e disattiva il microfono. **Interrompi l’ascolto** termina l’ascolto.

L’orologio conserva solo la voce: suoni con il tono di una persona che parla, un tono che varia come quello di una voce. Ogni conversazione, che termina dopo un minuto di silenzio o dopo 10 minuti, viene inviata alla tua Machine. Se avviene durante una riunione di calendario, viene aggiunta alle note della riunione.

Il resto viene conservato in modo discreto come conversazioni: le parti separate da pochi minuti o meno vengono raggruppate in un’unica conversazione, con una trascrizione e un insieme di note. Vengono incluse nella ricerca, nel tuo Graph e nella memoria, come le altre fonti, ma non creano un’attività «Note dalla tua registrazione». Solo un vero promemoria successivo diventa un’attività, per esempio qualcosa che hai promesso o che ti è stato chiesto, con la conversazione come fonte.

Il silenzio, i rumori come fruscii, passi o traffico, un ronzio costante come quello di un ventilatore o di un frigorifero e i suoni brevi non lasciano mai l’orologio. Lo stesso vale per le parti con poca voce e per la musica con poche pause, come molta musica pop. Le conversazioni in TV o con musica di sottofondo a basso volume vengono conservate; quelle con musica quasi altrettanto forte potrebbero non esserlo. L’audio di ogni parte viene eliminato dall’orologio e dal telefono non appena la tua Machine lo riceve.

Dopo un aggiornamento dell’app, il riavvio dell’orologio o un’interruzione per liberare memoria, Android non consente a un’app di riattivare il microfono da sola. In questi casi, sul quadrante e nelle notifiche compare **Ascolto interrotto dopo un aggiornamento** (oppure dopo un riavvio). Basta un tocco per riprendere l’ascolto. Se l’hai messo in pausa o interrotto, resta così e non compare alcun avviso.

Tenere il microfono aperto consuma batteria. Per questo, quando è silenzioso, l’orologio campiona l’audio: ascolta per mezzo secondo ogni 5 secondi, con il microfono spento e l’orologio in sospensione nel frattempo. Non appena sente qualcosa che potrebbe essere una voce, il microfono resta acceso fino alla fine della conversazione. Di solito i primi 2 o 3 secondi di una conversazione non vengono quindi registrati, a volte fino a circa 5 secondi. In ogni caso, le osservazioni brevi non vengono mai conservate.

Il microfono si spegne anche automaticamente quando l’orologio non è al polso, è in modalità riposo o in modalità teatro. La schermata principale mostra **Fuori dal polso: microfono spento** oppure **Modalità riposo: microfono spento**. L’ascolto riprende automaticamente quando rimetti l’orologio al polso. Non tutti gli orologi comunicano alle app quando vengono tolti.

Per ridurre il consumo di dati, l’orologio comprime l’audio a circa un decimo della dimensione originale (con l’app del telefono aggiornata) e lo invia a intervalli di qualche minuto, anziché ogni 30 secondi, oppure subito quando è in carica. Le note possono quindi arrivare con qualche minuto di ritardo.

Una seconda funzione sperimentale, `"listen_richer_notes": true`, rende le note più dettagliate. Una parte viene associata solo a una riunione a cui parteciperai, mai a una riunione rifiutata, a quella di un collega su un calendario condiviso a cui non partecipi o a un blocco di concentrazione. Se la riunione ha una propria trascrizione, da Google Meet, Zoom o un’altra app per riunioni, le note vengono create a partire da quella trascrizione una volta terminata la riunione.

Se la attivi, una conversazione avvenuta fuori da una riunione riceve un breve titolo che ne descrive l’argomento, al posto di «Conversazione».

Una terza funzione sperimentale, `"listen_voice_labels": true`, indica chi ha detto cosa. La tua Machine distingue autonomamente le voci: i tuoi interventi sono indicati come «Tu», gli altri come «Speaker 2», «Speaker 3» e così via. Nelle note, ogni promessa viene attribuita alla persona che l’ha fatta. Se gli invitati alla riunione o un nome pronunciato chiariscono di chi si tratta, nelle note viene usato quel nome.

La tua Machine impara a riconoscere la tua voce solo dai tuoi input vocali: usali per circa un minuto in totale. Ciò che impara resta sulla tua Machine. Per cancellarlo, vai in **Impostazioni**, **Generale**, **La tua voce** e tocca **Elimina**. Le altre voci vengono conservate solo durante l’elaborazione di una parte e non vengono mai salvate. Per questa funzione, nessun audio lascia la tua Machine. Ogni tanto le etichette possono essere sbagliate, soprattutto per gli interventi brevi.

Sotto **Interrompi l’ascolto**, trascorsi 15 minuti, l’orologio mostra il consumo orario, poi il livello della batteria all’inizio dell’ascolto e quello attuale. Il tempo trascorso in carica non viene conteggiato: il rilevamento ricomincia quando togli l’orologio dal caricabatterie. Dopo aver interrotto l’ascolto, resta visibile l’ultima lettura. Avvisa le persone presenti quando la funzione è attiva.

## Quando il telefono non è disponibile

Se il telefono non è nelle vicinanze, l’orologio mostra **Telefono non connesso**. **Parla** dal vivo richiede il telefono e non si avvia finché la connessione non viene ripristinata. Le azioni come **Aggiungi un’attività**, **Segna come fatto**, **Posticipa** e le clip registrate delle riunioni restano in coda in modo privato sull’orologio e vengono inviate automaticamente quando il telefono si riconnette. Se la tua Machine non è raggiungibile, restano in coda e l’invio viene ritentato.

Una registrazione in attesa di essere inviata non viene mai eliminata automaticamente. In **Registra riunione** viene mostrata con le opzioni **Invia ora** e **Scarta**.

Tutto ciò che è in attesa appartiene alla Machine a cui eri collegato sul telefono quando l’hai creato. Se ora sul telefono hai effettuato l’accesso a un’altra Machine, l’orologio lo elimina dalla coda e te lo segnala, invece di inviarlo a quella Machine.
