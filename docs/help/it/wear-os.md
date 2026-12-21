---
title: App per Wear OS
area: getting-started
summary: Aggiungi attività con la voce, ricevi risposte immediate, parla con The Machine, registra le note delle riunioni e ascolta tutto il giorno (in via sperimentale) dal tuo orologio Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 915091cccd249be4
---
L’app complementare per Wear OS è inclusa in [The Machine per Android](mobile-app.md) su Google Play (Wear OS 4 e versioni successive). Usa l’accesso già attivo sul tuo telefono Android associato, senza dover associare o accedere separatamente dall’orologio.

L’orologio non conserva mai l’indirizzo della tua Machine, i cookie o le credenziali. Ogni richiesta viene inviata dall’orologio all’app sul telefono tramite il livello dati indossabile di Google, poi il telefono comunica con la tua Machine.

## Configurazione

1. Installa The Machine sul tuo telefono Android da Google Play e accedi.
2. Apri Google Play sul tuo orologio Wear OS e installa The Machine dalla sezione App sul telefono.
3. Le tue attività arrivano automaticamente dal telefono, senza dover aprire l’app sul telefono. Finché non ne arriva una, sull’orologio appare **Aggiornamento…**.
4. Facoltativo: aggiungi il riquadro **Aggiungi un’attività**, il riquadro **Parla**, il riquadro **Attività** e la complicazione **Attività** al quadrante.

## Aggiungere un’attività con la voce

**Aggiungi un’attività** è il primo pulsante nella schermata principale dell’orologio e ha un riquadro dedicato. Premilo e di’ cosa c’è da fare: l’orologio inizia subito ad ascoltare e, quando smetti di parlare, la tua Machine la aggiunge come attività, proprio come fa **Nuova attività** nell’app. **Aggiunta** mostra il titolo. Per alcuni minuti, **Annulla** la rimuove come se non fosse mai stata aggiunta. Per scrivere invece di parlare, premi **Tastiera**. La prima volta, l’orologio chiede l’autorizzazione per usare il microfono.

Se il telefono non è nelle vicinanze, l’orologio conserva l’attività e la invia alla tua Machine quando il telefono torna connesso.

## Risposte immediate

Imposta The Machine come assistente digitale dell’orologio, tieni premuto il pulsante e fai una domanda. Alcune domande frequenti ricevono una risposta in circa un secondo, usando le attività e le riunioni già presenti sull’orologio e senza contattare l’IA:

- «Cosa c’è nella mia lista?»: il numero di attività in **Per te** e le prime tre.
- «Qual è la prossima?»: la prima attività in **Per te**.
- «C’è qualcosa di urgente?»: le attività in scadenza oggi o già scadute.
- «Quand’è la mia prossima riunione?»: la prossima riunione nelle 24 ore successive e a che ora.
- «Aggiungi … alla mia lista» o «Ricordami di …»: aggiunge un’attività, come fa **Aggiungi un’attività**.

L’orologio riconosce queste domande nella propria lingua. Tocca un’attività nella risposta per aprirla oppure **Parla** per continuare. Qualsiasi altra domanda avvia subito **Parla**, quindi ripetila lì. Se fai le stesse domande con **Aggiungi un’attività**, ricevi una risposta invece di creare un’attività.

## Parla in diretta dal polso

