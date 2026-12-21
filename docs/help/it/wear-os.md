---
title: App per Wear OS
area: getting-started
summary: Aggiungi attività a voce, ricevi risposte immediate, parla con The Machine, registra note delle riunioni e ascolta tutto il giorno (in via sperimentale) dal tuo orologio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 80e4443b71158df6
---
L’app complementare per Wear OS è inclusa in [The Machine per Android](mobile-app.md) su Google Play (Wear OS 4 e versioni successive). Usa l’accesso già attivo sul tuo telefono Android associato, senza bisogno di associare o accedere separatamente dall’orologio.

L’orologio non conserva mai l’indirizzo, i cookie o le credenziali della tua Machine. Ogni richiesta passa dall’orologio all’app sul telefono tramite Wearable Data Layer di Google, poi il telefono comunica con la tua Machine.

## Configurazione

1. Installa The Machine sul tuo telefono Android da Google Play e accedi.
2. Apri Google Play sull’orologio Wear OS e installa The Machine da App sul telefono.
3. Le tue attività arrivano automaticamente dal telefono, senza bisogno di aprire l’app sul telefono. Fino al loro arrivo, sull’orologio compare **Aggiornamento…**.
4. Facoltativo: aggiungi il riquadro **Aggiungi un’attività**, il riquadro **Parla**, il riquadro **Attività** e la complicazione **Attività** al quadrante.

## Aggiungere un’attività a voce

**Aggiungi un’attività** è il primo pulsante nella schermata principale dell’orologio e ha un riquadro dedicato. Premilo e dì cosa c’è da fare: l’orologio inizia subito ad ascoltare e, quando smetti di parlare, la tua Machine lo aggiunge come attività, proprio come fa **Nuova attività** nell’app. **Aggiunta** mostra il titolo. Per alcuni minuti, **Annulla** la rimuove come se non fosse mai stata aggiunta. Per digitare, premi **Tastiera**. La prima volta, l’orologio chiede l’autorizzazione per usare il microfono.

Se il telefono non è vicino, l’orologio conserva l’attività e la invia alla tua Machine quando il telefono si riconnette.

## Risposte immediate

Imposta The Machine come app assistente digitale dell’orologio, tieni premuto il pulsante e fai una domanda. Alcune domande comuni ricevono una risposta in circa un secondo, usando le attività e le riunioni già presenti sull’orologio, senza chiamare l’IA:

- «Cosa c’è nella mia lista?»: quante attività ci sono in **Per te** e le prime tre.
- «Qual è la prossima?»: la prima attività in **Per te**.
- «C’è qualcosa di urgente?»: le attività con scadenza oggi o già scadute.
- «Quand’è la mia prossima riunione?»: la prossima riunione nelle 24 ore successive e l’orario.
- «Aggiungi … alla mia lista» o «Ricordami di …»: aggiunge un’attività, proprio come **Aggiungi un’attività**.

L’orologio riconosce queste richieste nella propria lingua. Tocca un’attività nella risposta per aprirla oppure **Parla** per continuare. Qualsiasi altra domanda avvia subito **Parla**, quindi ripetila lì. Se fai le stesse domande con **Aggiungi un’attività**, ricevi una risposta invece di aggiungere un’attività.

## Parla dal vivo dal polso

