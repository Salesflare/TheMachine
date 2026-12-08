---
title: App per smartwatch Wear OS
area: getting-started
summary: Aggiungi un’attività a voce, parla con The Machine, gestisci le tue attività e registra le note delle riunioni dal tuo smartwatch Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 0ded254bdf414e00
---
L’app complementare per Wear OS è inclusa in [The Machine per Android](mobile-app.md) su Google Play (Wear OS 4 e versioni successive). Usa l’accesso già configurato sul tuo telefono Android associato, senza bisogno di associare o accedere separatamente dallo smartwatch.

Lo smartwatch non memorizza mai l’indirizzo della tua Machine, i cookie o le credenziali. Ogni richiesta passa dallo smartwatch all’app sul telefono tramite Google Wearable Data Layer, poi il telefono comunica con la tua Machine.

## Configurazione

1. Installa The Machine sul tuo telefono Android da Google Play e accedi.
2. Apri Google Play sullo smartwatch Wear OS e installa The Machine dalla sezione App sul telefono.
3. Le tue attività vengono trasferite automaticamente dal telefono, senza bisogno di aprire l’app. Finché non arriva la prima attività, sullo smartwatch compare **Aggiornamento…**.
4. Facoltativo: aggiungi i riquadri **Aggiungi un’attività**, **Parla** e **Attività**, e la complicazione **Attività** al quadrante.

## Aggiungi un’attività a voce

**Aggiungi un’attività** è il primo pulsante nella schermata principale dello smartwatch ed è disponibile anche come riquadro. Premilo e di’ cosa c’è da fare: lo smartwatch inizia subito ad ascoltare e, quando smetti di parlare, la tua Machine aggiunge l’attività, come fa **Nuova attività** nell’app. **Aggiunta** mostra il titolo, con l’opzione **Annulla** disponibile per alcuni minuti. Per scrivere, premi **Tastiera**. Al primo utilizzo, lo smartwatch chiede l’autorizzazione per usare il microfono.

Se il telefono non è nelle vicinanze, l’attività resta sullo smartwatch e viene inviata alla tua Machine quando il telefono torna disponibile.

## Parla dal polso in tempo reale

