---
title: App per Wear OS
area: getting-started
summary: Aggiungi attività a voce, ricevi risposte immediate, parla con The Machine, registra gli appunti delle riunioni e ascolta tutto il giorno (in via sperimentale) dal tuo orologio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 7df6d003d5662a48
---
L’app complementare per Wear OS è inclusa con [The Machine per Android](mobile-app.md) su Google Play (Wear OS 4 e versioni successive). Usa l’accesso già attivo sul telefono Android abbinato, senza bisogno di abbinare o accedere separatamente dall’orologio.

L’orologio non conserva mai l’indirizzo della tua Machine, i cookie o le credenziali. Ogni richiesta passa dall’orologio all’app sul telefono tramite Wearable Data Layer di Google, poi il telefono comunica con la tua Machine.

## Configurazione

1. Installa The Machine sul tuo telefono Android da Google Play e accedi.
2. Apri Google Play sull’orologio Wear OS e installa The Machine dalla sezione App sul telefono.
3. Le attività arrivano direttamente dal telefono, senza dover aprire l’app sul telefono. Finché non ne arriva una, sull’orologio appare **Aggiornamento…**.
4. Facoltativo: aggiungi il riquadro **Aggiungi un’attività**, il riquadro **Parla**, il riquadro **Attività** e la complicazione **Attività** sul quadrante.

## Aggiungere un’attività a voce

**Aggiungi un’attività** è il primo pulsante nella schermata principale dell’orologio e ha un riquadro dedicato. Premilo e pronuncia ciò che c’è da fare: l’orologio inizia subito ad ascoltare e, quando smetti di parlare, la tua Machine la aggiunge come attività, proprio come fa **Nuova attività** nell’app. **Aggiunta** mostra il titolo. Per qualche minuto, **Annulla** la rimuove come se non fosse mai stata aggiunta. Per digitare, premi **Tastiera**. Al primo utilizzo, l’orologio chiede l’autorizzazione per usare il microfono.

Se il telefono non è nelle vicinanze, l’attività resta sull’orologio e viene inviata alla tua Machine quando il telefono torna a essere disponibile.

## Risposte immediate

Imposta The Machine come app assistente digitale dell’orologio, tieni premuto il tasto e fai una domanda. Alcune domande comuni ricevono una risposta in circa un secondo, usando le attività e le riunioni già presenti sull’orologio, senza chiamare l’IA:

- «Cosa c’è nella mia lista?»: quante attività ci sono in **Per te** e le prime tre.
- «Qual è la prossima?»: la prima attività in **Per te**.
- «C’è qualcosa di urgente?»: le attività in scadenza oggi o già scadute.
- «Qual è la mia prossima riunione?»: la prossima riunione nelle 24 ore successive e a che ora.
- «Aggiungi … alla mia lista» oppure «Ricordami di …»: aggiunge un’attività, proprio come **Aggiungi un’attività**.

L’orologio riconosce queste richieste nella lingua impostata. Tocca un’attività nella risposta per aprirla, oppure tocca **Parla** per continuare. Qualsiasi altra domanda avvia subito **Parla**, quindi ripetila lì. Se pronunci queste stesse richieste con **Aggiungi un’attività**, ricevi una risposta invece di aggiungere un’attività.

## Parla dal polso

