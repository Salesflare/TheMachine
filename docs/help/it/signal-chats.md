---
title: Chat Signal
area: connections
summary: Le tue chat e i tuoi gruppi Signal, letti come dispositivo collegato al tuo telefono. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:signal
code: onboarding.py, machine/setup/signal_setup.py, signal_mirror.py, signal_store.py, machine/sending/signal_send.py
keywords: Signal, linked device, QR code
translated: aeff4b209d06c870
---
## Cosa legge

Le tue chat e i tuoi gruppi, come dispositivo collegato al tuo telefono, proprio come Signal Desktop. Signal non invia i messaggi più vecchi ai nuovi dispositivi collegati, quindi la Machine inizia a leggere dal momento in cui la colleghi. Un nuovo messaggio arriva sulla tua Machine in circa 15 secondi.

Nella [Posta in arrivo](inbox.md), accanto all’ora dei messaggi che invii compaiono delle spunte cerchiate. Una significa inviato, due significano consegnato e due spunte piene significano letto. In un gruppo, queste conferme possono arrivare da un solo membro. Signal condivide le conferme di lettura solo se sono attive per entrambe le persone.

Le foto, i messaggi vocali e i file vengono mostrati per quello che sono ("Ha inviato una foto"), mai con il loro contenuto. I contenuti multimediali visualizzabili una sola volta non vengono salvati. Le modifiche e le eliminazioni rispecchiano ciò che è successo sul tuo telefono, e i messaggi effimeri scompaiono dalla tua Machine allo scadere del timer.

Chi viene menzionato in un gruppo appare come "@" seguito dal nome, o dal numero se nella chat non ha un nome.

Le Storie, le chiamate e Note to Self vengono ignorate. Nulla viene contrassegnato come letto.

## Cosa può inviare

Invia un testo in una chat esistente. Quando scrivi nella conversazione, il messaggio viene inviato senza citazione. Una bozza di attività cita il messaggio originale solo se, nel frattempo, qualcun altro ha scritto nella stessa chat. I messaggi vengono inviati uno alla volta, con una pausa tra l’uno e l’altro.

Se un’attività è arrivata via email ma parli con quella persona su Signal, dillo nella chat dell’attività. La Machine trova la chat esistente con quella persona e imposta Signal per la bozza, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

Le reazioni vengono mostrate sul messaggio. Passaci sopra con il mouse o tienilo premuto per reagire dal tuo account Signal collegato. Seleziona di nuovo l’emoji per rimuoverla, oppure scegline un’altra per sostituirla.

## Collegala

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli Chat Signal.
2. Sul telefono, apri Signal, vai in Impostazioni, **Dispositivi collegati**, **Collega nuovo dispositivo** e scansiona il codice.

Per scansionare il codice serve un secondo schermo: Signal collega un dispositivo solo tramite codice QR. In alternativa, esegui `assistant connect signal` in un terminale e scansiona il codice che appare.

La tua Machine conserva le chiavi del dispositivo collegato al suo interno. Non escono mai dalla Machine.

## Quando smette di funzionare

Usa signal-cli, un client Signal non ufficiale. La tua Machine scarica una versione specifica e ne verifica il checksum prima di eseguirlo. Signal può smettere di accettarlo in qualsiasi momento.

- **Signal ha scollegato questa Machine**: l’hai rimossa dal telefono oppure Signal ha interrotto il collegamento. Premi **Riconnetti** in **Connessioni** e scansiona un nuovo codice.
- **Aggiorna The Machine per Signal**: Signal non accetta più il client Signal della tua Machine. Aggiorna The Machine.

## Rimuoverla

Apri **Connessioni**, seleziona Chat Signal, poi **Dettagli** e **Disconnetti**. La tua Machine elimina le chiavi e tutto ciò che ha conservato per Signal. Rimuovila anche dal telefono: apri Signal, vai in Impostazioni, **Dispositivi collegati**, tocca The Machine e scollegala.
