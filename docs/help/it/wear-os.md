---
title: App per smartwatch Wear OS
area: getting-started
summary: Aggiungi un’attività con la voce, parla con The Machine, gestisci le tue attività e registra le note delle riunioni dal tuo smartwatch Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 1d880e7630d95f5a
---
L’app complementare per Wear OS è inclusa in [The Machine per Android](mobile-app.md) su Google Play (Wear OS 4 e versioni successive). Usa l’accesso già attivo sul telefono Android associato, senza bisogno di un nuovo abbinamento o di accedere dallo smartwatch.

Lo smartwatch non conserva mai l’indirizzo della tua Machine, i cookie o le credenziali. Ogni richiesta passa dallo smartwatch all’app sul telefono tramite Wearable Data Layer di Google, poi il telefono comunica con la tua Machine.

## Configurazione

1. Installa The Machine sul tuo telefono Android da Google Play e accedi.
2. Apri Google Play sullo smartwatch Wear OS e installa The Machine da App sul tuo telefono.
3. Le tue attività arrivano automaticamente dal telefono, senza che tu debba aprire l’app. Finché non ne arriva una, sullo smartwatch compare **Aggiornamento…**.
4. Facoltativo: aggiungi il riquadro **Aggiungi un’attività**, il riquadro **Parla**, il riquadro **Attività** e la complicazione **Attività** al quadrante.

## Aggiungi un’attività con la voce

**Aggiungi un’attività** è il primo pulsante nella schermata principale dello smartwatch e ha un riquadro dedicato. Premilo e di’ cosa c’è da fare: lo smartwatch ascolta subito e, quando smetti di parlare, la tua Machine la aggiunge come attività, proprio come fa **Nuova attività** nell’app. **Aggiunta** mostra il titolo. Per qualche minuto, puoi premere **Annulla** per rimuoverla come se non fosse mai stata aggiunta. Per digitare, premi **Tastiera**. Al primo utilizzo, lo smartwatch chiede il permesso di usare il microfono.

Se il telefono non è nelle vicinanze, l’attività resta sullo smartwatch e viene inviata alla tua Machine quando il telefono torna disponibile.

## Parla in tempo reale al polso