Tocca **Parla** nella schermata principale o nel riquadro **Parla**, oppure fai un’altra domanda all’assistente tenendo premuto il pulsante, per avviare la conversazione completa di Talk nella barra laterale. Passa in rassegna **Per te** un’attività alla volta, legge e modifica le bozze, posticipa le attività, le segna come fatte, ne aggiunge, cerca persone, progetti, riunioni e promesse, ricorda le conversazioni precedenti e supporta i comandi «fallo» e «segnala un bug». Scopri di più in [Parla dal vivo](talk-live.md#on-your-watch).

Quando un’altra app apre The Machine, Talk aspetta che tocchi **Parla**.

Apri un’attività sull’orologio e tocca **Parla** per parlarne soltanto (fino a 10 minuti; la conversazione di Talk nella barra laterale dura fino a 30 minuti e mostra un conto alla rovescia nell’ultimo minuto).

L’audio usa il microfono e l’altoparlante dell’orologio oppure gli auricolari Bluetooth connessi, se presenti, e passa attraverso il telefono Android associato. Parla per interrompere. Il microfono dell’orologio è attivo solo quando la conversazione è **Dal vivo** e non è disattivata. L’audio non viene mai salvato. Un’attività in corso mantiene Talk attivo a schermo spento. Per terminare, saluta.

Se la connessione al telefono si interrompe per un momento, sull’orologio appare **Riconnessione…** e la stessa conversazione di Talk riprende. Se Talk è già aperto sul computer, l’orologio propone **Termina e inizia qui**.

L’invio vocale segue le stesse regole della tua Machine: l’intera bozza viene letta ad alta voce (destinatari, Cc, Ccn, oggetto, file e testo), l’invio avviene solo dopo un sì chiaro, **Annulla** mostra un conto alla rovescia sullo schermo dell’orologio e a voce, e le bozze troppo lunghe aspettano che tu usi il telefono o il computer.

L’orologio non mostra le bozze e non le segna come lette. Puoi leggerle dal telefono o dal computer.

## Attività al polso

Aggiungi la complicazione **Attività** al quadrante per vedere quante attività ci sono in **Per te**. Il numero è lo stesso mostrato in **Per te** nell’app. Tocca la complicazione per aprire l’app sull’orologio. Il riquadro **Attività** mostra i primi 3 titoli, mentre l’app sull’orologio elenca tutte le attività di **Per te** nell’ordine usato dall’app. Le richieste della tua Fleet e le attività oltre le prime 100 restano sul telefono; in fondo alla lista appare il numero totale.

Tocca un’attività per leggerne il titolo, il riepilogo di una riga e la scadenza («Scade domani», «Scade gio»), poi tocca **Parla**, **Segna come fatto** o **Posticipa**. Sull’orologio non c’è un pulsante per inviare direttamente. Puoi inviare solo dopo che Talk ha letto il contenuto e dopo averlo confermato, oppure dal telefono o dal computer.

Per risparmiare batteria, l’orologio non controlla mai gli aggiornamenti a intervalli regolari. Il telefono invia le nuove attività quando la tua Machine manda un aggiornamento, dopo un’azione e ogni 15 minuti mentre un orologio è associato, anche se l’app sul telefono è chiusa. Se apri l’app sull’orologio, il riquadro o la complicazione quando le attività risalgono a più di 15 minuti prima, il telefono riceve una richiesta di aggiornamento.

## Registrare le note di una riunione

Tocca **Registra riunione** sull’orologio o nel riquadro **Parla**. Sullo schermo appare un promemoria per avvisare le persone presenti che la registrazione è attiva. La registrazione inizia solo quando premi **Inizia a registrare**.

Durante la registrazione, l’orologio mostra un timer in diretta, i pulsanti **Metti in pausa** e **Ferma** e un indicatore di attività sul quadrante. Puoi registrare fino a 2 ore. **Metti in pausa** spegne il microfono e ferma il timer. **Riprendi** continua la stessa registrazione.

L’audio viene inviato al telefono in clip di 30 secondi. La tua Machine lo trascrive come descritto in [Dettatura vocale](voice-input.md), lo associa alla riunione di calendario che si sovrappone alla registrazione e scrive le note e le attività di follow-up. Se ci sono più riunioni sovrapposte, una riunione con altre persone ha la precedenza su una a cui partecipi da solo. Una riunione con un link Zoom, Meet o Teams ha la precedenza su una senza link. Se non c’è una riunione chiaramente associabile, le note vengono salvate come personali.

Quando le note sono pronte, il telefono e l’orologio mostrano **Note pronte**. Un’attività intitolata **Note dalla registrazione delle 14:02** (oppure **Note da** seguito dal nome della riunione) contiene il riepilogo completo. Tocca **Leggere le note** per aprirle. Un’attività di follow-up di cui nessun altro si è occupato viene assegnata a te.

L’audio viene eliminato dall’orologio e dal telefono appena la tua Machine conferma di aver ricevuto ogni clip. Non viene inviato a terze parti, fatta eccezione per il provider IA configurato nella tua Machine.

## Ascoltare tutto il giorno

È una funzione sperimentale, disattivata finché non la attivi tu con `"wear_listen_all_day": true` nelle `config.json` della tua Machine. Non è disponibile altrove. Una volta attivata, nella schermata principale dell’orologio appare **Ascolta tutto il giorno**.

Mentre ascolta, in cima alla schermata principale appare **Ascolto tutto il giorno**, con un punto rosso, e sul quadrante compare l’icona di attività. Un tocco mette in pausa l’ascolto e spegne il microfono. **Interrompi ascolto** lo termina.

L’orologio conserva solo le voci: i suoni con il tono di una persona che parla, che varia come quello di una voce. Ogni segmento di parlato, che termina dopo un minuto di silenzio o dopo 10 minuti, viene inviato alla tua Machine. Se il segmento viene registrato durante una riunione di calendario, viene aggiunto alle note di quella riunione.

Gli altri segmenti vengono conservati in modo discreto come conversazioni. I segmenti separati da pochi minuti o meno confluiscono in un’unica conversazione, con una trascrizione e un solo insieme di note. Vengono inclusi nella ricerca, nel tuo Graph e nella memoria come le altre fonti, ma non creano un’attività «Note dalla registrazione». Solo un vero follow-up diventa un’attività, ad esempio una promessa fatta da te o una richiesta rivolta a te, con la conversazione indicata come fonte.

I silenzi, i rumori come fruscii, passi o traffico, i ronzii costanti come quelli di un ventilatore o di un frigorifero e i suoni brevi non lasciano mai l’orologio. Lo stesso vale per un segmento con pochissima voce e per la musica con poche pause, come molta musica pop. Le conversazioni che arrivano dalla TV o sono accompagnate da musica di sottofondo a basso volume vengono conservate. Quelle in cui la musica ha quasi lo stesso volume potrebbero non esserlo. L’audio di ogni segmento viene eliminato dall’orologio e dal telefono una volta ricevuto dalla tua Machine.

Dopo un aggiornamento dell’app o il riavvio dell’orologio, oppure se l’orologio interrompe l’ascolto per liberare memoria, Android non consente all’app di riattivare il microfono da sola. Sul quadrante e nelle notifiche appare **Ascolto interrotto dopo un aggiornamento** (oppure dopo un riavvio). Tocca una volta per riprendere l’ascolto. Se lo avevi messo in pausa o interrotto, resta così e non viene mostrato alcun avviso.

Tenere il microfono attivo consuma batteria, quindi quando non c’è rumore l’orologio campiona l’audio: ascolta per mezzo secondo ogni 5 secondi, con il microfono spento e l’orologio in sospensione negli intervalli. Appena rileva qualcosa che potrebbe essere una voce, il microfono resta attivo fino alla fine del segmento di parlato. Di solito i primi 2 o 3 secondi di una conversazione non vengono registrati, e ogni tanto se ne perdono fino a circa 5. I commenti brevi non venivano comunque conservati.

Il microfono si spegne automaticamente anche quando l’orologio non è al polso, in modalità Riposo o in modalità Teatro. Nella schermata principale appare **Fuori dal polso: microfono spento** o **Modalità Riposo: microfono spento**. L’ascolto riprende automaticamente quando rimetti l’orologio al polso. Non tutti gli orologi comunicano alle app quando vengono tolti.

Per ridurre i costi di invio, l’orologio comprime l’audio a circa un decimo della dimensione originale (con l’app aggiornata sul telefono) e lo invia in blocchi ogni pochi minuti anziché ogni 30 secondi. Se è in carica, lo invia subito. Per questo le note arrivano qualche minuto dopo.

Un secondo esperimento aggiuntivo, `"listen_richer_notes": true`, rende le note più complete. Un segmento viene associato solo a una riunione a cui parteciperai, mai a una riunione rifiutata, a quella di un collega su un calendario condiviso a cui non partecipi o a un blocco di concentrazione. Se per la riunione esiste già una trascrizione, da Google Meet, Zoom o un’altra app per riunioni, le note vengono scritte usando quella trascrizione, una volta terminata la riunione.

Quando l’opzione è attiva, le conversazioni fuori dalle riunioni ricevono un titolo breve che ne descrive l’argomento, invece di «Conversazione».

Un terzo esperimento, `"listen_voice_labels": true`, identifica chi ha detto cosa. La tua Machine distingue da sola le persone che parlano: i tuoi interventi sono indicati come «Tu», gli altri come «Voce 2», «Voce 3» e così via. Nelle note, ogni promessa viene attribuita alla persona che l’ha fatta. Se gli invitati alla riunione o un nome pronunciato ad alta voce permettono di identificarla con certezza, nelle note viene usato quel nome.

La tua Machine impara a riconoscere la tua voce solo dalle tue registrazioni vocali: prima, usala per circa un minuto in totale. Ciò che impara resta sulla tua Machine. Vai in **Impostazioni**, **Generale**, **La tua voce** e tocca **Elimina** per cancellarlo. Le altre voci vengono conservate solo durante l’elaborazione e non vengono mai salvate. Per questa funzione, nessun audio lascia la tua Machine. Ogni tanto le etichette possono essere sbagliate, soprattutto per gli interventi brevi.

Sotto **Interrompi ascolto**, dopo 15 minuti l’orologio mostra il consumo della batteria per ora, poi il livello della batteria all’inizio dell’ascolto e quello attuale. Il tempo in carica non viene conteggiato: la misurazione riparte quando togli l’orologio dalla carica. Dopo aver interrotto l’ascolto, l’ultima misurazione resta visibile. Avvisa chi ti sta intorno quando la funzione è attiva.

## Quando il telefono non è vicino

Se il telefono non è nelle vicinanze, sull’orologio appare **Telefono non connesso**. La conversazione di **Parla** dal vivo richiede il telefono e non si avvia finché non viene ristabilita la connessione. Le azioni come **Aggiungi un’attività**, **Segna come fatto** e **Posticipa**, insieme alle clip registrate durante le riunioni, restano in coda sull’orologio e vengono inviate automaticamente quando il telefono si riconnette. Se non è possibile raggiungere la tua Machine, restano in coda e viene ritentato l’invio.

Una registrazione in attesa di invio non viene mai eliminata automaticamente. In **Registra riunione** la trovi con le opzioni **Invia ora** e **Scarta**.

Tutto ciò che è in coda appartiene alla Machine a cui era connesso il telefono quando l’hai creato. Se nel frattempo il telefono ha effettuato l’accesso a un’altra Machine, l’orologio lo elimina dalla coda e te lo segnala, anziché inviarlo a quella Machine.