Tocca **Parla** nella schermata principale o nel riquadro **Parla**, oppure chiedi qualcos’altro all’assistente tenendo premuto il tasto, per avviare la conversazione completa nella barra laterale. Scorre le attività in **Per te** una alla volta, legge e modifica le bozze, posticipa le attività, le segna come completate, aggiunge attività, cerca persone, progetti, riunioni e promesse, ricorda le conversazioni precedenti e supporta «fallo» e «segnala un bug». Scopri di più in [Parla dal vivo](talk-live.md#on-your-watch).

Quando un’altra app apre The Machine, la conversazione aspetta che tu tocchi **Parla**.

Apri un’attività sull’orologio e tocca **Parla** per parlarne solo con la tua assistente (fino a 10 minuti; la conversazione nella barra laterale dura fino a 30 minuti e mostra un conto alla rovescia nell’ultimo minuto).

L’audio usa il microfono e l’altoparlante dell’orologio oppure, se sono collegati, gli auricolari Bluetooth. Viene trasmesso tramite il telefono Android abbinato. Puoi interrompere la conversazione parlando. Il microfono dell’orologio è attivo solo quando **Dal vivo** è attivo e l’audio non è disattivato. L’audio non viene mai salvato. Un’attività in corso mantiene attiva la conversazione anche a schermo spento; per terminarla, saluta.

Se il collegamento al telefono si interrompe per un momento, sull’orologio appare **Riconnessione…** e la conversazione riprende da dove si era interrotta. Se la conversazione è già aperta sul computer, l’orologio propone **Termina e avvia qui**.

L’invio a voce segue le stesse regole della tua Machine: la bozza completa viene letta ad alta voce (destinatari, Cc, Ccn, oggetto, file e testo), viene inviata solo dopo un sì chiaro, **Annulla** mostra un conto alla rovescia sullo schermo dell’orologio e a voce, e le bozze troppo lunghe aspettano che tu usi lo schermo del telefono o del computer.

L’orologio non mostra le bozze e non le segna come lette. Puoi leggerle sul telefono o sul computer.

## Attività dal polso

Aggiungi la complicazione **Attività** al quadrante per vedere quante attività ci sono in **Per te**: è lo stesso numero che appare in **Per te** nell’app. Toccala per aprire l’app sull’orologio. Il riquadro **Attività** mostra i titoli delle prime 3 attività; l’app sull’orologio elenca tutte quelle in **Per te**, nello stesso ordine dell’app. Le richieste della tua Fleet e le attività oltre le prime 100 restano sul telefono; in fondo alla lista viene indicato quante sono.

Tocca un’attività per leggerne il titolo, la descrizione di una riga e la scadenza («Scade domani», «Scade gio»), poi tocca **Parla**, **Segna come completata** o **Posticipa**. Sull’orologio non c’è un pulsante per inviare direttamente: puoi inviare solo tramite la lettura e la conferma di Parla, oppure dal telefono o dal computer.

Per risparmiare batteria, l’orologio non controlla mai gli aggiornamenti a intervalli regolari. Il telefono invia nuove attività quando la tua Machine invia un aggiornamento, dopo un’azione e ogni 15 minuti quando un orologio è abbinato, anche se l’app sul telefono è chiusa. Se apri l’app, il riquadro o la complicazione dell’orologio e le attività risalgono a più tempo prima, viene chiesto al telefono di aggiornarle.

## Registrare gli appunti di una riunione

Tocca **Registra riunione** sull’orologio o nel riquadro **Parla**. Sullo schermo appare un promemoria per avvisare le persone presenti che la registrazione è attiva. La registrazione inizia solo quando premi **Avvia registrazione**.

Durante la registrazione, l’orologio mostra un timer in tempo reale, i pulsanti **Metti in pausa** e **Ferma** e un indicatore di attività in corso sul quadrante. Puoi registrare fino a 2 ore. **Metti in pausa** spegne il microfono e ferma il timer. **Riprendi** continua la stessa registrazione.

L’audio viene trasmesso al telefono in segmenti di 30 secondi. La tua Machine lo trascrive come descritto in [Inserimento vocale](voice-input.md), lo abbina alla riunione in calendario che coincide con la registrazione (solo se ce n’è esattamente una) e crea gli appunti della riunione e le attività di follow-up. Se non c’è nessuna riunione che coincide con la registrazione, gli appunti vengono salvati come personali.

Quando gli appunti sono pronti, sul telefono e sull’orologio appare **Note pronte**. Un’attività, **Note dalla registrazione delle 14:02** (o **Note da** seguito dal nome della riunione), contiene il riepilogo completo; tocca **Leggere le note** per aprirle. Un’attività successiva che nessun’altra persona ha preso in carico viene assegnata a te.

L’audio viene eliminato dall’orologio e dal telefono non appena la tua Machine conferma di aver ricevuto ogni segmento. Non viene inviato a terzi, fatta eccezione per il provider IA configurato sulla tua Machine.

## Ascoltare tutto il giorno

È una funzione sperimentale, disattivata finché non la attivi tu con `"wear_listen_all_day": true` nella `config.json` della tua Machine. Non è disponibile altrove. A quel punto, nella schermata principale dell’orologio appare **Ascolta tutto il giorno**.

Mentre l’ascolto è attivo, **In ascolto tutto il giorno** è la prima voce della schermata principale, con un punto rosso; sul quadrante appare l’icona dell’attività in corso. Un tocco mette in pausa l’ascolto e spegne il microfono. **Interrompi ascolto** lo termina.

L’orologio conserva solo la voce: i suoni con le frequenze di chi sta parlando. Ogni segmento di parlato, che termina dopo un minuto di silenzio o al raggiungimento di 10 minuti, viene inviato alla tua Machine. Se un segmento avviene durante una riunione in calendario, viene aggiunto agli appunti della riunione.

Il resto viene conservato in background come conversazioni: i segmenti separati da pochi minuti o meno vengono riuniti in una conversazione, con un’unica trascrizione e un unico insieme di appunti. Vengono usati per la ricerca, il tuo Graph e la memoria, come le altre fonti, ma non creano un’attività «Note dalla tua registrazione». Solo un vero follow-up diventa un’attività, per esempio qualcosa che hai promesso o che qualcuno ti ha chiesto, con la conversazione come fonte.

I silenzi, i rumori come fruscii, passi o traffico e i suoni brevi non lasciano mai l’orologio. L’audio di ogni segmento viene eliminato dall’orologio e dal telefono quando la tua Machine lo riceve.

Dopo un aggiornamento dell’app, il riavvio dell’orologio o un arresto per risparmiare memoria, Android non consente all’app di riattivare il microfono da sola. Sul quadrante e nelle notifiche appare **Ascolto interrotto dopo un aggiornamento** (o dopo un riavvio). Basta un tocco per riprendere l’ascolto. Se lo hai messo in pausa o interrotto, resta così e non appare nessun messaggio.

Il microfono resta attivo tutto il giorno e consuma batteria. Sotto **Interrompi ascolto**, l’orologio mostra il livello della batteria all’inizio dell’ascolto, quello attuale e il consumo orario dopo i primi 15 minuti. Dopo aver interrotto l’ascolto, conserva l’ultima lettura. Avvisa le persone intorno a te quando è attivo.

## Quando il telefono non è disponibile

Se il telefono non è nelle vicinanze, sull’orologio appare **Telefono non connesso**. **Parla** dal vivo richiede il telefono e non si avvia finché non si ricollega. Le azioni come **Aggiungi un’attività**, **Segna come completata**, **Posticipa** e i segmenti delle riunioni registrate restano in coda, in modo privato, sull’orologio e vengono inviati automaticamente quando il telefono si ricollega. Se non è possibile raggiungere la tua Machine, restano in coda e riprovano.

Una registrazione in attesa di invio non viene mai eliminata automaticamente. **Registra riunione** la mostra con le opzioni **Invia ora** e **Scarta**.

Tutto ciò che è in attesa appartiene alla Machine a cui era collegato il telefono quando l’hai creato. Se ora il telefono è collegato a un’altra Machine, l’orologio lo elimina e te lo segnala, invece di inviarlo a quella Machine.
