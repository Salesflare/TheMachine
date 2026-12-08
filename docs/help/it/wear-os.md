---
title: App Wear OS per smartwatch
area: getting-started
summary: Aggiungi attività con la voce, parla con The Machine, gestisci le attività più importanti e registra le note delle riunioni da uno smartwatch Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 9698cdab09d470e3
---
L’app complementare per Wear OS è inclusa in [The Machine per Android](mobile-app.md) su Google Play (Wear OS 4 e versioni successive). Funziona usando l’accesso già attivo sul tuo telefono Android associato, senza dover associare o accedere separatamente dall’orologio.

L’orologio non conserva mai l’indirizzo della tua Machine, i cookie o le credenziali. Ogni richiesta passa dall’orologio all’app sul telefono tramite Google Wearable Data Layer, poi il telefono comunica con la tua Machine.

## Configurazione

1. Installa The Machine sul tuo telefono Android da Google Play e accedi.
2. Apri Google Play sul tuo orologio Wear OS e installa The Machine da App sul telefono.
3. Le tue attività arrivano automaticamente dal telefono, senza dover aprire l’app. Finché non ne arriva una, sull’orologio compare **Aggiornamento…**.
4. Facoltativo: aggiungi il riquadro **Aggiungi un’attività**, il riquadro **Parla**, il riquadro **Attività** e la complicazione **Attività** al quadrante.

## Aggiungere un’attività con la voce

**Aggiungi un’attività** è il primo pulsante nella schermata principale dell’orologio e ha un riquadro dedicato. Premilo, pronuncia cosa c’è da fare e la tua Machine aggiungerà l’attività, proprio come fa **Nuova attività** nell’app. **Aggiunta** mostra il titolo; puoi toccare **Annulla** per alcuni minuti.

Se il telefono non è nelle vicinanze, l’orologio conserva l’attività e la invia alla tua Machine quando il telefono torna vicino.

## Parlare dal polso

Tocca **Parla** nella schermata principale o nel riquadro **Parla**, oppure imposta The Machine come app assistente digitale dell’orologio da avviare tenendo premuto il pulsante, per avviare Talk completo nella barra laterale. Talk scorre **Per te** un elemento alla volta, legge e modifica le bozze, posticipa le attività, le segna come completate, aggiunge attività, cerca persone, progetti, riunioni e promesse, ricorda le conversazioni precedenti e supporta i comandi «fallo» e «segnala un bug». Scopri di più in [Parla dal vivo](talk-live.md#on-your-watch).

Se un’altra app apre The Machine, Talk resta in attesa finché non tocchi **Parla**.

Apri un’attività sull’orologio e tocca **Parla** per parlarne direttamente (fino a 10 minuti; Talk nella barra laterale dura fino a 30 minuti e mostra un conto alla rovescia nell’ultimo minuto).

L’audio usa il microfono e l’altoparlante dell’orologio oppure, se connessi, gli auricolari Bluetooth, passando dal telefono Android associato. Puoi interrompere Talk parlando. Il microfono dell’orologio è attivo solo quando **Dal vivo** è attivo e l’audio non è disattivato. L’audio non viene mai salvato. Un’attività in corso mantiene Talk attivo anche a schermo spento; per terminare basta dire «arrivederci».

Se la connessione al telefono si interrompe per un momento, sull’orologio compare **Riconnessione…** e Talk riprende da dove si era interrotto. Se Talk è già aperto sul computer, l’orologio propone **Termina e avvia qui**.

L’invio vocale segue le stesse regole della tua Machine: la bozza completa viene letta ad alta voce (destinatari, Cc, Ccn, oggetto, file e testo), l’invio avviene solo dopo un sì chiaro, il conto alla rovescia di **Annulla** appare sullo schermo dell’orologio e viene pronunciato, mentre le bozze troppo lunghe restano in attesa sullo schermo del telefono o del computer.

## Attività al polso

Aggiungi la complicazione **Attività** al quadrante per vedere quante attività ti aspettano in **Per te**: è lo stesso numero che mostra **Per te** nell’app. Tocca la complicazione per aprire l’app sull’orologio. Il riquadro **Attività** mostra i titoli delle prime 3 attività.

Tocca un’attività per leggerne il titolo, il riepilogo di una riga e la scadenza («Scade domani», «Scade gio»), poi tocca **Parla**, **Segna come fatto** o **Posticipa**. Sull’orologio non c’è un pulsante **Invia** diretto: l’invio avviene solo dopo che Talk ha letto il contenuto e ha ricevuto la tua conferma, oppure dal telefono o dal computer.

Per risparmiare batteria, l’orologio non controlla mai gli aggiornamenti a intervalli regolari. Il telefono invia le attività aggiornate quando la tua Machine manda un aggiornamento, dopo un’azione e ogni 15 minuti mentre l’orologio è associato, anche se l’app sul telefono è chiusa. Se apri l’app, il riquadro o la complicazione quando le attività non vengono aggiornate da più tempo, l’orologio chiede al telefono di aggiornarle.

## Registrare le note di una riunione

Tocca **Registra riunione** sull’orologio o nel riquadro **Parla**. Sullo schermo compare un promemoria che ti invita a dire alle persone presenti che la registrazione è attiva. La registrazione inizia solo quando premi **Avvia registrazione**.

Durante la registrazione, l’orologio mostra un timer in tempo reale, il pulsante **Ferma** e un indicatore di attività in corso sul quadrante, per un massimo di 2 ore.

L’audio viene inviato al telefono in clip di 30 secondi. La tua Machine lo trascrive come fa con [l’input vocale](voice-input.md), lo abbina alla riunione di calendario che si sovrappone alla registrazione, solo se ce n’è esattamente una, e crea le note della riunione e le attività di follow-up. Se non c’è nessuna riunione in sovrapposizione, le note vengono salvate come tue.

Quando le note sono pronte, sul telefono e sull’orologio compare **Note pronte** e si apre un’attività intitolata **Note della registrazione delle 14:02** (oppure **Note di** seguito dal nome della riunione). Un prossimo passo che nessun altro ha preso in carico viene assegnato a te.

L’audio viene eliminato dall’orologio e dal telefono non appena la tua Machine conferma di aver ricevuto ogni clip. Nulla viene inviato a terzi, fatta eccezione per il provider IA configurato per la tua Machine.

## Quando il telefono non è vicino

Se il telefono non è nelle vicinanze, sull’orologio compare **Telefono non connesso**. Per usare Talk dal vivo serve il telefono, quindi Talk non si avvia finché non si ristabilisce la connessione. Le azioni come **Aggiungi un’attività**, **Segna come fatto**, **Posticipa** e le clip delle riunioni registrate restano in coda sull’orologio, senza essere condivise, e vengono inviate automaticamente quando il telefono si riconnette. Se non è possibile raggiungere la tua Machine, restano in coda e l’invio viene ritentato.

Una registrazione in attesa di invio non viene mai eliminata automaticamente. In **Registra riunione** la trovi con le opzioni **Invia ora** e **Scarta**.

Tutto ciò che è in attesa appartiene alla Machine a cui era connesso il telefono quando è stato creato. Se ora il telefono è connesso a un’altra Machine, l’orologio elimina l’elemento dalla coda e te lo comunica, invece di inviarlo all’altra Machine.
