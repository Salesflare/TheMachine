---
title: Chat di Signal
area: connections
summary: Le tue chat e i tuoi gruppi di Signal, letti come dispositivo collegato al tuo telefono. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: eaba119bc76f2a75
---
## Cosa legge

Le tue chat e i tuoi gruppi, come dispositivo collegato al tuo telefono, proprio come Signal Desktop. Signal non invia i messaggi precedenti ai nuovi dispositivi collegati, quindi la tua Machine inizia a leggere dal momento in cui la colleghi. I nuovi messaggi arrivano sulla tua Machine entro circa 15 secondi.

Nella [Posta in arrivo](inbox.md), accanto all’ora dei messaggi che invii, compaiono delle spunte cerchiate. Una indica che il messaggio è stato inviato, due che è stato consegnato e due spunte piene che è stato letto. In un gruppo, queste conferme possono arrivare anche da un solo membro. Signal condivide le conferme di lettura solo se entrambe le persone le hanno attivate.

Le foto, i messaggi vocali e i file vengono indicati per quello che sono («Foto inviata»), senza mostrarne mai il contenuto. I contenuti multimediali visualizzabili una sola volta non conservano alcun contenuto. Le modifiche e le eliminazioni seguono ciò che è successo sul tuo telefono, mentre i messaggi effimeri scompaiono dalla tua Machine allo scadere del timer.

Le persone menzionate in un gruppo vengono indicate con «@» e il loro nome, oppure con il loro numero se la chat non ha un nome per loro.

Le storie, le chiamate e Note to Self vengono ignorati. Nessun messaggio viene contrassegnato come letto.

## Cosa può inviare

Invia un testo in una chat esistente. Quando scrivi nella conversazione, il messaggio viene inviato senza citazione. Una bozza di attività cita il messaggio originale solo se nel frattempo qualcun altro ha scritto nella stessa chat. I messaggi vengono inviati uno alla volta, con una pausa tra l’uno e l’altro.

Se un’attività è arrivata via email, ma parli con quella persona su Signal, scrivilo nella chat dell’attività. La tua Machine trova la chat esistente con quella persona e passa la bozza a Signal, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

Le reazioni compaiono sul messaggio. Passaci sopra con il mouse oppure tienilo premuto per reagire dal tuo account Signal collegato. Scegli di nuovo la stessa emoji per rimuoverla, oppure scegline un’altra per sostituirla.

## Collega Signal

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli Chat di Signal.
2. Sul telefono, in Signal, apri **Impostazioni**, **Dispositivi collegati**, **Collega nuovo dispositivo** e scansiona il codice.

Per scansionarlo ti serve un secondo schermo: Signal collega un dispositivo solo tramite codice QR. In alternativa, esegui `assistant connect signal` in un terminale e scansiona il codice che compare.

La tua Machine conserva al suo interno le chiavi del dispositivo collegato. Non escono mai dalla tua Machine.

## Se smette di funzionare

Usa signal-cli, un client Signal non ufficiale. La tua Machine scarica una versione fissata e ne verifica il checksum prima di eseguirla. Signal può smettere di accettarla in qualsiasi momento.

- **Signal ha scollegato questa Machine**: l’hai rimossa dal telefono oppure Signal ha interrotto il collegamento. Premi **Riconnetti** in **Connessioni** e scansiona un nuovo codice.
- **Aggiorna The Machine per Signal**: Signal non accetta più il client Signal della tua Machine. Aggiorna The Machine.

## Rimuovi Signal

Apri **Connessioni**, seleziona Chat di Signal, poi **Dettagli** e **Disconnetti**. La tua Machine elimina le chiavi e i dati conservati per Signal. Rimuovila anche dal telefono: apri Signal, **Impostazioni**, **Dispositivi collegati**, tocca The Machine e scollegala.
