---
title: App per Wear OS
area: getting-started
summary: Aggiungi attività con la voce, ricevi risposte immediate, parla con The Machine, gestisci le tue attività e registra le note delle riunioni dal tuo orologio Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 7228394e3f878ea0
---
L’app companion per Wear OS è inclusa in [The Machine per Android](mobile-app.md) su Google Play (Wear OS 4 e versioni successive). Usa l’accesso già configurato sul telefono Android associato, senza dover associare o accedere separatamente dall’orologio.

L’orologio non conserva mai l’indirizzo della tua Machine, i cookie o le credenziali. Ogni richiesta passa dall’orologio all’app del telefono tramite Wearable Data Layer di Google, poi il telefono comunica con la tua Machine.

## Configurazione

1. Installa The Machine sul tuo telefono Android da Google Play e accedi.
2. Apri Google Play sul tuo orologio Wear OS e installa The Machine dalla sezione App sul telefono.
3. Le tue attività arrivano automaticamente dal telefono, senza dover aprire l’app. Finché non ne arriva nessuna, sull’orologio appare **Aggiornamento…**.
4. Facoltativo: aggiungi le schede **Aggiungi un’attività**, **Parla** e **Attività**, e la complicazione **Attività** al quadrante.

## Aggiungi un’attività con la voce

**Aggiungi un’attività** è il primo pulsante nella schermata principale dell’orologio e ha una scheda dedicata. Premilo e dì cosa c’è da fare: l’orologio inizia subito ad ascoltare e, quando smetti di parlare, la tua Machine aggiunge l’attività, proprio come fa **Nuova attività** nell’app. **Aggiunta** mostra il titolo. Per alcuni minuti, **Annulla** la rimuove come se non fosse mai stata aggiunta. Per scrivere, premi **Tastiera**. Al primo utilizzo, l’orologio chiede l’autorizzazione per usare il microfono.

Se il telefono non è nelle vicinanze, l’orologio la conserva e la invia alla tua Machine quando il telefono torna disponibile.

## Risposte immediate

Imposta The Machine come app assistente digitale dell’orologio da avviare con una pressione prolungata, poi tieni premuto e fai una domanda. Alcune richieste comuni ricevono una risposta in circa un secondo, usando le attività e le riunioni già presenti sull’orologio, senza chiamare l’IA:

- «Cosa c’è nella mia lista?»: quante attività ci sono in **Per te** e le prime tre.
- «Qual è la prossima?»: la prima attività in **Per te**.
- «C’è qualcosa di urgente?»: le attività in scadenza oggi o già scadute.
- «Quando ho la prossima riunione?»: la prossima riunione nelle 24 ore successive e il suo orario.
- «Aggiungi … alla mia lista» o «Ricordami di …»: aggiunge un’attività, proprio come **Aggiungi un’attività**.

L’orologio riconosce queste richieste nella lingua che usa. Tocca un’attività nella risposta per aprirla oppure premi **Parla** per continuare. Qualsiasi altra richiesta avvia subito **Parla**, così puoi ripeterla lì. Se pronunci le stesse richieste con **Aggiungi un’attività**, ricevi una risposta invece di creare un’attività.

## Parla dal polso

