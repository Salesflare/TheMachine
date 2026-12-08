---
title: Chat di Telegram
area: connections
summary: Le tue chat e i piccoli gruppi di Telegram, letti da un dispositivo collegato al tuo account. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, telegram_store.py, next_actions.py
translated: 2ef46f47031fad61
---
## Cosa legge

Le tue chat private e i gruppi fino a 50 persone, come dispositivo collegato al tuo account Telegram, proprio come Telegram Desktop. Quando lo colleghi, legge gli ultimi 7 giorni di messaggi e poi quelli in arrivo. I nuovi messaggi arrivano sulla tua Machine entro circa 15 secondi.

Non legge mai i canali, i bot, i Messaggi salvati o i messaggi di servizio di Telegram. Salta anche le chat silenziate e archiviate.

Non modifica il tuo stato di lettura né quello online: i messaggi non vengono contrassegnati come letti e sul telefono continuano a comparire come nuovi.

È una funzione distinta da [Telegram](telegram.md), dove il tuo bot ti invia le attività.

## Cosa può inviare

Un messaggio di testo in una chat esistente, solo dopo che lo approvi nell’attività. I messaggi vengono inviati uno alla volta, con una pausa tra l’uno e l’altro.

Se un’attività ti è arrivata via email, ma parli con quella persona su Telegram, dillo nella chat dell’attività. La Machine trova la chat esistente con quella persona e passa la bozza a Telegram, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

## Collegare Telegram

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli le chat di Telegram.
2. Seleziona **Scansiona un codice QR con Telegram su un altro dispositivo**.
3. Sul telefono, apri Telegram, vai su Impostazioni, Dispositivi, seleziona **Collega dispositivo desktop** e scansiona il codice.
4. Se il tuo account ha una password cloud, inseriscila quando ti viene chiesto. Viene inviata a Telegram e non viene mai salvata.

Sul telefono, il modulo propone per prima l’opzione **Ricevi un codice sul tuo numero di telefono**, perché non puoi scansionare un codice QR dallo stesso schermo. Indica dove Telegram ha inviato il codice: nell’app Telegram su un altro dispositivo, via SMS o all’indirizzo email usato per accedere. Non hai ricevuto il codice? Premi **Invia di nuovo il codice**.

Sul tuo computer, ti serve anche un ID app Telegram personale. Creane uno su [my.telegram.org](https://my.telegram.org), nella sezione Strumenti di sviluppo API, poi inserisci api_id e api_hash nel modulo.

In alternativa, esegui `assistant connect telegram` in un terminale e scansiona il codice che compare.

## Quando smette di funzionare

- **Disconnessa da Telegram**: Telegram ha terminato l’accesso da questo dispositivo oppure hai terminato la sessione dal telefono. Premi **Riconnetti** in **Connessioni**.
- **Telegram non accetta più l’ID dell’app**: Telegram non accetta più l’ID app usato da questa Machine. Non verrà letto né inviato nulla finché non premi **Riconnetti** e aggiungi un ID app personale.

Telegram potrebbe limitare o terminare gli accessi da app come The Machine.

## Immagini

La Machine chiede a Telegram le foto profilo delle persone nel tuo Graph che non ne hanno una, fino a un massimo di 50 al giorno. Usa lo stesso accesso con cui legge le tue chat e lo fa solo per le persone nelle chat che legge. Non invia loro nulla. Chi ti nasconde la propria foto continuerà a non averne una.

## Rimuovere Telegram

Apri **Connessioni**, seleziona le chat di Telegram, poi **Dettagli** e **Disconnetti**. La tua Machine termina la sessione su Telegram ed elimina i dati che aveva salvato per Telegram.

In alternativa, termina la sessione dal telefono: apri Telegram, vai su Impostazioni, Dispositivi, tocca The Machine e termina la sessione.
