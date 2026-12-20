---
title: App per Wear OS
area: getting-started
summary: Aggiungi attività con la voce, ricevi risposte immediate, parla con The Machine, registra note delle riunioni e ascolta tutto il giorno (funzione sperimentale) dal tuo orologio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 7fb0544723333982
---
L’app complementare per Wear OS è inclusa in [The Machine per Android](mobile-app.md) su Google Play (Wear OS 4 e versioni successive). Funziona usando l’accesso già attivo sul tuo telefono Android associato, senza bisogno di associare l’orologio o accedere separatamente.

L’orologio non conserva mai l’indirizzo della tua Machine, i cookie o le credenziali. Ogni richiesta passa dall’orologio all’app sul telefono tramite il livello dati Wearable di Google; poi il telefono comunica con la tua Machine.

## Configurazione

1. Installa The Machine sul tuo telefono Android da Google Play e accedi.
2. Apri Google Play sull’orologio Wear OS e installa The Machine nella sezione App sul tuo telefono.
3. Le tue attività arrivano automaticamente dal telefono, senza dover aprire l’app. Finché non ne arriva la prima, sull’orologio compare **Aggiornamento…**.
4. Facoltativo: aggiungi il riquadro **Aggiungi un’attività**, il riquadro **Parla**, il riquadro **Attività** e la complicazione **Attività** al quadrante.

## Aggiungi un’attività con la voce

**Aggiungi un’attività** è il primo pulsante nella schermata principale dell’orologio e ha un riquadro dedicato. Premilo e di’ cosa c’è da fare: l’orologio ti ascolta subito e, quando smetti di parlare, la tua Machine aggiunge il contenuto come attività, proprio come fa **Nuova attività** nell’app. **Aggiunta** mostra il titolo. Per alcuni minuti, **Annulla** la rimuove come se non fosse mai stata aggiunta. Per scrivere invece, premi **Tastiera**. La prima volta, l’orologio chiede l’accesso al microfono.

Se il telefono non è nelle vicinanze, l’attività resta sull’orologio e viene inviata alla tua Machine quando il telefono torna disponibile.

## Risposte immediate

Imposta The Machine come app assistente digitale dell’orologio da avviare con una pressione prolungata, poi tieni premuto e fai una domanda. Alcune domande comuni ricevono risposta in circa un secondo, usando le attività e le riunioni già presenti sull’orologio, senza chiamare l’IA:

- «Cosa c’è nella mia lista?»: quante attività ci sono in **Per te** e le prime tre.
- «Qual è la prossima?»: l’attività in cima a **Per te**.
- «C’è qualcosa di urgente?»: le attività in scadenza oggi o già scadute.
- «Qual è la mia prossima riunione?»: la prossima riunione nelle 24 ore successive e a che ora.
- «Aggiungi … alla mia lista» o «Ricordami di …»: aggiunge un’attività, proprio come **Aggiungi un’attività**.

L’orologio riconosce queste domande nella propria lingua. Tocca un’attività nella risposta per aprirla oppure premi **Parla** per continuare. Qualsiasi altra domanda avvia subito **Parla**, quindi ripetila lì. Se fai le stesse domande con **Aggiungi un’attività**, ricevi una risposta invece di creare un’attività.

## Parla in diretta dal polso