Tocca **Parla** nella schermata principale o nel riquadro **Parla**, oppure imposta The Machine come app assistente digitale da avviare tenendo premuto il pulsante dello smartwatch, per aprire la funzione Parla completa della barra laterale. La funzione scorre **Per te** una voce alla volta, legge e modifica le bozze, posticipa le attività, le segna come completate, aggiunge attività, cerca persone, progetti, riunioni e promesse, ricorda le conversazioni precedenti e supporta i comandi «fallo» e «segnala un bug». Scopri di più in [Parla dal vivo](talk-live.md#on-your-watch).

Se un’altra app apre The Machine, Parla resta in attesa finché non tocchi **Parla**.

Apri un’attività sullo smartwatch e tocca **Parla** per parlarne soltanto (fino a 10 minuti; Parla nella barra laterale dura fino a 30 minuti e mostra un conto alla rovescia nell’ultimo minuto).

L’audio usa il microfono e l’altoparlante dello smartwatch oppure, se connessi, gli auricolari Bluetooth, e passa dal telefono Android associato. Puoi interrompere parlando. Il microfono dello smartwatch è attivo solo quando **Dal vivo** è attivo e l’audio non è disattivato. L’audio non viene mai memorizzato. Un’attività in corso mantiene Parla attiva a schermo spento; per terminare, basta salutare.

Se il collegamento al telefono si interrompe per qualche istante, sullo smartwatch compare **Riconnessione…** e la stessa conversazione riprende. Se Parla è già aperta sul computer, lo smartwatch propone **Termina e avvia qui**.

L’invio a voce segue le stesse regole della tua Machine: l’intera bozza viene letta ad alta voce (destinatari, Cc, Bcc, oggetto, file e testo); per inviarla serve un sì esplicito. Il conto alla rovescia di **Annulla** è visibile sullo schermo dello smartwatch e viene letto a voce. Le bozze troppo lunghe restano in attesa sullo schermo del telefono o del computer.

## Attività al polso

Aggiungi la complicazione **Attività** al quadrante per vedere quante attività ti aspettano in **Per te**: il numero è lo stesso mostrato in **Per te** nell’app. Toccala per aprire l’app sullo smartwatch. Il riquadro **Attività** mostra i primi 3 titoli, mentre l’app sullo smartwatch elenca tutte le voci di **Per te** nell’ordine dell’app. Le richieste dalla tua Fleet e le attività oltre le prime 100 restano sul telefono; in fondo all’elenco viene indicato quante sono.

Tocca un’attività per leggerne il titolo, il riepilogo di una riga e la scadenza («Scade domani», «Scade gio»), poi tocca **Parla**, **Segna come completata** o **Posticipa**. Sullo smartwatch non c’è un pulsante per inviare direttamente: puoi inviare solo dopo che Parla ha letto il contenuto e ha ricevuto conferma, oppure dal telefono o dal computer.

Per risparmiare batteria, lo smartwatch non controlla mai la presenza di aggiornamenti a intervalli regolari. Il telefono invia le attività aggiornate quando la tua Machine manda un aggiornamento, dopo un’azione e ogni 15 minuti se uno smartwatch è associato, anche quando l’app sul telefono è chiusa. Se apri l’app, il riquadro o la complicazione e le attività risalgono a più di 15 minuti prima, viene chiesto al telefono di aggiornarle.

## Registra le note di una riunione

Tocca **Registra riunione** sullo smartwatch o nel riquadro **Parla**. Sullo schermo compare un promemoria per avvisare le persone presenti che la registrazione è attiva. La registrazione inizia solo quando premi **Avvia registrazione**.

Durante la registrazione, sullo smartwatch compaiono un timer aggiornato in tempo reale, il pulsante **Ferma** e un indicatore di attività sul quadrante. La registrazione può durare fino a 2 ore.

L’audio viene trasmesso al telefono in clip di 30 secondi. La tua Machine lo trascrive come per [l’input vocale](voice-input.md), lo abbina alla riunione in calendario che si sovrappone alla registrazione (solo se ce n’è una sola) e crea le note della riunione e le attività di follow-up. Se non c’è nessuna riunione che si sovrappone, le note vengono salvate come tue.

Quando le note sono pronte, sul telefono e sullo smartwatch compare **Note pronte** e un’attività, **Note dalla registrazione delle 14:02** (o **Note da** seguito dal nome della riunione), apre le note. Se c’è un passaggio successivo di cui nessun altro si è fatto carico, spetta a te.

L’audio viene eliminato dallo smartwatch e dal telefono non appena la tua Machine conferma di aver ricevuto ogni clip. Non viene inviato a terze parti, a eccezione del provider IA configurato per la tua Machine.

## Se il telefono non è disponibile

Se il telefono non è nelle vicinanze, sullo smartwatch compare **Telefono non connesso**. **Parla** in tempo reale richiede il telefono e non si avvia finché il collegamento non viene ripristinato. Azioni come **Aggiungi un’attività**, **Segna come completata**, **Posticipa** e le clip registrate delle riunioni restano in coda sullo smartwatch e vengono inviate automaticamente quando il telefono si riconnette. Se la tua Machine non è raggiungibile, restano in coda e il tentativo viene ripetuto.

Una registrazione in attesa di invio non viene mai eliminata automaticamente. In **Registra riunione** puoi selezionarla e scegliere **Invia ora** o **Scarta**.

Tutto ciò che è in coda appartiene alla Machine a cui era collegato il telefono quando l’hai creato. Se ora il telefono è collegato a un’altra Machine, lo smartwatch elimina il contenuto e te lo segnala, invece di inviarlo a quella Machine.
