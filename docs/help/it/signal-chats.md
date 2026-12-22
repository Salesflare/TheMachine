---
title: Chat di Signal
area: connections
summary: Le tue chat e i tuoi gruppi di Signal, letti come dispositivo collegato al tuo telefono. Le risposte partono solo dopo la tua approvazione.
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 11a6e47b7b35e32c
---
## Cosa legge

Le tue chat e i tuoi gruppi, come dispositivo collegato al tuo telefono, proprio come Signal Desktop. Signal non invia i messaggi precedenti a un nuovo dispositivo collegato, quindi la tua Machine inizia a leggerli dal momento in cui la colleghi. Un nuovo messaggio arriva sulla tua Machine in circa 15 secondi.

Nella [Posta in arrivo](inbox.md), accanto all’ora dei messaggi che invii compaiono delle spunte cerchiate. Una indica che il messaggio è stato inviato, due che è stato consegnato e due spunte piene che è stato letto. In un gruppo, queste conferme possono provenire da un solo membro. Signal condivide le conferme di lettura solo se entrambe le persone le hanno attivate.

Le foto, i messaggi vocali e i file vengono indicati per tipo («Ha inviato una foto»), ma il loro contenuto non viene mostrato. I contenuti multimediali visualizzabili una sola volta non vengono conservati. Le modifiche e le eliminazioni rispecchiano quelle sul tuo telefono, mentre i messaggi effimeri scompaiono dalla tua Machine allo scadere del timer.

Le persone menzionate in un gruppo appaiono come «@» seguito dal nome, o dal numero se nella chat non compare il loro nome.

Le storie, le chiamate e Note personali vengono ignorate. Nessun messaggio viene contrassegnato come letto.

## Cosa può inviare

Invia un testo in una chat esistente. Se scrivi nella conversazione, il messaggio viene inviato senza citazione. Una bozza di attività cita il messaggio originale solo se qualcun altro ha scritto nella stessa chat da allora. I messaggi vengono inviati uno alla volta, con una pausa tra l’uno e l’altro.

Se un’attività arriva via email, ma parli con quella persona su Signal, scrivilo nella chat dell’attività. La Machine trova la chat esistente con quella persona e passa la bozza a Signal, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

Le reazioni vengono mostrate sul messaggio. Passaci sopra con il cursore oppure tienilo premuto per reagire dal tuo account Signal collegato. Seleziona di nuovo la stessa emoji per rimuoverla, oppure scegline un’altra per sostituirla.

## Collega Signal

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli le chat di Signal.
2. Sul telefono, apri Signal, vai su **Impostazioni**, **Dispositivi collegati**, **Collega nuovo dispositivo** e scansiona il codice.

Per scansionare il codice serve un secondo schermo: Signal collega un dispositivo solo tramite codice QR. In alternativa, esegui `assistant connect signal` in un terminale e scansiona il codice che compare.

La tua Machine conserva sul dispositivo le chiavi del dispositivo collegato. Non lo lasciano mai.

## Quando smette di funzionare

Usa signal-cli, un client di Signal non ufficiale. La tua Machine scarica una versione specifica e ne verifica il checksum prima di eseguirla. Signal può smettere di accettarla in qualsiasi momento.

- **Signal ha scollegato questa Machine**: l’hai rimossa dal telefono oppure Signal ha interrotto il collegamento. Premi **Riconnetti** in **Connessioni** e scansiona un nuovo codice.
- **Aggiorna The Machine per Signal**: Signal non accetta più il client Signal di questa Machine. Aggiorna The Machine.

## Rimuovi Signal

Apri **Connessioni**, seleziona le chat di Signal, poi **Dettagli** e **Disconnetti**. La tua Machine elimina le chiavi e i dati conservati per Signal. Rimuovila anche dal telefono: apri Signal, vai su **Impostazioni**, **Dispositivi collegati**, tocca The Machine e scollegala.
