---
title: App per orologio Wear OS
area: getting-started
summary: Aggiungi attività con la voce, parla con The Machine, gestisci le attività principali e registra gli appunti delle riunioni da un orologio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: ce88186b5d682e7d
---
L’app complementare per Wear OS è inclusa con [The Machine per Android](mobile-app.md) su Google Play (Wear OS 4 e versioni successive). Funziona usando l’accesso già configurato sul tuo telefono Android associato, senza dover associare l’orologio separatamente o accedere da lì.

L’orologio non salva mai l’indirizzo della tua Machine, i cookie o le credenziali. Ogni richiesta passa dall’orologio all’app sul telefono tramite Wearable Data Layer di Google, poi il telefono comunica con la tua Machine.

## Configurazione

1. Installa The Machine sul tuo telefono Android da Google Play e accedi.
2. Apri Google Play sull’orologio Wear OS e installa The Machine dalla sezione App sul tuo telefono.
3. Le tue attività arrivano automaticamente dal telefono, senza dover aprire l’app. In attesa delle prime, sull’orologio compare **Aggiornamento…**.
4. Facoltativo: aggiungi il riquadro **Aggiungi un’attività**, il riquadro **Parla**, il riquadro **Attività** e la complicazione **Attività** al quadrante dell’orologio.

## Aggiungi un’attività con la voce

**Aggiungi un’attività** è il primo pulsante nella schermata principale dell’orologio e ha un riquadro dedicato. Premilo, pronuncia l’attività e la tua Machine la aggiungerà, proprio come fa **Nuova attività** nell’app. **Aggiunta** mostra il titolo dell’attività, con l’opzione **Annulla** disponibile per alcuni minuti.

Se il telefono non è nelle vicinanze, l’orologio la conserva e la invia alla tua Machine quando il telefono torna vicino.

## Parla dal vivo al polso

Tocca **Parla** nella schermata principale o nel riquadro **Parla**, oppure imposta The Machine come assistente digitale dell’orologio da avviare tenendo premuto il pulsante, per aprire la funzione Parla completa nella barra laterale. Scorre una per una le attività in **Per te**, legge e modifica le bozze, posticipa le attività, le segna come fatte, aggiunge attività, cerca persone, progetti, riunioni e promesse, ricorda le conversazioni precedenti e supporta i comandi «fallo» e «segnala un bug». Scopri di più in [Parla dal vivo](talk-live.md#on-your-watch).

Quando un’altra app apre The Machine, Parla aspetta che tu tocchi **Parla**.

Apri un’attività sull’orologio e tocca **Parla** per parlarne solo (fino a 10 minuti; la funzione Parla nella barra laterale dura fino a 30 minuti e mostra un conto alla rovescia nell’ultimo minuto).

L’audio usa il microfono e l’altoparlante dell’orologio oppure, se presenti, gli auricolari Bluetooth collegati; il flusso passa dal telefono Android associato. Puoi interromperla parlando. Il microfono dell’orologio è attivo solo quando la modalità è **Dal vivo** e non è disattivato. L’audio non viene mai salvato. Un’attività in corso mantiene attiva la funzione Parla anche a schermo spento; per terminarla, basta salutare.

Se la connessione al telefono si interrompe per qualche istante, sull’orologio compare **Riconnessione…** e la stessa sessione di Parla riprende. Se Parla è già aperta sul computer, l’orologio propone **Termina e inizia qui**.

L’invio vocale segue le stesse regole della tua Machine: l’intera bozza viene letta ad alta voce (destinatari, Cc, Bcc, oggetto, file e testo), l’invio parte solo dopo un sì chiaro, il conto alla rovescia di **Annulla** compare sullo schermo dell’orologio e viene pronunciato, mentre le bozze troppo lunghe aspettano che tu usi lo schermo del telefono o del computer.

## Attività al polso

Aggiungi la complicazione **Attività** al quadrante per vedere quante attività ti aspettano in **Per te**: il numero è lo stesso mostrato in **Per te** nell’app. Tocca la complicazione per aprire l’app sull’orologio. Il riquadro **Attività** mostra i titoli delle prime 3 attività.

Tocca un’attività per leggerne il titolo, il riepilogo in una riga e la scadenza («Scade domani», «Scade gio»), poi tocca **Parla**, **Segna come fatto** o **Posticipa**. Sull’orologio non c’è un pulsante per inviare direttamente: l’invio avviene solo tramite rilettura e conferma con Parla, oppure dal telefono o dal computer.

Per risparmiare batteria, l’orologio non controlla mai la presenza di aggiornamenti a intervalli fissi. Il telefono invia nuove attività quando la tua Machine trasmette un aggiornamento, dopo un’azione e ogni 15 minuti se è associato un orologio, anche quando l’app sul telefono è chiusa. Se apri l’app, il riquadro o la complicazione quando le attività hanno più di 15 minuti, l’orologio chiede al telefono di aggiornarle.

## Registra appunti di una riunione

Tocca **Registra riunione** sull’orologio (o nel riquadro **Parla**). Sullo schermo compare un promemoria che ti invita a informare le persone presenti che la registrazione è attiva. La registrazione inizia solo quando premi **Avvia registrazione**.

Durante la registrazione, l’orologio mostra un timer in tempo reale, il pulsante **Ferma** e un indicatore di attività in corso sul quadrante, fino a un massimo di 2 ore.

L’audio viene trasmesso al telefono in segmenti di 30 secondi. La tua Machine lo trascrive come descritto in [Inserimento vocale](voice-input.md), lo associa alla riunione in calendario che si sovrappone alla registrazione (solo se ce n’è esattamente una) e scrive gli appunti della riunione e le attività successive. Se non c’è una riunione che si sovrappone, gli appunti vengono salvati come tuoi.

L’audio viene eliminato sia dall’orologio sia dal telefono non appena la tua Machine conferma di aver ricevuto ogni segmento. Non viene inviato a terzi, al di fuori del provider di IA configurato per la tua Machine.

## Quando il telefono è lontano

Se il telefono non è nelle vicinanze, sull’orologio compare **Telefono non connesso**. La funzione **Parla** dal vivo richiede il telefono e non si avvia finché non si riconnette. Le azioni come **Aggiungi un’attività**, **Segna come fatto**, **Posticipa** e i segmenti delle riunioni registrate restano in coda sull’orologio e vengono inviati automaticamente quando il telefono si riconnette. Se la tua Machine non è raggiungibile, restano in coda e l’orologio riprova.

Una registrazione in attesa di invio non viene mai eliminata automaticamente. **Registra riunione** la mostra con le opzioni **Invia ora** e **Scarta**.

Tutto ciò che è in attesa è associato alla Machine a cui avevi effettuato l’accesso dal telefono quando l’hai creato. Se ora sul telefono hai effettuato l’accesso a un’altra Machine, l’orologio lo elimina dalla coda e te lo segnala, invece di inviarlo a quella Machine.
