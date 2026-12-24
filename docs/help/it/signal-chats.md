---
title: Chat di Signal
area: connections
summary: Le tue chat e i tuoi gruppi di Signal, letti come dispositivo collegato al telefono. Le risposte partono solo dopo la tua approvazione.
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, machine/chat_stores/signal_store.py, machine/sending/signal_send.py
keywords: Signal, linked device, QR code
translated: e184ede095f018e8
---
## Cosa legge

Le tue chat e i tuoi gruppi, come dispositivo collegato al telefono, proprio come Signal Desktop. Signal non invia i messaggi più vecchi a un nuovo dispositivo collegato, quindi la lettura inizia dal momento in cui lo colleghi. Un nuovo messaggio arriva sulla tua Machine in circa 15 secondi.

Nella [Posta in arrivo](inbox.md), accanto all’ora dei messaggi che invii compaiono delle spunte cerchiate. Una spunta significa inviato, due significano consegnato e due spunte piene significano letto. In un gruppo, queste conferme possono arrivare da un solo membro. Signal condivide le conferme di lettura solo se sono attive per entrambe le persone.

Le foto, i messaggi vocali e i file vengono mostrati per quello che sono ("Ha inviato una foto"), mai con il loro contenuto. I contenuti multimediali visualizzabili una sola volta non vengono conservati. Le modifiche e le eliminazioni rispecchiano ciò che è successo sul telefono, mentre i messaggi effimeri vengono rimossi dalla tua Machine allo scadere del timer.

Chi viene menzionato in un gruppo appare come "@" seguito dal nome, o dal numero se la chat non ha un nome associato.

Le storie, le chiamate e Note to Self vengono ignorati. Nessun messaggio viene contrassegnato come letto.

## Cosa può inviare

Invia un messaggio di testo in una chat esistente. Quando scrivi nella conversazione, il messaggio viene inviato senza citare un messaggio precedente. Una bozza di attività cita il messaggio originale solo se qualcun altro ha scritto nella stessa chat nel frattempo. I messaggi vengono inviati uno alla volta, con una pausa tra l’uno e l’altro.

Se un’attività arriva via email ma parli con quella persona su Signal, scrivilo nella chat dell’attività. The Machine trova la chat esistente con quella persona e passa la bozza a Signal, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

Le reazioni compaiono sul messaggio. Passaci sopra con il puntatore oppure tienilo premuto per reagire dal tuo account Signal collegato. Seleziona di nuovo la stessa emoji per rimuoverla, oppure scegline un’altra per sostituirla.

## Collega Signal

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli Chat di Signal.
2. Sul telefono, in Signal, apri **Impostazioni**, **Dispositivi collegati**, **Collega nuovo dispositivo** e scansiona il codice.

Per scansionare il codice serve un secondo schermo: Signal collega un dispositivo solo tramite codice QR. In alternativa, esegui `assistant connect signal` in un terminale e scansiona il codice mostrato.

La tua Machine conserva al suo interno le chiavi del dispositivo collegato. Non lasciano mai la Machine.

## Se smette di funzionare

Usa signal-cli, un client Signal non ufficiale. La tua Machine scarica una versione specifica e ne verifica il checksum prima di eseguirla. Signal può smettere di accettarla in qualsiasi momento.

- **Signal ha scollegato questa Machine**: l’hai rimossa dal telefono oppure Signal ha interrotto il collegamento. Premi **Riconnetti** in **Connessioni** e scansiona un nuovo codice.
- **Aggiorna The Machine per Signal**: Signal non accetta più il client Signal di questa Machine. Aggiorna The Machine.

## Rimuovi Signal

Apri **Connessioni**, poi Chat di Signal, **Dettagli** e infine **Disconnetti**. La tua Machine elimina le chiavi e i dati conservati per Signal. Poi rimuovila anche dal telefono: apri Signal, **Impostazioni**, **Dispositivi collegati**, tocca The Machine e scollegala.
