---
title: Chat di Signal
area: connections
summary: Le tue chat e i tuoi gruppi Signal, letti come dispositivo collegato al tuo telefono. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, machine/chat_stores/signal_store.py, machine/sending/signal_send.py
keywords: Signal, linked device, QR code
translated: 79a5eb335203c5b4
---
## Cosa legge

Le tue chat e i tuoi gruppi, come dispositivo collegato al tuo telefono, proprio come Signal Desktop. Signal non invia i messaggi precedenti ai nuovi dispositivi collegati, quindi la tua Machine inizia a leggere dal momento in cui la colleghi. Un nuovo messaggio arriva sulla tua Machine entro circa 15 secondi.

Nella [Posta in arrivo](inbox.md), accanto all’ora dei messaggi che invii compaiono delle spunte cerchiate. Una spunta indica che il messaggio è stato inviato, due che è stato consegnato e due spunte piene che è stato letto. In un gruppo, queste conferme possono provenire da un solo membro. Signal condivide le conferme di lettura solo se entrambi le hanno attivate.

Le foto, i messaggi vocali e i file vengono indicati per tipo ("Ha inviato una foto"), senza mostrarne mai il contenuto. I contenuti multimediali visualizzabili una sola volta non vengono conservati. Le modifiche e le eliminazioni seguono quelle avvenute sul tuo telefono, mentre i messaggi effimeri scompaiono dalla tua Machine allo scadere del timer.

Le chat vengono identificate con il nome della persona o del gruppo. Se Signal recupera il nome in un secondo momento, questo compare anche nei messaggi precedenti.

Chi viene menzionato in un gruppo appare con "@" e il proprio nome, oppure con il proprio numero se nella chat non è stato assegnato un nome.

Le Storie, le chiamate e le Note personali vengono ignorate. Nessun messaggio viene contrassegnato come letto.

## Cosa può inviare

Puoi inviare un testo in una chat esistente. Se scrivi nella conversazione, il messaggio viene inviato senza citazione. Una bozza di attività cita il messaggio originale solo se, nel frattempo, qualcun altro ha scritto nella stessa chat. Gli invii avvengono uno alla volta, con una pausa tra l’uno e l’altro.

Se un’attività arriva via email ma parli con quella persona su Signal, dillo nella chat dell’attività. La tua Machine trova la chat esistente con quella persona e imposta Signal come app per la bozza, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

Le reazioni compaiono sul messaggio. Passaci sopra con il puntatore oppure tienilo premuto per reagire dal tuo account Signal collegato. Seleziona di nuovo la stessa emoji per rimuoverla oppure scegline un’altra per sostituirla.

## Collega Signal

1. Nella dashboard, apri **Connessioni**, poi **Chat** e seleziona Chat di Signal.
2. Sul telefono, apri Signal, vai su Impostazioni, **Dispositivi collegati**, **Collega un nuovo dispositivo** e scansiona il codice.

Per scansionare il codice serve un secondo schermo: Signal collega un dispositivo solo tramite codice QR. In alternativa, esegui `assistant connect signal` in un terminale e scansiona il codice che appare.

La tua Machine conserva al suo interno le chiavi del dispositivo collegato. Non escono mai dalla tua Machine.

## Se smette di funzionare

Usa signal-cli, un client Signal non ufficiale. La tua Machine scarica una release bloccata su una versione specifica e ne verifica il checksum prima di avviarla. Signal può smettere di accettarla in qualsiasi momento.

- **Signal ha scollegato questa Machine**: l’hai rimossa dal telefono oppure Signal ha interrotto il collegamento. Premi **Riconnetti** in **Connessioni** e scansiona un nuovo codice.
- **Aggiorna The Machine per Signal**: Signal non accetta più il client Signal di questa Machine. Aggiorna The Machine.

## Rimuovi Signal

Apri **Connessioni**, seleziona Chat di Signal, poi **Dettagli** e **Disconnetti**. La tua Machine elimina le chiavi e i dati conservati per Signal. Rimuovila anche dal telefono: apri Signal, vai su Impostazioni, tocca **Dispositivi collegati**, seleziona The Machine e scollegala.
