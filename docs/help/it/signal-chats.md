---
title: Chat di Signal
area: connections
summary: Le tue chat e i tuoi gruppi di Signal, letti come dispositivo collegato al tuo telefono. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 799a81f9fe51f3cc
---
## Cosa legge

Le tue chat e i tuoi gruppi, come dispositivo collegato al tuo telefono, proprio come Signal Desktop. Signal non invia i messaggi precedenti a un nuovo dispositivo collegato, quindi la lettura inizia dal momento in cui lo colleghi. Un nuovo messaggio arriva sulla tua Machine entro circa 15 secondi.

Nella [Posta in arrivo](inbox.md), una spunta cerchiata indica che il messaggio è stato inviato, due che è stato consegnato e due spunte piene che è stato letto. In un gruppo, queste conferme possono arrivare da un solo membro. Signal condivide le conferme di lettura solo se entrambe le persone le hanno attivate.

Le foto, i messaggi vocali e i file vengono mostrati per quello che sono ("Ha inviato una foto"), mai nel loro contenuto. I contenuti multimediali visualizzabili una sola volta non conservano alcun contenuto. Le modifiche e le eliminazioni rispecchiano ciò che è successo sul tuo telefono, mentre i messaggi a scomparsa vengono rimossi dalla tua Machine allo scadere del timer.

Le storie, le reazioni, le chiamate e Note to Self vengono ignorati. Nulla viene contrassegnato come letto.

## Cosa può inviare

Invia un testo in una chat esistente. Quando scrivi nella conversazione, il tuo messaggio viene inviato senza citare un messaggio precedente. La bozza di un’attività cita il messaggio originale solo se, nel frattempo, qualcun altro ha scritto nella stessa chat. I messaggi vengono inviati uno alla volta, con una pausa tra l’uno e l’altro.

Se un’attività arriva via email, ma parli con quella persona su Signal, dillo nella chat dell’attività. La Machine trova la chat esistente con quella persona e passa la bozza a Signal, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

## Collegala

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli le chat di Signal.
2. Sul telefono, in Signal, apri Impostazioni, **Dispositivi collegati**, **Collega un nuovo dispositivo** e scansiona il codice.

Per scansionare il codice serve un secondo schermo: Signal permette di collegare un dispositivo solo tramite codice QR. In alternativa, esegui `assistant connect signal` in un terminale e scansiona il codice che appare.

La tua Machine conserva le chiavi del dispositivo collegato. Non escono mai dalla tua Machine.

## Se smette di funzionare

Usa signal-cli, un client di Signal non ufficiale. La tua Machine scarica una versione specifica e ne verifica il checksum prima di eseguirla. Signal può smettere di accettarla in qualsiasi momento.

- **Signal ha scollegato questa Machine**: l’hai rimossa dal telefono oppure Signal ha interrotto il collegamento. Premi **Riconnetti** in **Connessioni** e scansiona un nuovo codice.
- **Aggiorna The Machine per Signal**: Signal non accetta più il client Signal di questa Machine. Aggiorna The Machine.

## Rimuovila

Apri **Connessioni**, scegli le chat di Signal, poi **Dettagli** e **Disconnetti**. La tua Machine elimina le chiavi e i dati conservati per Signal. Rimuovila anche dal telefono: apri Signal, Impostazioni, **Dispositivi collegati**, tocca The Machine e scollegala.