Tocca **Parla** nella schermata principale o nel riquadro **Parla**, oppure imposta The Machine come assistente digitale dello smartwatch da avviare con una pressione prolungata, per aprire la funzione Parla completa nella barra laterale. Esamina **Per te** una voce alla volta, legge e modifica le bozze, posticipa le attività, le segna come completate, aggiunge attività, cerca persone, progetti, riunioni e promesse, ricorda le conversazioni precedenti e supporta i comandi «fallo» e «segnala un bug». Scopri di più in [Parla dal vivo](talk-live.md#on-your-watch).

Se un’altra app apre The Machine, Parla resta in attesa finché non tocchi **Parla**.

Apri un’attività sullo smartwatch e tocca **Parla** per parlarne direttamente, senza altri argomenti (fino a 10 minuti; Parla nella barra laterale dura fino a 30 minuti e mostra un conto alla rovescia nell’ultimo minuto).

L’audio usa il microfono e l’altoparlante dello smartwatch oppure, se presenti, gli auricolari Bluetooth collegati. Il flusso passa dal telefono Android associato. Puoi interrompere parlando. Il microfono dello smartwatch è attivo solo quando **Dal vivo** è attivo e l’audio non è disattivato. L’audio non viene mai salvato. Un’attività in corso mantiene Parla attivo anche a schermo spento; per terminare, saluta.

Se per un momento si interrompe il collegamento al telefono, sullo smartwatch compare **Riconnessione…** e la stessa conversazione riprende. Se Parla è già aperto sul computer, lo smartwatch propone **Termina e avvia qui**.

L’invio con la voce segue le stesse regole della tua Machine: la bozza completa viene letta ad alta voce (destinatari, Cc, Bcc, oggetto, file e testo); per inviare serve un sì esplicito; il conto alla rovescia di **Annulla** compare sullo smartwatch e viene comunicato a voce; le bozze troppo lunghe restano in attesa dello schermo del telefono o del computer.

## Attività al polso

Aggiungi la complicazione **Attività** al quadrante per vedere quante attività ti aspettano in **Per te**: il numero è lo stesso che trovi in **Per te** nell’app. Tocca la complicazione per aprire l’app sullo smartwatch. Il riquadro **Attività** mostra i primi 3 titoli, mentre l’app sullo smartwatch elenca tutte le attività di **Per te** nell’ordine dell’app. Le richieste dalla tua Fleet e le attività oltre le prime 100 restano sul telefono; in fondo all’elenco trovi il numero totale.

Tocca un’attività per leggerne il titolo, il riepilogo di una riga e la scadenza («Scade domani», «Scade gio»). Poi tocca **Parla**, **Segna come fatto** o **Posticipa**. Sullo smartwatch non c’è un pulsante per inviare direttamente: l’invio avviene solo dopo la lettura e la conferma con Parla, oppure dal telefono o dal computer.

Per risparmiare batteria, lo smartwatch non controlla gli aggiornamenti a intervalli fissi. Il telefono invia le attività aggiornate quando la tua Machine manda un aggiornamento, dopo un’azione e ogni 15 minuti mentre uno smartwatch è associato, anche se l’app sul telefono è chiusa. Se apri l’app, il riquadro o la complicazione e le attività sono più vecchie, il telefono riceve una richiesta di aggiornamento.

## Registra le note di una riunione

Tocca **Registra riunione** sullo smartwatch o nel riquadro **Parla**. Sullo schermo compare un promemoria per avvisare le persone presenti che la registrazione è attiva. La registrazione inizia solo quando premi **Avvia registrazione**.

Durante la registrazione, lo smartwatch mostra un timer in tempo reale, il pulsante **Ferma** e un indicatore di attività sul quadrante. La registrazione può durare fino a 2 ore.

L’audio viene trasmesso al telefono in clip di 30 secondi. La tua Machine lo trascrive come descritto in [Inserimento vocale](voice-input.md), lo abbina alla riunione di calendario che si sovrappone alla registrazione, solo se ce n’è una sola, e crea le note della riunione e le attività di follow-up. Se non c’è una riunione corrispondente, le note vengono salvate come tue.

Quando le note sono pronte, sul telefono e sullo smartwatch compare **Note pronte**. Un’attività chiamata **Note dalla registrazione delle 14:02** (o **Note da** seguito dal nome della riunione) apre le note. Il passaggio successivo che nessun altro ha preso in carico diventa tuo.

L’audio viene eliminato sia dallo smartwatch sia dal telefono appena la tua Machine conferma di aver ricevuto ogni clip. Non viene inviato a terzi, al di fuori del provider IA configurato per la tua Machine.

## Quando il telefono non è vicino

Se il telefono non è nelle vicinanze, sullo smartwatch compare **Telefono non connesso**. **Parla** in tempo reale richiede il telefono e non si avvia finché non si riconnette. Azioni come **Aggiungi un’attività**, **Segna come fatto**, **Posticipa** e le clip registrate della riunione restano in coda sullo smartwatch e vengono inviate automaticamente quando il telefono si riconnette. Se non è possibile raggiungere la tua Machine, restano in coda e il sistema riprova.

Una registrazione in attesa di invio non viene mai eliminata automaticamente. In **Registra riunione** trovi la registrazione con le opzioni **Invia ora** e **Scarta**.

Tutto ciò che è in attesa appartiene alla Machine a cui era collegato il telefono quando l’hai creato. Se ora il telefono è collegato a un’altra Machine, lo smartwatch elimina l’elemento e te lo segnala, invece di inviarlo all’altra Machine.