Tocca **Parla** nella schermata principale o nel riquadro **Parla**, oppure fai un’altra domanda all’assistente tenendo premuto il pulsante, per avviare la modalità completa di Parla nella barra laterale. Scorre **Per te** un’attività alla volta, legge e modifica le bozze, posticipa le attività, le segna come fatte, aggiunge attività, cerca persone, progetti, riunioni e promesse, ricorda le conversazioni precedenti e supporta i comandi «fallo» e «segnala un bug». Scopri [Parla dal vivo](talk-live.md#on-your-watch).

Quando un’altra app apre The Machine, Parla resta in attesa finché non tocchi **Parla**.

Apri un’attività sull’orologio e tocca **Parla** per parlarne senza includere altro (fino a 10 minuti; Parla nella barra laterale dura fino a 30 minuti, con un conto alla rovescia nell’ultimo minuto).

L’audio usa il microfono e l’altoparlante dell’orologio oppure, se sono collegati, gli auricolari Bluetooth. Viene trasmesso tramite il telefono Android associato. Puoi interrompere la conversazione parlando. Il microfono dell’orologio è attivo solo mentre **Dal vivo** è attivo e non è disattivato. L’audio non viene mai salvato. Un’attività in corso permette a Parla di continuare anche con lo schermo spento. Per terminare, basta salutare.

Se la connessione al telefono si interrompe per un momento, sull’orologio compare **Riconnessione…** e la stessa conversazione riprende. Se Parla è già aperto sul computer, l’orologio mostra **Termina e avvia qui**.

L’invio a voce segue le stesse regole della tua Machine: la bozza completa viene letta ad alta voce (destinatari, Cc, Ccn, oggetto, file e testo), l’invio avviene solo dopo un sì chiaro, **Annulla** mostra un conto alla rovescia sullo schermo dell’orologio e a voce, mentre le bozze troppo lunghe restano in attesa sul telefono o sul computer.

L’orologio non mostra le bozze né le segna come lette. Puoi leggerle sul telefono o sul computer.

## Attività dal polso

Aggiungi la complicazione **Attività** al quadrante per vedere quante attività ci sono in **Per te**: il numero è lo stesso mostrato in **Per te** nell’app. Tocca la complicazione per aprire l’app sull’orologio. Il riquadro **Attività** mostra i primi 3 titoli e l’app sull’orologio elenca tutte le attività in **Per te**, nello stesso ordine dell’app. Le richieste provenienti dalla tua Fleet e le attività oltre le prime 100 restano sul telefono; in fondo alla lista è indicato quante sono.

Tocca un’attività per leggerne il titolo, il riepilogo di una riga e la scadenza («Scade domani», «Scade gio»), poi tocca **Parla**, **Segna come fatto** o **Posticipa**. Sull’orologio non c’è un pulsante diretto per inviare: l’invio avviene solo dopo la rilettura e la conferma in Parla, oppure dal telefono o dal computer.

Per risparmiare batteria, l’orologio non controlla mai gli aggiornamenti a intervalli regolari. Il telefono invia le attività aggiornate quando la tua Machine manda un aggiornamento, dopo un’azione e ogni 15 minuti se un orologio è associato, anche se l’app sul telefono è chiusa. Se apri l’app, il riquadro o la complicazione quando le attività non vengono aggiornate da un po’, l’orologio chiede al telefono di scaricarle di nuovo.

## Registrare note di una riunione

Tocca **Registra riunione** sull’orologio o nel riquadro **Parla**. Sullo schermo compare un promemoria per avvisare le persone presenti che la registrazione è attiva. La registrazione inizia solo quando premi **Avvia registrazione**.

Durante la registrazione, l’orologio mostra un timer in tempo reale, i pulsanti **Metti in pausa** e **Ferma** e un indicatore di attività sul quadrante. Puoi registrare fino a 2 ore. **Metti in pausa** disattiva il microfono e ferma il timer. **Riprendi** continua la stessa registrazione.

L’audio viene trasmesso al telefono in clip di 30 secondi. La tua Machine lo trascrive come descritto in [Input vocale](voice-input.md), lo associa alla riunione di calendario che si sovrappone alla registrazione (solo se ce n’è una sola) e crea le note della riunione e le attività da seguire. Se non c’è una riunione sovrapposta, le note vengono salvate come tue.

Quando le note sono pronte, sul telefono e sull’orologio compare **Note pronte**. Un’attività chiamata **Note dalla registrazione delle 14:02** (o **Note da** seguito dal nome della riunione) contiene il riepilogo completo e **Leggere le note** le apre. Un’azione successiva che nessun’altra persona ha preso in carico diventa un’attività assegnata a te.

L’audio viene eliminato dall’orologio e dal telefono non appena la tua Machine conferma di aver ricevuto ogni clip. Non viene inviato a terzi, al di fuori del provider IA configurato per la tua Machine.

## Ascoltare tutto il giorno

È una funzione sperimentale, disattivata finché non la attivi tu con `"wear_listen_all_day": true` in `config.json` nella tua Machine. Non è disponibile altrove. Una volta attivata, nella schermata principale dell’orologio compare **Ascolta tutto il giorno**.

Durante l’ascolto, nella schermata principale compare **Ascolto tutto il giorno** come prima voce, con un punto rosso; sul quadrante appare l’icona che indica l’attività in corso. Un tocco mette in pausa l’ascolto e disattiva il microfono. **Interrompi ascolto** lo termina.

L’orologio conserva solo la voce: suoni con il tono di chi parla e con variazioni simili a quelle della voce. Ogni conversazione, che termina dopo un minuto di silenzio o dopo 10 minuti, viene inviata alla tua Machine. Se avviene durante una riunione di calendario, viene aggiunta alle note della riunione.

Le altre conversazioni vengono conservate in modo discreto: quelle separate da pochi minuti o meno vengono raggruppate in un’unica conversazione, con una trascrizione e un insieme di note. Vengono incluse nella ricerca, nel tuo Graph e nella memoria, come le altre fonti, ma non creano un’attività «Note dalla registrazione». Solo un vero impegno successivo diventa un’attività, per esempio qualcosa che hai promesso o che qualcuno ti ha chiesto di fare, con la conversazione come fonte.

Il silenzio, i rumori come fruscii, passi o traffico, un ronzio costante come quello di un ventilatore o di un frigorifero e i suoni brevi non lasciano mai l’orologio. Lo stesso vale per una registrazione con pochissima voce o per la musica con poche pause, come molta musica pop. Le conversazioni in TV o con musica di sottofondo a basso volume vengono conservate; quelle con musica quasi altrettanto forte potrebbero non esserlo. L’audio di ogni conversazione viene eliminato dall’orologio e dal telefono non appena la tua Machine lo riceve.

Dopo l’aggiornamento dell’app, il riavvio dell’orologio o l’arresto dell’app da parte dell’orologio per liberare memoria, Android non consente all’app di riattivare il microfono da sola. Sul quadrante e nelle notifiche compare **Ascolto interrotto dopo un aggiornamento** (o dopo un riavvio). Tocca una volta per riprendere l’ascolto. Se lo avevi messo in pausa o interrotto, resta così e non compare alcun avviso.

Un microfono sempre attivo consuma batteria. Perciò, quando c’è silenzio, l’orologio ascolta solo per mezzo secondo ogni 5 secondi, poi spegne il microfono e resta in sospensione. Non appena rileva un possibile segnale vocale, il microfono resta attivo fino alla fine della conversazione. Di solito i primi 2 o 3 secondi vengono persi, a volte fino a circa 5. Tanto le osservazioni brevi non venivano conservate.

Il microfono si spegne automaticamente anche quando l’orologio non è al polso, in modalità Riposo o in modalità Teatro. In questi casi, nella schermata principale compare **Fuori dal polso: microfono spento** o **Riposo: microfono spento**. L’ascolto riprende automaticamente quando l’orologio torna al polso. Non tutti gli orologi comunicano alle app quando vengono tolti.

Per ridurre il consumo di dati, l’orologio comprime l’audio a circa un decimo delle dimensioni originali (se l’app sul telefono è aggiornata) e lo invia a blocchi ogni pochi minuti anziché ogni 30 secondi, oppure subito quando è in carica. Le note arrivano quindi con qualche minuto di ritardo.

Un secondo esperimento, `"listen_richer_notes": true`, rende le note più complete. Una conversazione viene associata solo a una riunione a cui parteciperai: mai a una riunione che hai rifiutato, a quella di un collega su un calendario condiviso a cui non partecipi o a un blocco di concentrazione. Se la riunione ha una propria trascrizione, da Google Meet, Zoom o un’altra app per riunioni, le note vengono ricavate da quella trascrizione al termine della riunione.

Quando questa funzione è attiva, alle conversazioni fuori dalle riunioni viene assegnato un titolo breve che ne indica l’argomento, al posto di «Conversazione».

Sotto **Interrompi ascolto**, dopo 15 minuti l’orologio mostra il consumo orario e poi il livello della batteria all’inizio dell’ascolto e quello attuale. Il tempo sul caricabatterie non viene conteggiato: il calcolo riparte da zero quando togli l’orologio dal caricabatterie. Dopo aver interrotto l’ascolto, resta visibile l’ultima lettura. Avvisa chi ti sta vicino quando l’ascolto è attivo.

## Quando il telefono non è vicino

Se il telefono non è vicino, sull’orologio compare **Telefono non connesso**. Per usare **Parla dal vivo** serve il telefono, quindi non si avvia finché non si riconnette. Le azioni come **Aggiungi un’attività**, **Segna come fatto**, **Posticipa** e le clip delle riunioni registrate restano in coda sull’orologio, senza essere visibili ad altri, e vengono inviate automaticamente quando il telefono si riconnette. Se la tua Machine non è raggiungibile, restano in coda e l’invio viene ritentato.

Una registrazione in attesa di invio non viene mai eliminata automaticamente. **Registra riunione** la mostra con le opzioni **Invia ora** e **Scarta**.

Tutto ciò che è in attesa viene inviato alla Machine a cui era collegato il telefono quando l’hai creato. Se nel frattempo hai effettuato l’accesso a un’altra Machine sul telefono, l’orologio elimina gli elementi in coda e te lo comunica, invece di inviarli alla nuova Machine.
