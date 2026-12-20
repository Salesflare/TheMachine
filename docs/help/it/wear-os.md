---
title: App per Wear OS
area: getting-started
summary: Aggiungi attività con la voce, ricevi risposte immediate, parla con The Machine, registra le note delle riunioni e ascolta tutto il giorno (in via sperimentale) dal tuo orologio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 67f61e319fbdac6f
---
L’app complementare per Wear OS è inclusa in [The Machine per Android](mobile-app.md) su Google Play (Wear OS 4 e versioni successive). Usa l’accesso già attivo sul tuo telefono Android associato, senza bisogno di associare o accedere separatamente dall’orologio.

L’orologio non salva mai l’indirizzo della tua Machine, i cookie o le credenziali. Ogni richiesta passa dall’orologio all’app sul telefono tramite Wearable Data Layer di Google, poi il telefono comunica con la tua Machine.

## Configurazione

1. Installa The Machine sul tuo telefono Android da Google Play e accedi.
2. Apri Google Play sull’orologio Wear OS e installa The Machine dalla sezione App sul telefono.
3. Le tue attività arrivano automaticamente dal telefono, senza che tu debba aprire l’app sul telefono. Finché non ne arriva nessuna, sull’orologio compare **Aggiornamento…**.
4. Facoltativo: aggiungi i riquadri **Aggiungi un’attività**, **Parla** e **Attività**, oltre alla complicazione **Attività** sul quadrante.

## Aggiungi un’attività con la voce

**Aggiungi un’attività** è il primo pulsante nella schermata principale dell’orologio ed è disponibile anche come riquadro. Premilo e di’ cosa c’è da fare: l’orologio inizia subito ad ascoltare e, quando smetti di parlare, la tua Machine aggiunge l’attività, come fa **Nuova attività** nell’app. La dicitura **Aggiunta** mostra il titolo. Per qualche minuto, **Annulla** la rimuove come se non fosse mai stata aggiunta. Per digitare, premi **Tastiera**. La prima volta, l’orologio ti chiede di accedere al microfono.

Se il telefono non è nelle vicinanze, l’attività resta sull’orologio e viene inviata alla tua Machine quando il telefono torna disponibile.

## Risposte immediate

Imposta The Machine come app assistente digitale dell’orologio, tieni premuto il pulsante e fai una domanda. Alcune domande comuni ricevono risposta in circa un secondo, usando le attività e le riunioni già presenti sull’orologio, senza chiamare l’IA:

- «Cosa c’è nella mia lista?»: quante attività ci sono in **Per te** e le prime tre.
- «Qual è la prossima?»: la prima attività in **Per te**.
- «C’è qualcosa di urgente?»: le attività in scadenza oggi o già scadute.
- «Qual è la mia prossima riunione?»: la prossima riunione nelle 24 ore successive e l’orario.
- «Aggiungi … alla mia lista» o «Ricordami di …»: aggiunge un’attività, come fa **Aggiungi un’attività**.

L’orologio riconosce queste domande nella lingua impostata. Tocca un’attività nella risposta per aprirla, oppure tocca **Parla** per continuare. Qualsiasi altra domanda avvia subito **Parla**, quindi ripetila lì. Se fai le stesse domande con **Aggiungi un’attività**, ricevi una risposta invece di creare un’attività.

## Parla dal vivo dal polso

