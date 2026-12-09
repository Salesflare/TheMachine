---
title: Chat di Signal
area: connections
summary: Le tue chat e i tuoi gruppi di Signal, letti tramite un dispositivo collegato al tuo telefono. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 394f040be6187ec4
---
## Cosa legge

Le tue chat e i tuoi gruppi, tramite un dispositivo collegato al tuo telefono, come con Signal Desktop. Signal non invia i messaggi precedenti a un nuovo dispositivo collegato, quindi la lettura inizia dal momento in cui lo colleghi. Un nuovo messaggio arriva sulla tua Machine entro circa 15 secondi.

Le foto, i messaggi vocali e i file vengono indicati con il loro tipo ("Ha inviato una foto"), senza mostrarne mai il contenuto. I contenuti multimediali visualizzabili una sola volta non vengono conservati. Le modifiche e le eliminazioni rispecchiano ciò che è successo sul tuo telefono; i messaggi effimeri vengono rimossi dalla tua Machine allo scadere del timer.

Le storie, le reazioni, le chiamate e Note to Self vengono ignorati. Nulla viene segnato come letto.

## Cosa può inviare

Un messaggio di testo in una chat già esistente, solo dopo che lo approvi nell’attività. Se utile, la risposta cita il messaggio a cui risponde. I messaggi vengono inviati uno alla volta, con una pausa tra l’uno e l’altro.

Se un’attività è arrivata via email, ma comunichi con quella persona su Signal, scrivilo nella chat dell’attività. The Machine trova la chat esistente con quella persona e passa la bozza a Signal, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

## Collega Signal

1. Nella dashboard, apri **Connessioni**, poi **Chat** e seleziona Chat di Signal.
2. Sul telefono, apri Signal, vai in Impostazioni, **Dispositivi collegati**, **Collega nuovo dispositivo** e scansiona il codice.

Per scansionare il codice serve un secondo schermo: Signal collega un dispositivo solo tramite codice QR. In alternativa, esegui `assistant connect signal` in un terminale e scansiona il codice che compare.

La tua Machine conserva al suo interno le chiavi del dispositivo collegato. Non lasciano mai la tua Machine.

## Se smette di funzionare

Usa signal-cli, un client di Signal non ufficiale. La tua Machine scarica una versione specifica e ne verifica il checksum prima di eseguirla. Signal può smettere di accettarlo in qualsiasi momento.

- **Signal ha scollegato questa Machine**: l’hai rimossa dal telefono oppure Signal ha interrotto il collegamento. Premi **Riconnetti** in **Connessioni** e scansiona un nuovo codice.
- **Aggiorna The Machine per Signal**: Signal non accetta più il client Signal della tua Machine. Aggiorna The Machine.

## Rimuovi Signal

Apri **Connessioni**, seleziona Chat di Signal, poi **Dettagli** e **Disconnetti**. La tua Machine elimina le chiavi e tutti i dati conservati per Signal. Rimuovila anche dal telefono: apri Signal, vai in Impostazioni, **Dispositivi collegati**, tocca The Machine e scollegala.
