---
title: App per orologio Wear OS
area: getting-started
summary: Aggiungi attività con la voce, ricevi risposte immediate, parla con The Machine, registra note delle riunioni e ascolta tutto il giorno (un esperimento) da un orologio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 7f95bd471b2115b1
---
L’app complementare per Wear OS è inclusa con [The Machine per Android](mobile-app.md) su Google Play (Wear OS 4 e versioni successive). Usa l’accesso già attivo sul tuo telefono Android abbinato, senza bisogno di abbinare o accedere separatamente dall’orologio.

L’orologio non memorizza mai l’indirizzo della tua Machine, i cookie o le credenziali. Ogni richiesta passa dall’orologio all’app sul telefono tramite Wearable Data Layer di Google, poi il telefono comunica con la tua Machine.

## Configurazione

1. Installa The Machine sul tuo telefono Android da Google Play e accedi.
2. Apri Google Play sull’orologio Wear OS e installa The Machine da App sul telefono.
3. Le tue attività arrivano automaticamente dal telefono, senza dover aprire l’app sul telefono. Finché non ne arriva la prima, sull’orologio compare **Aggiornamento…**.
4. Facoltativo: aggiungi il riquadro **Aggiungi un’attività**, il riquadro **Parla**, il riquadro **Attività** e la complicazione del quadrante **Attività**.

## Aggiungere un’attività con la voce

**Aggiungi un’attività** è il primo pulsante nella schermata principale dell’orologio e ha un riquadro dedicato. Premilo e di’ cosa c’è da fare: l’orologio inizia subito ad ascoltare e, quando smetti di parlare, la tua Machine aggiunge l’attività, come fa **Nuova attività** nell’app. **Aggiunta** mostra il titolo. Per alcuni minuti, puoi premere **Annulla** per rimuoverla come se non fosse mai stata aggiunta. Per digitare, premi **Tastiera**. Al primo utilizzo, l’orologio chiede l’accesso al microfono.

Se il telefono non è nelle vicinanze, l’orologio conserva l’attività e la invia alla tua Machine quando il telefono torna disponibile.

## Risposte immediate

Imposta The Machine come app assistente digitale dell’orologio, da aprire con una pressione prolungata, poi tieni premuto e fai una domanda. L’orologio risponde in circa un secondo ad alcune domande comuni, usando le attività e le riunioni già presenti sull’orologio, senza fare una chiamata all’IA:

- «Cosa c’è nella mia lista?»: quante attività ci sono in **Per te** e le prime tre.
- «Qual è la prossima?»: la prima attività in **Per te**.
- «C’è qualcosa di urgente?»: le attività in scadenza oggi o già scadute.
- «Qual è la mia prossima riunione?»: la prossima riunione nelle 24 ore successive e a che ora.
- «Aggiungi … alla mia lista» o «Ricordami di …»: aggiunge un’attività, come fa **Aggiungi un’attività**.

L’orologio riconosce queste richieste nella sua lingua. Tocca un’attività nella risposta per aprirla oppure tocca **Parla** per continuare. Qualsiasi altra domanda avvia subito **Parla**, quindi rifalla lì. Se fai le stesse domande con **Aggiungi un’attività**, ricevi una risposta invece di creare un’attività.

## Parla dal polso in tempo reale