Tocca **Parla** nella schermata principale o nel riquadro **Parla**, oppure fai un’altra domanda all’assistente tenendo premuto il pulsante, per avviare la modalità Parla completa nella barra laterale. Esamina **Per te** un’attività alla volta, legge e modifica le bozze, posticipa le attività, le segna come completate, aggiunge attività, cerca persone, progetti, riunioni e promesse, ricorda le conversazioni precedenti e supporta i comandi «fallo» e «segnala un bug». Scopri di più in [Parla dal vivo](talk-live.md#on-your-watch).

Quando un’altra app apre The Machine, Parla resta in attesa che tu tocchi **Parla**.

Apri un’attività sull’orologio e tocca **Parla** per parlarne da sola (fino a 10 minuti; la modalità Parla nella barra laterale dura fino a 30 minuti e mostra un conto alla rovescia nell’ultimo minuto).

L’audio usa il microfono e l’altoparlante dell’orologio oppure, se sono collegati, gli auricolari Bluetooth. Viene trasmesso tramite il telefono Android associato. Puoi interrompere parlando. Il microfono dell’orologio è attivo solo durante **Dal vivo** e quando non è disattivato. L’audio non viene mai salvato. Un’attività in corso mantiene attiva la modalità Parla anche a schermo spento; per terminarla, saluta.

Se la connessione al telefono si interrompe per qualche istante, sull’orologio compare **Riconnessione…** e la stessa conversazione riprende. Se Parla è già aperta sul computer, l’orologio propone **Termina e avvia qui**.

L’invio tramite voce segue le stesse regole della tua Machine: l’intera bozza viene letta ad alta voce (destinatari, Cc, Ccn, oggetto, file e testo), l’invio avviene solo dopo un sì chiaro, **Annulla** mostra un conto alla rovescia sullo schermo dell’orologio e tramite voce, e le bozze troppo lunghe restano in attesa dello schermo del telefono o del computer.

L’orologio non mostra le bozze e non le segna come lette. Puoi leggerle sul telefono o sul computer.

## Attività al polso

Aggiungi la complicazione **Attività** al quadrante per vedere quante attività ci sono in **Per te**: il numero è lo stesso che compare in **Per te** nell’app. Toccala per aprire l’app sull’orologio. Il riquadro **Attività** mostra i titoli delle prime 3 attività, mentre l’app sull’orologio elenca tutte quelle in **Per te**, nello stesso ordine dell’app. Le richieste della tua Fleet e le attività oltre le prime 100 restano sul telefono; in fondo alla lista è indicato quante sono.

Tocca un’attività per leggerne il titolo, il riepilogo di una riga e la scadenza («Scade domani», «Scade gio»). Poi tocca **Parla**, **Segna come completata** o **Posticipa**. Sull’orologio non c’è un pulsante diretto per inviare: puoi inviare solo tramite la lettura e la conferma in Parla, oppure dal telefono o dal computer.

Per risparmiare batteria, l’orologio non controlla mai gli aggiornamenti a intervalli regolari. Il telefono invia le attività aggiornate quando la tua Machine trasmette un aggiornamento, dopo un’azione e ogni 15 minuti se l’orologio è associato, anche quando l’app sul telefono è chiusa. Se le attività sull’orologio non vengono aggiornate da un po’, aprendo l’app, il riquadro o la complicazione il telefono viene invitato a inviarne di nuove.

## Registra le note di una riunione

Tocca **Registra riunione** sull’orologio o nel riquadro **Parla**. Sullo schermo compare un promemoria per avvisare le persone presenti che la registrazione è attiva. La registrazione inizia solo quando premi **Avvia registrazione**.

Durante la registrazione, l’orologio mostra un timer dal vivo, i pulsanti **Metti in pausa** e **Ferma** e un indicatore di attività sul quadrante. Puoi registrare fino a 2 ore. **Metti in pausa** spegne il microfono e ferma il timer. **Riprendi** continua la stessa registrazione.

L’audio viene trasmesso al telefono in clip da 30 secondi. La tua Machine lo trascrive come avviene per l’[input vocale](voice-input.md), lo associa alla riunione di calendario che si sovrappone alla registrazione (solo se ce n’è una sola) e crea le note della riunione e le attività di follow-up. Se non c’è nessuna riunione che si sovrappone, le note vengono salvate come personali.

Quando le note sono pronte, sul telefono e sull’orologio compare **Note pronte**. Un’attività, **Note dalla registrazione delle 14:02** (o **Note da** seguito dal nome della riunione), permette di aprirle. Se c’è un’azione successiva di cui nessun altro si è occupato, tocca a te.

L’audio viene eliminato dall’orologio e dal telefono non appena la tua Machine conferma di aver ricevuto ogni clip. Non viene inviato a terze parti, al di fuori del provider di IA configurato per la tua Machine.

## Ascolta tutto il giorno

È una funzione sperimentale, disattivata finché non la attivi tu con `"wear_listen_all_day": true` nelle impostazioni della tua Machine, `config.json`. Non è disponibile altrove. Una volta attivata, sulla schermata principale dell’orologio compare **Ascolta tutto il giorno**.

Mentre è in ascolto, **In ascolto tutto il giorno** è la prima voce della schermata principale, con un punto rosso, e sul quadrante compare l’icona di attività in corso. Un tocco mette in pausa e spegne il microfono. **Interrompi ascolto** termina l’ascolto.

L’orologio conserva solo la voce: suoni con il tono di una persona che parla. Ogni segmento di parlato, che termina dopo un minuto di silenzio o dopo 10 minuti, viene inviato alla tua Machine come una registrazione di riunione. Se un segmento si svolge durante una riunione di calendario, viene aggiunto alle note di quella riunione; per gli altri vengono create note e attività a parte.

Il silenzio, i rumori come fruscii, passi o traffico e i suoni brevi non lasciano mai l’orologio. L’audio di ogni segmento viene eliminato dall’orologio e dal telefono non appena la tua Machine lo riceve.

Dopo un aggiornamento dell’app, il riavvio dell’orologio o un arresto per liberare memoria, Android non consente a un’app di riattivare il microfono da sola. In questi casi, sul quadrante e nelle notifiche compare **Ascolto interrotto dopo un aggiornamento** (o dopo un riavvio). Tocca una volta per riprendere l’ascolto. Se l’hai messo in pausa o interrotto, resta così e non compare nessun avviso.

Il microfono resta attivo tutto il giorno e consuma batteria. Sotto **Interrompi ascolto**, l’orologio mostra il livello della batteria all’inizio dell’ascolto, quello attuale e il consumo orario dopo 15 minuti. Dopo aver interrotto l’ascolto, l’ultimo valore resta visibile. Avvisa le persone intorno a te quando l’ascolto è attivo.

## Quando il telefono non è vicino

Se il telefono non è nelle vicinanze, sull’orologio compare **Telefono non connesso**. La modalità Parla **Dal vivo** richiede il telefono e non si avvia finché non si riconnette. Le azioni come **Aggiungi un’attività**, **Segna come completata**, **Posticipa** e le clip registrate delle riunioni restano in coda sull’orologio, in modo privato, e vengono inviate automaticamente quando il telefono si riconnette. Se non riesce a raggiungere la tua Machine, restano in coda e ci riprovano.

Una registrazione in attesa di invio non viene mai eliminata automaticamente. **Registra riunione** la mostra con le opzioni **Invia ora** e **Scarta**.

Tutto ciò che è in attesa appartiene alla Machine a cui era collegato il telefono quando l’hai creato. Se nel frattempo il telefono è stato collegato a un’altra Machine, l’orologio lo elimina dalla coda e te lo segnala, invece di inviarlo all’altra Machine.
