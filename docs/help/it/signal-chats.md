---
title: Chat di Signal
area: connections
summary: Le tue chat e i tuoi gruppi su Signal, letti come da un dispositivo collegato al tuo telefono. La tua assistente risponde solo dopo la tua approvazione.
covers: connector:signal
code: onboarding.py, signal_setup.py, signal_mirror.py, signal_store.py, signal_send.py
keywords: Signal, linked device, QR code
translated: 608a541188a59407
---
## Cosa legge

Le tue chat e i tuoi gruppi, come su un dispositivo collegato al tuo telefono, come Signal Desktop. Signal non invia i messaggi più vecchi a un nuovo dispositivo collegato, quindi la tua Machine inizia a leggere dal momento in cui la colleghi. Un nuovo messaggio arriva sulla tua Machine entro circa 15 secondi.

Nella [Posta in arrivo](inbox.md), una spunta cerchiata indica che il messaggio è stato inviato, due che è stato consegnato e due spunte piene che è stato letto. In un gruppo, queste conferme possono riferirsi a un solo membro. Signal condivide le conferme di lettura solo se sono attive per entrambe le persone.

Le foto, i messaggi vocali e i file vengono mostrati per quello che sono ("Ha inviato una foto"), mai nel loro contenuto. I contenuti multimediali visualizzabili una sola volta non vengono conservati. Le modifiche e le eliminazioni rispecchiano ciò che è successo sul tuo telefono, e i messaggi effimeri scompaiono dalla tua Machine allo scadere del timer.

Le storie, le reazioni, le chiamate e Note to Self vengono ignorati. Nulla viene contrassegnato come letto.

## Cosa può inviare

Un messaggio di testo in una chat esistente, solo dopo che lo approvi nell’attività. Quando è utile, una risposta cita il messaggio a cui risponde. I messaggi vengono inviati uno alla volta, con una pausa tra l’uno e l’altro.

Se un’attività ti è arrivata via email, ma parli con quella persona su Signal, indicalo nella chat dell’attività. La tua Machine trova la chat esistente con quella persona e passa la bozza a Signal, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

## Collegare Signal

1. Nella dashboard, apri **Connessioni**, poi **Chat** e seleziona Chat di Signal.
2. Sul telefono, apri Signal, vai in Impostazioni, **Dispositivi collegati**, **Collega nuovo dispositivo** e scansiona il codice.

Per scansionare il codice serve un secondo schermo: Signal collega un dispositivo solo tramite codice QR. In alternativa, esegui `assistant connect signal` in un terminale e scansiona il codice che appare.

La tua Machine conserva le chiavi del dispositivo collegato al suo interno. Non escono mai dalla tua Machine.

## Se smette di funzionare

Usa signal-cli, un client di Signal non ufficiale. La tua Machine scarica una versione specifica e ne verifica il checksum prima di eseguirla. Signal può smettere di accettarla in qualsiasi momento.

- **Signal ha scollegato questa Machine**: l’hai rimossa dal telefono oppure Signal ha terminato il collegamento. Premi **Riconnetti** in **Connessioni** e scansiona un nuovo codice.
- **Aggiorna The Machine per Signal**: Signal non accetta più il client di Signal della tua Machine. Aggiorna The Machine.

## Rimuovere Signal

Apri **Connessioni**, seleziona Chat di Signal, poi **Dettagli** e **Disconnetti**. La tua Machine elimina le chiavi e tutto ciò che ha conservato per Signal. Rimuovila anche dal telefono: apri Signal, vai in Impostazioni, **Dispositivi collegati**, tocca The Machine e scollegala.