Tocca **Parla** nella schermata principale o nel riquadro **Parla**, oppure fai un’altra domanda all’assistente con una pressione prolungata, per avviare la conversazione completa nella barra laterale. La conversazione passa in rassegna **Per te** una voce alla volta, legge e modifica le bozze, le posticipa, le segna come fatte, aggiunge attività, cerca persone, progetti, riunioni e promesse, ricorda le conversazioni precedenti e supporta i comandi «fallo» e «segnala un bug». Scopri di più in [Parla dal vivo](talk-live.md#on-your-watch).

Quando un’altra app apre The Machine, la conversazione aspetta che tocchi **Parla**.

Apri un’attività sull’orologio e tocca **Parla** per parlarne, senza passare ad altro (fino a 10 minuti; la conversazione nella barra laterale dura fino a 30 minuti e mostra un conto alla rovescia nell’ultimo minuto).

L’audio usa il microfono e l’altoparlante dell’orologio oppure, se presenti, gli auricolari Bluetooth collegati. Passa in streaming dal telefono Android abbinato. Puoi interrompere parlando. Il microfono dell’orologio è attivo solo quando è **Dal vivo** e non è disattivato; l’audio non viene mai memorizzato. Un’attività in corso permette alla conversazione di continuare a schermo spento. Per terminarla, saluta.

Se la connessione al telefono si interrompe per un momento, sull’orologio compare **Riconnessione…** e la stessa conversazione riprende. Se la conversazione è già aperta sul computer, l’orologio propone **Termina e continua qui**.

L’invio vocale segue le stesse regole della tua Machine: l’intera bozza viene letta ad alta voce (destinatari, Cc, Ccn, oggetto, file e testo), viene inviata solo dopo un sì chiaro, **Annulla** mostra un conto alla rovescia sullo schermo dell’orologio e a voce, e le bozze troppo lunghe aspettano lo schermo del telefono o del computer.

L’orologio non mostra le bozze e non le segna come lette. Puoi leggere le bozze sul telefono o sul computer.

## Attività dal polso

Aggiungi la complicazione **Attività** al quadrante per vedere quante attività ci sono in **Per te**: il numero è lo stesso che compare in **Per te** nell’app. Tocca la complicazione per aprire l’app sull’orologio. Il riquadro **Attività** mostra i primi 3 titoli e l’app sull’orologio elenca tutte le attività in **Per te**, nello stesso ordine dell’app. Le richieste dalla tua Fleet e le attività oltre le prime 100 restano sul telefono; in fondo alla lista compare il numero totale.

Tocca un’attività per leggerne il titolo, il riepilogo di una riga e la scadenza («Scade domani», «Scade gio»), poi tocca **Parla**, **Segna come fatta** o **Posticipa**. Sull’orologio non c’è un pulsante per inviare direttamente: puoi inviare solo dopo la lettura e la conferma di Talk, oppure dal telefono o dal computer.

Per risparmiare batteria, l’orologio non cerca aggiornamenti a intervalli regolari. Il telefono invia nuove attività quando la tua Machine manda un aggiornamento, dopo un’azione e ogni 15 minuti se l’orologio è abbinato, anche quando l’app sul telefono è chiusa. Se apri l’app, il riquadro o la complicazione dell’orologio e le attività risalgono a più tempo fa, l’orologio chiede al telefono di aggiornarle.

## Registrare note di una riunione

Tocca **Registra riunione** sull’orologio o nel riquadro **Parla**. Sullo schermo compare un promemoria per avvisare le persone presenti che la registrazione è attiva. La registrazione inizia solo quando premi **Avvia registrazione**.

Durante la registrazione, l’orologio mostra un timer in tempo reale, i pulsanti **Metti in pausa** e **Ferma** e un indicatore di attività sul quadrante. La registrazione può durare fino a 2 ore. **Metti in pausa** spegne il microfono e ferma il timer. **Riprendi** continua la stessa registrazione.

L’audio viene trasmesso al telefono in clip di 30 secondi. La tua Machine lo trascrive come fa con l’[input vocale](voice-input.md), lo abbina alla riunione di calendario che coincide con la registrazione (solo se ce n’è una sola) e crea note della riunione e attività di follow-up. Se non c’è nessuna riunione in calendario che coincide, le note vengono salvate come tue note personali.

Quando le note sono pronte, sul telefono e sull’orologio compare **Note pronte** e si apre l’attività **Note dalla registrazione delle 14:02** (oppure **Note da** seguito dal nome della riunione). Un passaggio successivo di cui nessun altro si è fatto carico spetta a te.

L’audio viene eliminato dall’orologio e dal telefono non appena la tua Machine conferma di aver ricevuto ogni clip. Non viene inviato a terze parti, al di fuori del provider IA configurato per la tua Machine.

## Ascoltare tutto il giorno

È una funzione sperimentale, disattivata finché non la attivi tu con `"wear_listen_all_day": true` nelle `config.json` della tua Machine. Non è disponibile in nessun altro posto. Dopo averla attivata, nella schermata principale dell’orologio compare **Ascolta tutto il giorno**.

Mentre ascolta, **Ascolto tutto il giorno** è la prima voce nella schermata principale e mostra un punto rosso. Anche sul quadrante compare l’icona di attività. Tocca una volta per mettere in pausa e spegnere il microfono. **Interrompi ascolto** termina l’ascolto.

L’orologio conserva solo la voce. Ogni segmento di parlato, che termina dopo un minuto di silenzio o dopo 10 minuti, viene inviato alla tua Machine come una registrazione di riunione. Se il segmento si svolge durante una riunione in calendario, viene aggiunto alle note di quella riunione; gli altri ricevono note e attività proprie. I suoni brevi e i momenti di silenzio non lasciano mai l’orologio. L’audio di ogni segmento viene eliminato dall’orologio e dal telefono non appena la tua Machine lo riceve.

Il microfono resta acceso tutto il giorno e consuma batteria. Sotto **Interrompi ascolto**, l’orologio mostra il livello della batteria all’inizio dell’ascolto, quello attuale e il consumo orario dopo i primi 15 minuti. Dopo aver interrotto l’ascolto, continua a mostrare l’ultima lettura. Avvisa le persone intorno a te quando la funzione è attiva.

## Quando il telefono non è vicino

Se il telefono non è nelle vicinanze, sull’orologio compare **Telefono non connesso**. **Parla** in tempo reale richiede il telefono e non si avvia finché non si riconnette. Le azioni come **Aggiungi un’attività**, **Segna come fatta**, **Posticipa** e le clip delle riunioni registrate restano in coda sull’orologio, in modo privato, e vengono inviate automaticamente quando il telefono si riconnette. Se non è possibile raggiungere la tua Machine, restano in coda e verrà fatto un nuovo tentativo.

Una registrazione in attesa di essere inviata non viene mai eliminata automaticamente. **Registra riunione** la mostra con le opzioni **Invia ora** e **Scarta**.

Tutto ciò che è in attesa appartiene alla Machine a cui era collegato il telefono quando l’hai creato. Se ora sul telefono hai effettuato l’accesso a un’altra Machine, l’orologio lo elimina e te lo comunica, invece di inviarlo a quella Machine.
