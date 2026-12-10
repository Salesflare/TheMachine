---
title: App per smartwatch Wear OS
area: getting-started
summary: Aggiungi un’attività con la voce, parla con The Machine, gestisci le tue attività e registra le note delle riunioni dal tuo smartwatch Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: c64e342e47a0ec33
---
L’app complementare per Wear OS è inclusa in [The Machine per Android](mobile-app.md) su Google Play (Wear OS 4 e versioni successive). Usa l’accesso già attivo sul telefono Android abbinato: non serve abbinare o accedere di nuovo dallo smartwatch.

Lo smartwatch non conserva mai l’indirizzo della tua Machine, i cookie o le credenziali. Ogni richiesta passa dallo smartwatch all’app sul telefono tramite Wearable Data Layer di Google; il telefono comunica con la tua Machine.

## Configurazione

1. Installa The Machine sul tuo telefono Android da Google Play e accedi.
2. Apri Google Play sullo smartwatch Wear OS e installa The Machine da App sul telefono.
3. Le tue attività arrivano automaticamente dal telefono, senza dover aprire l’app. Finché non ne arriva nessuna, sullo smartwatch compare **Aggiornamento…**.
4. Facoltativamente, aggiungi il riquadro **Aggiungi un’attività**, il riquadro **Parla**, il riquadro **Attività** e la complicazione **Attività** al quadrante.

## Aggiungi un’attività con la voce

**Aggiungi un’attività** è il primo pulsante nella schermata principale dello smartwatch e ha un riquadro dedicato. Premilo e dì cosa c’è da fare: lo smartwatch inizia subito ad ascoltare e, quando smetti di parlare, la tua Machine aggiunge ciò che hai detto come attività, proprio come fa **Nuova attività** nell’app. **Aggiunta** mostra il titolo. Per alcuni minuti, **Annulla** la rimuove come se non fosse mai stata aggiunta. Per scrivere, premi **Tastiera**. Al primo utilizzo, lo smartwatch chiede l’autorizzazione per il microfono.

Se il telefono non è nelle vicinanze, l’attività resta sullo smartwatch e viene inviata alla tua Machine quando il telefono torna a connettersi.

## Parla dal polso, in tempo reale

