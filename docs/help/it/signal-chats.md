---
title: Chat di Signal
area: connections
summary: Le tue chat e i tuoi gruppi Signal, letti come da un dispositivo collegato al telefono. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: a507ab1e3671faa1
---
## Cosa legge

Le tue chat e i tuoi gruppi, come da un dispositivo collegato al telefono, proprio come Signal Desktop. Signal non invia i messaggi precedenti a un nuovo dispositivo collegato, quindi la lettura inizia dal momento in cui lo colleghi. Un nuovo messaggio arriva alla tua Machine in circa 15 secondi.

Nella [Posta in arrivo](inbox.md), accanto all’ora dei messaggi che invii compaiono dei segni di spunta cerchiati. Uno indica che il messaggio è stato inviato, due che è stato consegnato e due segni pieni che è stato letto. In un gruppo, queste conferme possono arrivare da un solo membro. Signal invia le conferme di lettura solo se entrambe le persone le hanno attivate.

Le foto, i messaggi vocali e i file vengono indicati per tipo ("Ha inviato una foto"), ma il loro contenuto non viene mostrato. I contenuti multimediali visualizzabili una sola volta non vengono conservati. Le modifiche e le eliminazioni rispecchiano quelle sul telefono, mentre i messaggi effimeri vengono rimossi dalla tua Machine allo scadere del timer.

Storie, chiamate e Note personali vengono ignorate. Non viene contrassegnato nulla come letto.

## Cosa può inviare

Invia un testo in una chat esistente. Quando scrivi nella conversazione, il messaggio viene inviato senza citazione. Una bozza di attività cita il messaggio originale solo se qualcun altro ha scritto nella stessa chat nel frattempo. I messaggi vengono inviati uno alla volta, con una pausa tra l’uno e l’altro.

Se un’attività è arrivata via email ma parli con quella persona su Signal, dillo nella chat dell’attività. La Machine trova la chat esistente con quella persona e passa la bozza a Signal, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

Le reazioni vengono visualizzate sul messaggio. Passaci sopra con il cursore oppure tienilo premuto per reagire dal tuo account Signal collegato. Seleziona di nuovo la stessa emoji per rimuoverla, oppure scegline un’altra per sostituirla.

## Collegala

1. Nella dashboard, apri **Connessioni**, poi **Chat** e seleziona Chat di Signal.
2. Sul telefono, apri Signal, vai in Impostazioni, **Dispositivi collegati**, **Collega nuovo dispositivo** e scansiona il codice.

Per scansionare il codice serve un secondo schermo: Signal collega un dispositivo solo tramite codice QR. In alternativa, esegui `assistant connect signal` in un terminale e scansiona il codice che appare.

La tua Machine conserva al suo interno le chiavi del dispositivo collegato. Non lasciano mai la tua Machine.

## Quando smette di funzionare

Usa signal-cli, un client Signal non ufficiale. La tua Machine scarica una release fissata e ne verifica il checksum prima di eseguirla. Signal può smettere di accettarla in qualsiasi momento.

- **Signal ha scollegato questa Machine**: l’hai rimossa dal telefono oppure Signal ha interrotto il collegamento. Premi **Riconnetti** in **Connessioni** e scansiona un nuovo codice.
- **Aggiorna The Machine per Signal**: Signal non accetta più il client Signal di questa Machine. Aggiorna The Machine.

## Rimuovila

Apri **Connessioni**, seleziona Chat di Signal, poi **Dettagli** e **Disconnetti**. La tua Machine elimina le chiavi e i dati conservati per Signal. Poi rimuovila anche dal telefono: apri Signal, vai in Impostazioni, seleziona **Dispositivi collegati**, tocca The Machine e scollegala.
