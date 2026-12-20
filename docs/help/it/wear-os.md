---
title: App per smartwatch Wear OS
area: getting-started
summary: Aggiungi attività con la voce, ricevi risposte immediate, parla con The Machine, registra note delle riunioni e ascolta tutto il giorno (in via sperimentale) dal tuo smartwatch Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: c5b2e0215267dc3c
---
L’app complementare per Wear OS è inclusa in [The Machine per Android](mobile-app.md) su Google Play (Wear OS 4 e versioni successive). Funziona usando l’accesso già attivo sul telefono Android associato, senza bisogno di associare o accedere separatamente dallo smartwatch.

Lo smartwatch non memorizza mai l’indirizzo della tua Machine, i cookie o le credenziali. Ogni richiesta passa dallo smartwatch all’app sul telefono tramite il Wearable Data Layer di Google, poi il telefono comunica con la tua Machine.

## Configurala

1. Installa The Machine sul tuo telefono Android da Google Play e accedi.
2. Apri Google Play sullo smartwatch Wear OS e installa The Machine dalla sezione App sul telefono.
3. Le tue attività arrivano automaticamente dal telefono, senza dover aprire l’app sul telefono. Finché non ne arriva una, sullo smartwatch compare **Aggiornamento…**.
4. Facoltativo: aggiungi il riquadro **Aggiungi un’attività**, il riquadro **Parla**, il riquadro **Attività** e la complicazione **Attività** al quadrante.

## Aggiungi un’attività con la voce

**Aggiungi un’attività** è il primo pulsante nella schermata principale dello smartwatch e ha un riquadro dedicato. Premilo e di’ cosa c’è da fare: lo smartwatch inizia subito ad ascoltare e, quando smetti di parlare, la tua Machine aggiunge il contenuto come attività, proprio come fa **Nuova attività** nell’app. **Aggiunta** mostra il titolo. Per alcuni minuti, **Annulla** la rimuove come se non fosse mai stata aggiunta. Per scrivere, invece, premi **Tastiera**. Al primo utilizzo, lo smartwatch chiede il permesso di usare il microfono.

Se il telefono non è nelle vicinanze, l’attività resta sullo smartwatch e viene inviata alla tua Machine quando il telefono torna a essere raggiungibile.

## Risposte immediate

Imposta The Machine come app assistente digitale dello smartwatch da avviare tenendo premuto il pulsante, poi tienilo premuto e fai una domanda. Alcune domande comuni ricevono risposta in circa un secondo, usando le attività e le riunioni già presenti sullo smartwatch, senza chiamare l’IA:

- «Cosa c’è nella mia lista?»: quante attività ci sono in **Per te** e le prime tre.
- «Qual è la prossima?»: l’attività in cima a **Per te**.
- «C’è qualcosa di urgente?»: le attività in scadenza oggi o in ritardo.
- «Quand’è la mia prossima riunione?»: la prossima riunione nelle 24 ore successive e a che ora.
- «Aggiungi … alla mia lista» o «Ricordami di …»: aggiunge un’attività, proprio come fa **Aggiungi un’attività**.

Lo smartwatch riconosce queste richieste nella lingua impostata. Tocca un’attività nella risposta per aprirla oppure **Parla** per continuare. Qualsiasi altra domanda avvia subito **Parla**, quindi ripetila lì. Se pronunci le stesse richieste con **Aggiungi un’attività**, ricevi una risposta invece di creare un’attività.

## Parla in diretta dal polso