Tocca **Parla** nella schermata principale o nel riquadro **Parla**, oppure fai un’altra domanda all’assistente con una pressione prolungata, per avviare la conversazione completa nella barra laterale. Passa in rassegna **Per te** un’attività alla volta, legge e modifica le bozze, posticipa le attività, le segna come fatte, aggiunge attività, cerca persone, progetti, riunioni e promesse, ricorda le conversazioni precedenti e supporta «fallo» e «segnala un bug». Scopri di più in [Parla dal vivo](talk-live.md#on-your-watch).

Quando un’altra app apre The Machine, la conversazione resta in attesa finché non tocchi **Parla**.

Apri un’attività sull’orologio e tocca **Parla** per parlare solo di quell’attività (fino a 10 minuti; la conversazione nella barra laterale dura fino a 30 minuti e mostra un conto alla rovescia nell’ultimo minuto).

L’audio usa il microfono e l’altoparlante dell’orologio oppure, se sono collegati, gli auricolari Bluetooth, passando dal telefono Android associato. Parla per interrompere. Il microfono dell’orologio è attivo solo quando la conversazione è **Dal vivo** e non è silenziata; l’audio non viene mai salvato. Un’attività in corso mantiene attiva la conversazione a schermo spento, mentre salutare la termina.

Se la connessione al telefono si interrompe per qualche istante, l’orologio mostra **Riconnessione…** e riprende la stessa conversazione. Se la conversazione è già aperta sul computer, l’orologio propone **Termina e avvia qui**.

L’invio vocale segue le stesse regole della tua Machine: la bozza completa viene letta ad alta voce (destinatari, Cc, Ccn, oggetto, file e testo); l’invio avviene solo dopo un sì chiaro. **Annulla** mostra un conto alla rovescia sullo schermo dell’orologio e tramite la voce, mentre le bozze troppo lunghe restano in attesa sul telefono o sul computer.

L’orologio non mostra le bozze e non le segna come visualizzate. Puoi leggerle sul telefono o sul computer.

## Attività al polso

Aggiungi la complicazione **Attività** al quadrante per vedere quante attività ci sono in **Per te**: il numero è lo stesso mostrato nell’app accanto a **Per te**. Tocca la complicazione per aprire l’app sull’orologio. Il riquadro **Attività** mostra i titoli delle prime 3 attività, mentre l’app sull’orologio elenca tutte quelle in **Per te** nell’ordine dell’app. Le richieste della tua Fleet e le attività oltre le prime 100 restano sul telefono; in fondo alla lista trovi il numero totale.

Tocca un’attività per leggerne il titolo, il riepilogo di una riga e la scadenza («Scade domani», «Scade gio»), poi tocca **Parla**, **Segna come fatto** o **Posticipa**. Sull’orologio non c’è un pulsante per inviare direttamente; puoi inviare solo tramite la lettura e la conferma di Parla oppure dal telefono o dal computer.

Per risparmiare batteria, l’orologio non controlla mai gli aggiornamenti a intervalli regolari. Il telefono invia nuove attività quando la tua Machine manda un aggiornamento, dopo un’azione e ogni 15 minuti se c’è un orologio associato, anche quando l’app sul telefono è chiusa. Se apri l’app sull’orologio, il riquadro o la complicazione e le attività risalgono a più di 15 minuti prima, l’orologio chiede al telefono di aggiornarle.

## Registra note delle riunioni

Tocca **Registra riunione** sull’orologio o nel riquadro **Parla**. Sullo schermo compare un promemoria per avvisare le persone presenti che la registrazione è attiva. La registrazione inizia solo quando premi **Avvia registrazione**.

Durante la registrazione, l’orologio mostra un timer in tempo reale, i pulsanti **Metti in pausa** e **Ferma** e un indicatore di attività sul quadrante. La registrazione può durare fino a 2 ore. **Metti in pausa** spegne il microfono e ferma il timer. **Riprendi** continua la stessa registrazione.

L’audio viene trasmesso al telefono in clip di 30 secondi. La tua Machine lo trascrive come per [l’input vocale](voice-input.md), lo associa alla riunione in calendario con cui si sovrappone (solo se la riunione corrispondente è una sola) e crea note e attività di follow-up. Se non c’è una riunione in calendario con cui si sovrappone, le note vengono salvate come tue.

Quando le note sono pronte, il telefono e l’orologio mostrano **Note pronte**. Un’attività, **Note dalla registrazione delle 14:02** (o **Note da** seguito dal nome della riunione), contiene il riepilogo completo. Tocca **Leggere le note** per aprirle. I passaggi successivi che nessun’altra persona ha preso in carico diventano tuoi.

L’audio viene eliminato dall’orologio e dal telefono non appena la tua Machine conferma di aver ricevuto ogni clip. Non viene inviato a terzi, tranne che al provider IA configurato per la tua Machine.

## Ascolta tutto il giorno

È una funzione sperimentale, disattivata a meno che tu non la attivi con `"wear_listen_all_day": true` nelle impostazioni della tua Machine `config.json`. Non è disponibile altrove. Quando la attivi, nella schermata principale dell’orologio compare **Ascolta tutto il giorno**.

Durante l’ascolto, **Ascolto continuo** è la prima voce della schermata principale e mostra un punto rosso; sul quadrante compare anche l’icona dell’attività in corso. Tocca una volta per mettere in pausa e spegnere il microfono. **Interrompi ascolto** termina l’ascolto.

L’orologio conserva solo la voce: suoni con il tono tipico di chi parla, che varia come quello di una voce. Ogni segmento di parlato, che termina dopo un minuto di silenzio o al raggiungimento di 10 minuti, viene inviato alla tua Machine. Se il segmento si verifica durante una riunione in calendario, viene aggiunto alle relative note.

Gli altri segmenti vengono salvati in modo discreto come conversazioni: i segmenti separati da pochi minuti o meno confluiscono in un’unica conversazione, con una trascrizione e un insieme di note. Alimentano la ricerca, il tuo Graph e la memoria, come le altre fonti, ma non creano un’attività «Note dalla registrazione». Solo un vero follow-up diventa un’attività, per esempio qualcosa che hai promesso o che qualcuno ti ha chiesto, con la conversazione come fonte.

Il silenzio, i rumori come fruscii, passi o traffico, i ronzii continui come quelli di una ventola o di un frigorifero e i suoni brevi non lasciano mai l’orologio. Lo stesso vale per i segmenti con poca voce. L’audio di ogni segmento viene eliminato dall’orologio e dal telefono non appena la tua Machine lo riceve.

Dopo l’aggiornamento di un’app, il riavvio dell’orologio o l’arresto dell’app da parte dell’orologio per liberare memoria, Android non permette all’app di riattivare il microfono da sola. Sul quadrante e nelle notifiche compare **Ascolto interrotto dopo un aggiornamento** (o dopo un riavvio). Tocca una volta per riprendere l’ascolto. Se l’hai messo in pausa o interrotto, resta così e non viene mostrato nulla.

Il microfono resta attivo tutto il giorno e consuma batteria. Per ridurre il consumo, l’orologio comprime l’audio a circa un decimo delle dimensioni originali (se l’app sul telefono è aggiornata) e lo invia in blocchi ogni pochi minuti anziché ogni 30 secondi, oppure subito mentre l’orologio è in carica. Perciò le note arrivano qualche minuto dopo.

Sotto **Interrompi ascolto**, l’orologio mostra il livello della batteria all’inizio dell’ascolto, quello attuale e il consumo orario dopo i primi 15 minuti; quando interrompi l’ascolto, conserva l’ultima lettura. Avvisa le persone intorno a te quando l’ascolto è attivo.

## Quando il telefono non è vicino

Se il telefono non è nelle vicinanze, l’orologio mostra **Telefono non connesso**. Per usare **Parla** dal vivo serve il telefono, quindi la conversazione non inizia finché non si riconnette. Le azioni come **Aggiungi un’attività**, **Segna come fatto**, **Posticipa** e le clip registrate delle riunioni restano in coda sull’orologio e vengono inviate automaticamente quando il telefono si riconnette. Se non è possibile raggiungere la tua Machine, restano in coda e l’orologio riprova.

Una registrazione in attesa di invio non viene mai eliminata automaticamente. In **Registra riunione** la trovi con le opzioni **Invia ora** e **Scarta**.

Tutto ciò che è in attesa appartiene alla Machine a cui era collegato il telefono quando l’hai creato. Se ora sul telefono hai effettuato l’accesso a un’altra Machine, l’orologio lo elimina e ti avvisa, invece di inviarlo a quella Machine.