Tocca **Parla** nella schermata principale o nel riquadro **Parla**, oppure imposta The Machine come assistente digitale da avviare tenendo premuto il pulsante dello smartwatch, per aprire la funzione Parla completa dalla barra laterale. Scorre **Per te** un’attività alla volta, legge e modifica le bozze, posticipa le attività, le segna come completate, aggiunge attività, cerca persone, progetti, riunioni e promesse, ricorda le conversazioni precedenti e supporta i comandi «fallo» e «segnala un bug». Scopri di più in [Parla dal vivo](talk-live.md#on-your-watch).

Quando un’altra app apre The Machine, Parla aspetta che tocchi **Parla**.

Apri un’attività sullo smartwatch e tocca **Parla** per parlarne solo con la tua assistente (fino a 10 minuti; Parla dalla barra laterale dura fino a 30 minuti e mostra un conto alla rovescia nell’ultimo minuto).

L’audio usa il microfono e l’altoparlante dello smartwatch oppure, se collegati, gli auricolari Bluetooth. Viene trasmesso tramite il telefono Android abbinato. Puoi interrompere la conversazione parlando. Il microfono dello smartwatch è attivo solo quando **Dal vivo** è attivo e l’audio non è disattivato; l’audio non viene mai salvato. Un’attività in corso permette a Parla di continuare anche con lo schermo spento. Per terminare, basta salutare.

Se la connessione al telefono si interrompe per qualche istante, sullo smartwatch compare **Riconnessione…** e la stessa conversazione riprende. Se Parla è già aperto sul computer, lo smartwatch propone **Termina e avvia qui**.

L’invio vocale segue le stesse regole della tua Machine: l’intera bozza viene letta ad alta voce (destinatari, Cc, Ccn, oggetto, file e testo), l’invio avviene solo dopo un sì chiaro, **Annulla** mostra un conto alla rovescia sullo schermo dello smartwatch e a voce, e le bozze troppo lunghe aspettano che tu usi lo schermo del telefono o del computer.

Lo smartwatch non mostra le bozze e non le segna come lette. Puoi leggerle sul telefono o sul computer.

## Attività al polso

Aggiungi la complicazione **Attività** al quadrante per vedere quante attività ti aspettano in **Per te**: è lo stesso numero che compare in **Per te** nell’app. Toccala per aprire l’app sullo smartwatch. Il riquadro **Attività** mostra i titoli delle prime 3 attività, mentre l’app sullo smartwatch elenca tutte le attività in **Per te**, nello stesso ordine dell’app. Le richieste dalla tua Fleet e le attività oltre le prime 100 restano sul telefono; in fondo all’elenco è indicato quante sono.

Tocca un’attività per leggerne il titolo, il riepilogo di una riga e la scadenza («Scade domani», «Scade gio»), poi tocca **Parla**, **Segna come fatto** o **Posticipa**. Sullo smartwatch non c’è un pulsante per inviare direttamente: l’invio avviene solo tramite la lettura e la conferma di Parla, oppure dal telefono o dal computer.

Per risparmiare batteria, lo smartwatch non controlla mai gli aggiornamenti a intervalli regolari. Il telefono invia le attività aggiornate quando la tua Machine manda un aggiornamento, dopo un’azione e ogni 15 minuti quando uno smartwatch è abbinato, anche se l’app sul telefono è chiusa. Se apri l’app, il riquadro o la complicazione e le attività risalgono a più di 15 minuti prima, lo smartwatch chiede al telefono di aggiornarle.

## Registra le note di una riunione

Tocca **Registra riunione** sullo smartwatch o nel riquadro **Parla**. Sullo schermo compare un promemoria per avvisare le persone presenti che la registrazione è attiva. La registrazione inizia solo quando premi **Avvia registrazione**.

Durante la registrazione, lo smartwatch mostra un timer aggiornato, i pulsanti **Metti in pausa** e **Ferma** e un indicatore sul quadrante. Puoi registrare fino a 2 ore. **Metti in pausa** disattiva il microfono e ferma il timer. **Riprendi** continua la stessa registrazione.

L’audio viene trasmesso al telefono in clip di 30 secondi. La tua Machine lo trascrive come per l’[input vocale](voice-input.md), lo abbina alla riunione di calendario che coincide con la registrazione, solo se ce n’è una sola, e scrive le note della riunione e le attività di follow-up. Se non c’è nessuna riunione che coincide, le note vengono salvate come tue.

Quando le note sono pronte, sul telefono e sullo smartwatch compare **Note pronte** e un’attività **Note dalla registrazione delle 14:02** (o **Note da** seguito dal nome della riunione) le apre. Un’attività successiva di cui nessun’altra persona si è occupata è assegnata a te.

L’audio viene eliminato dallo smartwatch e dal telefono appena la tua Machine conferma di aver ricevuto ogni clip. Nulla viene inviato a terze parti, al di fuori del provider di IA configurato per la tua Machine.

## Se il telefono non è vicino

Se il telefono non è nelle vicinanze, sullo smartwatch compare **Telefono non connesso**. Per usare **Parla** dal vivo serve il telefono: la funzione non si avvia finché non si riconnette. Azioni come **Aggiungi un’attività**, **Segna come fatto**, **Posticipa** e le clip delle riunioni registrate restano in coda sullo smartwatch e vengono inviate automaticamente quando il telefono si riconnette. Se non è possibile raggiungere la tua Machine, restano in coda e verranno inviate di nuovo più tardi.

Una registrazione in attesa di invio non viene mai eliminata automaticamente. In **Registra riunione** compare nell’elenco con le opzioni **Invia ora** e **Scarta**.

Tutto ciò che è in attesa appartiene alla Machine a cui era connesso il telefono quando l’hai creato. Se ora il telefono è connesso a un’altra Machine, lo smartwatch lo elimina e te lo segnala, invece di inviarlo a quella Machine.
