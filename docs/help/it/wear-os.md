---
title: App per Wear OS
area: getting-started
summary: Aggiungi attività con la voce, parla con The Machine, gestisci le tue attività e registra le note delle riunioni da un orologio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 229bf4a85c0a9134
---
L’app complementare per Wear OS è inclusa in [The Machine per Android](mobile-app.md) su Google Play (Wear OS 4 e versioni successive). Funziona con l’accesso già configurato sul telefono Android associato, senza bisogno di associare l’orologio o accedere separatamente.

L’orologio non conserva mai l’indirizzo della tua Machine, i cookie o le credenziali. Ogni richiesta passa dall’orologio all’app sul telefono tramite il livello dati Wearable di Google, poi il telefono comunica con la tua Machine.

## Configurazione

1. Installa The Machine sul tuo telefono Android da Google Play e accedi.
2. Apri Google Play sull’orologio Wear OS e installa The Machine da App sul tuo telefono.
3. Le tue attività vengono trasferite automaticamente dal telefono, senza bisogno di aprire l’app. Prima che arrivino le prime, sull’orologio compare **Aggiornamento…**.
4. Facoltativo: aggiungi il riquadro **Aggiungi un’attività**, il riquadro **Parla**, il riquadro **Attività** e la complicazione **Attività** al quadrante.

## Aggiungere un’attività con la voce

**Aggiungi un’attività** è il primo pulsante nella schermata principale dell’orologio e ha un riquadro dedicato. Premilo e di’ cosa c’è da fare: l’orologio inizia subito ad ascoltare e, quando smetti di parlare, la tua Machine aggiunge l’attività, come fa **Nuova attività** nell’app. **Aggiunta** mostra il titolo. Per alcuni minuti, **Annulla** la rimuove come se non fosse mai stata aggiunta. Per scrivere, premi **Tastiera**. La prima volta, l’orologio chiede di accedere al microfono.

Se il telefono non è vicino, l’orologio conserva l’attività e la invia alla tua Machine quando il telefono torna disponibile.

## Parlare dal vivo dal polso

