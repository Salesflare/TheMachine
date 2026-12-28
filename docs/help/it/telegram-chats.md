---
title: Chat di Telegram
area: connections
summary: Le tue chat e i piccoli gruppi di Telegram, letti come se la tua Machine fosse un dispositivo del tuo account. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, machine/chat_stores/telegram_store.py, next_actions.py
translated: c816861f7d1c3928
---
## Cosa legge

Le tue chat private e i gruppi fino a 50 persone, come dispositivo connesso al tuo account Telegram, proprio come Telegram Desktop. Quando la colleghi, legge gli ultimi 7 giorni di messaggi e poi quelli in arrivo, anche quelli ricevuti mentre la tua Machine era spenta. Un nuovo messaggio arriva sulla tua Machine in circa 15 secondi.

Nella [Posta in arrivo](inbox.md), una spunta significa che Telegram ha il messaggio. Due spunte significano che qualcuno l’ha letto. In un gruppo, può essere qualsiasi altro membro. Telegram non mostra una conferma di consegna separata.

Non legge mai canali, bot, Messaggi salvati o i messaggi di servizio di Telegram. Salta anche le chat silenziate e archiviate.

Non modifica il tuo stato di lettura o online: niente viene contrassegnato come letto e il tuo telefono continua a mostrare i nuovi messaggi come nuovi.

È una funzione separata da [Telegram](telegram.md), dove il tuo bot ti invia le tue attività.

## Cosa può inviare

Un messaggio di testo in una chat già esistente, solo dopo che lo approvi nell’attività. I messaggi vengono inviati uno alla volta, con una pausa tra l’uno e l’altro.

Se un’attività arriva via email ma parli con quella persona su Telegram, dillo nella chat dell’attività. La Machine trova la chat esistente con quella persona e passa la bozza a Telegram, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

Passa il puntatore su un messaggio o tienilo premuto per reagire dal tuo account Telegram collegato. Scegli di nuovo la stessa emoji per rimuoverla oppure scegline un’altra per sostituirla. La chat può limitare le emoji che accetta.

## Collegala

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli Chat di Telegram.
2. Scegli **Scansiona un codice QR con Telegram su un altro dispositivo**.
3. Sul telefono, apri Telegram, vai su Impostazioni, Dispositivi, **Collega un dispositivo desktop** e scansiona il codice.
4. Se il tuo account ha una password cloud, inseriscila quando richiesto. Viene inviata a Telegram e non viene mai salvata.

Sul telefono, il modulo propone prima **Ricevi un codice per il tuo numero di telefono**, perché non puoi scansionare un codice QR dallo stesso schermo. Indica dove Telegram ha inviato il codice: all’app Telegram su un altro dispositivo, via SMS o all’email usata per accedere. Non hai ricevuto il codice? Premi **Invia di nuovo il codice**.

Sul tuo computer personale serve anche un ID app Telegram personale. Creane uno su [my.telegram.org](https://my.telegram.org), nella sezione API development tools, e inserisci nel modulo l’App ID (api_id) e l’App hash (api_hash).

Oppure esegui `assistant connect telegram` in un terminale e scansiona il codice che appare.

## Quando smette di funzionare

- **Disconnessa da Telegram**: Telegram ha terminato l’accesso di questo dispositivo oppure hai effettuato la disconnessione dal telefono. Premi **Riconnetti** in **Connessioni**.
- **Telegram non accetta più l’ID dell’app**: Telegram non accetta più l’ID app usato da questa Machine. Non viene letto né inviato nulla finché non premi **Riconnetti** e aggiungi un ID app personale.

Telegram potrebbe limitare o terminare gli accessi da app come The Machine.

## Immagini

La Machine chiede a Telegram le foto del profilo delle persone nel tuo Graph che non ne hanno una, fino a 50 al giorno. Lo fa tramite lo stesso accesso usato per leggere le tue chat e solo per le persone nelle chat che legge. Non invia loro nulla. Se qualcuno nasconde la propria foto, continuerà a non averne una.

## Rimuovila

Apri **Connessioni**, seleziona Chat di Telegram, poi **Dettagli** e **Disconnetti**. La tua Machine si disconnette da Telegram ed elimina i dati conservati per Telegram.

Oppure termina la sessione dal telefono: in Telegram, apri Impostazioni, Dispositivi, tocca The Machine e termina la sessione.