Tocca **Parla** nella schermata principale o nel riquadro **Parla**, oppure fai un’altra domanda all’assistente tenendo premuto il pulsante, per avviare la modalità Parla completa nella barra laterale. Scorre **Per te** un’attività alla volta, legge e modifica le bozze, posticipa le attività, le segna come fatte, aggiunge attività, cerca persone, progetti, riunioni e promesse, ricorda le conversazioni precedenti e supporta «fallo» e «segnala un bug». Scopri di più in [Parla dal vivo](talk-live.md#on-your-watch).

Quando un’altra app apre The Machine, Parla resta in attesa finché non tocchi **Parla**.

Apri un’attività sullo smartwatch e tocca **Parla** per parlare solo di quell’attività (fino a 10 minuti; la modalità Parla nella barra laterale dura fino a 30 minuti e mostra un conto alla rovescia nell’ultimo minuto).

L’audio usa il microfono e l’altoparlante dello smartwatch oppure, se sono collegati, gli auricolari Bluetooth. L’audio passa attraverso il telefono Android associato. Parla per interrompere. Il microfono dello smartwatch è attivo solo quando **Dal vivo** è attivo e l’audio non è disattivato. L’audio non viene mai salvato. Un’attività in corso mantiene Parla attiva a schermo spento; se dici «arrivederci», la conversazione termina.

Se il collegamento al telefono si interrompe per un momento, sullo smartwatch compare **Riconnessione…** e la stessa conversazione riprende. Se Parla è già aperta sul computer, lo smartwatch propone **Termina e avvia qui**.

L’invio vocale segue le stesse regole della tua Machine: la bozza completa viene letta ad alta voce (destinatari, Cc, Ccn, oggetto, file e testo); l’invio avviene solo dopo un sì chiaro; **Annulla** mostra un conto alla rovescia sullo schermo dello smartwatch e con la voce; le bozze troppo lunghe restano in attesa sul telefono o sul computer.

Lo smartwatch non mostra le bozze e non le segna come lette. Puoi leggerle sul telefono o sul computer.

## Attività al polso

Aggiungi la complicazione **Attività** al quadrante per vedere quante attività ci sono in **Per te**: il numero è lo stesso che compare in **Per te** nell’app. Toccala per aprire l’app sullo smartwatch. Il riquadro **Attività** mostra i titoli delle prime 3 attività, mentre l’app sullo smartwatch elenca tutte le attività di **Per te** nell’ordine usato dall’app. Le richieste dalla tua Fleet e le attività successive alle prime 100 restano sul telefono. In fondo alla lista trovi il numero di attività rimaste.

Tocca un’attività per leggere il titolo, il riepilogo in una riga e la scadenza («Scade domani», «Scade gio»), poi tocca **Parla**, **Segna come fatto** o **Posticipa**. Sullo smartwatch non c’è un pulsante Invia dedicato. Puoi inviare solo tramite la lettura ad alta voce e la conferma in Parla, oppure dal telefono o dal computer.

Per risparmiare batteria, lo smartwatch non controlla mai gli aggiornamenti a intervalli regolari. Il telefono invia le attività aggiornate quando la tua Machine manda un aggiornamento, dopo un’azione e ogni 15 minuti se è associato uno smartwatch, anche quando l’app sul telefono è chiusa. Se apri l’app, il riquadro o la complicazione sullo smartwatch quando le attività non vengono aggiornate da più tempo, il telefono riceve una richiesta di aggiornamento.

## Registra note delle riunioni

Tocca **Registra riunione** sullo smartwatch o nel riquadro **Parla**. Sullo schermo compare un promemoria per avvisare le persone presenti che la registrazione è attiva. La registrazione inizia solo quando premi **Avvia registrazione**.

Durante la registrazione, lo smartwatch mostra un timer in tempo reale, i pulsanti **Metti in pausa** e **Ferma** e un indicatore persistente sul quadrante. Puoi registrare fino a 2 ore. **Metti in pausa** disattiva il microfono e ferma il timer. **Riprendi** continua la stessa registrazione.

L’audio viene trasmesso al telefono in clip di 30 secondi. La tua Machine lo trascrive come per l’[inserimento vocale](voice-input.md), lo associa alla riunione in calendario che si sovrappone alla registrazione, solo se ce n’è esattamente una, e crea note della riunione e attività di follow-up. Se non c’è nessuna riunione in sovrapposizione, le note vengono salvate come tue.

Quando le note sono pronte, sul telefono e sullo smartwatch compare **Note pronte** e si apre un’attività **Note dalla registrazione delle 14:02** (oppure **Note da** seguito dal nome della riunione). Il prossimo passo che nessun’altra persona ha preso in carico diventa un’attività per te.

L’audio viene eliminato dallo smartwatch e dal telefono non appena la tua Machine conferma di aver ricevuto ogni clip. Nulla viene inviato a terzi, al di fuori del provider di IA configurato per la tua Machine.

## Ascolta tutto il giorno

È una funzione sperimentale, disattivata finché non la attivi tu con `"wear_listen_all_day": true` in `config.json` nella tua Machine. Non è disponibile altrove. Quando la attivi, nella schermata principale dello smartwatch compare **Ascolta tutto il giorno**.

Mentre ascolta, **Ascolto tutto il giorno** è la prima voce nella schermata principale, con un punto rosso, e sul quadrante compare l’icona dell’attività in corso. Tocca una volta per mettere in pausa e disattivare il microfono. **Interrompi ascolto** termina l’ascolto.

Lo smartwatch conserva solo la voce, cioè i suoni con il tono di una persona che parla. Ogni segmento di parlato, che termina dopo un minuto di silenzio o dopo 10 minuti, viene inviato alla tua Machine. Se un segmento avviene durante una riunione in calendario, viene aggiunto alle note della riunione.

Il resto viene conservato in modo discreto come conversazioni: i segmenti separati da pochi minuti o meno vengono uniti in un’unica conversazione, con una trascrizione e un insieme di note. Alimentano la ricerca, il tuo Graph e la memoria come le altre fonti, ma non creano un’attività «Note dalla tua registrazione». Solo un vero follow-up diventa un’attività, per esempio una promessa che hai fatto o qualcosa che ti è stato chiesto, con la conversazione come fonte.

I momenti di silenzio, i rumori come fruscii, passi o traffico e i suoni brevi non lasciano mai lo smartwatch. L’audio di ogni segmento viene eliminato dallo smartwatch e dal telefono non appena la tua Machine lo riceve.

Dopo un aggiornamento dell’app, il riavvio dello smartwatch o l’arresto dell’app da parte dello smartwatch per liberare memoria, Android non permette all’app di riattivare il microfono da sola. In quel caso, sul quadrante e nelle notifiche compare **Ascolto interrotto dopo un aggiornamento** (o dopo un riavvio). Tocca una volta per riprendere l’ascolto. Se lo avevi messo in pausa o interrotto, resta così e non compare nessun avviso.

Il microfono resta attivo tutto il giorno e consuma batteria. Sotto **Interrompi ascolto**, lo smartwatch mostra il livello della batteria all’inizio dell’ascolto, quello attuale e il consumo orario dopo i primi 15 minuti. Dopo aver interrotto l’ascolto, l’ultimo dato resta visibile. Avvisa le persone intorno a te quando l’ascolto è attivo.

## Quando il telefono non è vicino

Se il telefono non è nelle vicinanze, sullo smartwatch compare **Telefono non connesso**. La modalità **Parla** in diretta richiede il telefono e non si avvia finché non si riconnette. Le azioni come **Aggiungi un’attività**, **Segna come fatto**, **Posticipa** e le clip delle riunioni registrate restano in coda sullo smartwatch, in modo privato, e vengono inviate automaticamente quando il telefono si riconnette. Se non è possibile raggiungere la tua Machine, restano in coda e riprovano.

Una registrazione in attesa di invio non viene mai eliminata automaticamente. **Registra riunione** la mostra con le opzioni **Invia ora** e **Scarta**.

Tutto ciò che è in attesa appartiene alla Machine a cui era collegato il telefono quando l’hai creato. Se nel frattempo il telefono ha effettuato l’accesso a un’altra Machine, lo smartwatch elimina il contenuto e te lo comunica, invece di inviarlo a quella Machine.