Tocca **Parla** nella schermata principale o nel riquadro **Parla**, oppure imposta The Machine come app assistente digitale dell’orologio, attivabile tenendo premuto, per avviare Talk nella barra laterale. La tua assistente passa in rassegna **Per te**, legge e modifica le bozze, posticipa le attività, le segna come completate, aggiunge attività, cerca persone, progetti, riunioni e promesse, ricorda le conversazioni precedenti e supporta i comandi «fallo» e «segnala un bug». Scopri di più in [Parla dal vivo](talk-live.md#on-your-watch).

Quando un’altra app apre The Machine, Talk aspetta che tocchi **Parla**.

Apri un’attività sull’orologio e tocca **Parla** per parlarne soltanto (fino a 10 minuti; Talk nella barra laterale dura fino a 30 minuti e mostra un conto alla rovescia nell’ultimo minuto).

L’audio usa il microfono e l’altoparlante dell’orologio oppure, se collegati, gli auricolari Bluetooth. Viene trasmesso tramite il telefono Android associato. Interrompi parlando. Il microfono dell’orologio è attivo solo quando **Dal vivo** è attivo e l’audio non è disattivato. L’audio non viene mai conservato. Un’attività in corso mantiene Talk attivo a schermo spento; per terminarlo, basta salutare.

Se il collegamento al telefono si interrompe per un momento, sull’orologio compare **Riconnessione…** e Talk riprende dalla stessa conversazione. Se Talk è già aperto sul computer, l’orologio propone **Termina e avvia qui**.

L’invio vocale segue le stesse regole della tua Machine: l’intera bozza viene letta ad alta voce (destinatari, Cc, Ccn, oggetto, file e testo), l’invio avviene solo dopo un sì chiaro, **Annulla** mostra un conto alla rovescia sullo schermo dell’orologio e tramite voce, e le bozze troppo lunghe aspettano di essere gestite dallo schermo del telefono o del computer.

## Attività dal polso

Aggiungi la complicazione **Attività** al quadrante per vedere quante attività ci sono in **Per te**: il numero è lo stesso mostrato in **Per te** nell’app. Toccala per aprire l’app sull’orologio. Il riquadro **Attività** mostra i titoli delle prime 3 attività, mentre l’app sull’orologio elenca tutte le attività di **Per te** nello stesso ordine dell’app. Le richieste dalla tua Fleet e le attività oltre le prime 100 restano sul telefono; in fondo all’elenco è indicato quante sono.

Tocca un’attività per leggerne il titolo, il riepilogo di una riga e la scadenza («Scade domani», «Scade gio»), poi tocca **Parla**, **Segna come fatto** o **Posticipa**. Sull’orologio non c’è un pulsante diretto per inviare: l’invio avviene solo dopo la lettura e la conferma di Talk, oppure dal telefono o dal computer.

Per risparmiare batteria, l’orologio non controlla gli aggiornamenti a intervalli regolari. Il telefono invia le nuove attività quando la tua Machine manda un aggiornamento, dopo un’azione e ogni 15 minuti se un orologio è associato, anche quando l’app sul telefono è chiusa. Se apri l’app, il riquadro o la complicazione quando le attività risalgono a più di 15 minuti prima, l’orologio chiede al telefono di aggiornarle.

## Registrare le note di una riunione

Tocca **Registra riunione** sull’orologio (o nel riquadro **Parla**). Sullo schermo compare un promemoria che ti invita a dire alle persone presenti che la registrazione è attiva. La registrazione inizia solo quando premi **Avvia registrazione**.

Durante la registrazione, l’orologio mostra un timer in tempo reale, i pulsanti **Metti in pausa** e **Ferma** e un indicatore di attività in corso sul quadrante. La registrazione può durare fino a 2 ore. **Metti in pausa** spegne il microfono e ferma il timer. **Riprendi** continua la stessa registrazione.

L’audio viene trasmesso al telefono in segmenti di 30 secondi. La tua Machine lo trascrive come per l’[input vocale](voice-input.md), lo associa alla riunione in calendario con cui si sovrappone (solo se ce n’è esattamente una) e scrive le note della riunione e le attività da fare. Se non c’è una riunione che si sovrappone, le note vengono salvate come tue.

Quando le note sono pronte, il telefono e l’orologio mostrano **Note pronte** e si apre un’attività intitolata **Note dalla registrazione delle 14:02** (oppure **Note da** seguito dal nome della riunione). Un’attività successiva di cui nessun altro si è fatto carico viene assegnata a te.

L’audio viene eliminato dall’orologio e dal telefono non appena la tua Machine conferma di aver ricevuto ogni segmento. L’audio non viene inviato a terze parti, tranne che al provider IA configurato sulla tua Machine.

## Se il telefono non è vicino

Se il telefono non è vicino, sull’orologio compare **Telefono non connesso**. Per usare **Parla** dal vivo serve il telefono, quindi la funzione non si avvia finché non si riconnette. Le azioni come **Aggiungi un’attività**, **Segna come fatto**, **Posticipa** e i segmenti delle riunioni registrate restano in coda, in modo privato, sull’orologio e vengono inviati automaticamente quando il telefono si riconnette. Se non è possibile raggiungere la tua Machine, restano in coda e l’invio viene ritentato.

Una registrazione in attesa di invio non viene mai eliminata automaticamente. In **Registra riunione** trovi la registrazione con le opzioni **Invia ora** e **Scarta**.

Tutto quello che è in attesa resta associato alla Machine a cui era collegato il telefono quando l’hai creato. Se ora il telefono è collegato a un’altra Machine, l’orologio lo elimina dalla coda e te lo segnala, invece di inviarlo a quell’altra Machine.