Tocca **Parla** nella schermata principale o nella scheda **Parla**, oppure chiedi qualcos’altro all’assistente con una pressione prolungata, per avviare la modalità **Parla** completa nella barra laterale. Scorre le attività in **Per te** una alla volta, legge e modifica le bozze, posticipa le attività, le segna come fatte, aggiunge attività, cerca persone, progetti, riunioni e promesse, ricorda le conversazioni precedenti e supporta le richieste «fallo» e «segnala un bug». Consulta [Parla dal vivo](talk-live.md#on-your-watch).

Quando un’altra app apre The Machine, **Parla** resta in attesa finché non tocchi **Parla**.

Apri un’attività sull’orologio e tocca **Parla** per parlarne soltanto (fino a 10 minuti; la modalità **Parla** nella barra laterale dura fino a 30 minuti e mostra un conto alla rovescia nell’ultimo minuto).

L’audio usa il microfono e l’altoparlante dell’orologio oppure, se collegati, gli auricolari Bluetooth. Viene trasmesso tramite il telefono Android associato. Puoi interrompere la conversazione parlando. Il microfono dell’orologio è attivo solo quando **Dal vivo** è attivo e l’audio non è disattivato. L’audio non viene mai salvato. Un’attività in corso mantiene **Parla** attiva anche a schermo spento, e salutare termina la conversazione.

Se il collegamento al telefono si interrompe per qualche istante, sull’orologio appare **Riconnessione…** e la stessa conversazione riprende. Se **Parla** è già aperta sul computer, l’orologio propone **Termina e inizia qui**.

L’invio vocale segue le stesse regole della tua Machine: l’intera bozza viene letta ad alta voce (destinatari, Cc, Ccn, oggetto, file e testo), l’invio avviene solo dopo un sì chiaro, **Annulla** mostra un conto alla rovescia sullo schermo dell’orologio e a voce, e le bozze troppo lunghe restano in attesa sul telefono o sul computer.

L’orologio non mostra le bozze e non le segna come lette. Puoi leggerle dal telefono o dal computer.

## Attività dal polso

Aggiungi la complicazione **Attività** al quadrante per vedere quante attività ci sono in **Per te**: il numero è lo stesso che appare in **Per te** nell’app. Toccala per aprire l’app sull’orologio. La scheda **Attività** mostra i titoli delle prime 3 attività, mentre l’app sull’orologio elenca tutte le attività in **Per te**, nello stesso ordine dell’app. Le richieste dalla tua Fleet e le attività oltre le prime 100 restano sul telefono. In fondo alla lista trovi il numero di attività escluse.

Tocca un’attività per leggerne il titolo, il riepilogo di una riga e la scadenza («Scade domani», «Scade gio.»), poi tocca **Parla**, **Segna come fatto** o **Posticipa**. Sull’orologio non c’è un pulsante per inviare direttamente: puoi inviare solo tramite la rilettura e la conferma di **Parla**, oppure dal telefono o dal computer.

Per risparmiare batteria, l’orologio non controlla gli aggiornamenti a intervalli fissi. Il telefono invia le attività aggiornate quando la tua Machine manda un aggiornamento, dopo un’azione e ogni 15 minuti se c’è un orologio associato, anche con l’app del telefono chiusa. Se apri l’app, la scheda o la complicazione sull’orologio e le attività risalgono a più di 15 minuti prima, il telefono riceve una richiesta di aggiornamento.

## Registra le note di una riunione

Tocca **Registra riunione** sull’orologio o nella scheda **Parla**. Sullo schermo appare un promemoria per avvisare le persone presenti che la registrazione è attiva. La registrazione inizia solo quando premi **Avvia registrazione**.

Durante la registrazione, l’orologio mostra un timer in tempo reale, i pulsanti **Metti in pausa** e **Ferma** e un indicatore persistente sul quadrante. Puoi registrare fino a 2 ore. **Metti in pausa** spegne il microfono e ferma il timer. **Riprendi** continua la stessa registrazione.

L’audio viene trasmesso al telefono in clip di 30 secondi. La tua Machine lo trascrive come descritto in [Inserimento vocale](voice-input.md), lo associa alla riunione in calendario con cui si sovrappone (solo se ce n’è una sola) e crea le note della riunione e le attività da svolgere. Se non c’è una sola riunione corrispondente, le note vengono salvate come tue.

Quando le note sono pronte, sul telefono e sull’orologio appare **Note pronte** e si apre l’attività **Note dalla registrazione delle 14:02** (oppure **Note da** seguito dal nome della riunione). Un’azione successiva che nessun’altra persona ha preso in carico è assegnata a te.

L’audio viene eliminato sia dall’orologio sia dal telefono non appena la tua Machine conferma di aver ricevuto ogni clip. Nessun dato viene inviato a terzi, tranne che al provider IA configurato sulla tua Machine.

## Quando il telefono non è vicino

Se il telefono non è nelle vicinanze, sull’orologio appare **Telefono non connesso**. Per usare **Parla** dal vivo serve il telefono, quindi la modalità non si avvia finché il collegamento non viene ripristinato. Le azioni come **Aggiungi un’attività**, **Segna come fatto**, **Posticipa** e le clip delle riunioni registrate restano in attesa sull’orologio e vengono inviate automaticamente quando il telefono si ricollega. Se non è possibile raggiungere la tua Machine, restano in attesa e verranno inviate di nuovo.

Una registrazione in attesa di invio non viene mai eliminata automaticamente. In **Registra riunione** la trovi con le opzioni **Invia ora** e **Scarta**.

Tutto ciò che è in attesa viene inviato alla Machine a cui era connesso il telefono quando l’hai creato. Se nel frattempo il telefono è stato connesso a un’altra Machine, l’orologio lo elimina e ti avvisa, invece di inviarlo a quella Machine.
