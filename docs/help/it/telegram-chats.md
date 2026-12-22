---
title: Chat di Telegram
area: connections
summary: Le tue chat e i piccoli gruppi di Telegram vengono letti come da un dispositivo del tuo account. Le risposte partono solo dopo la tua approvazione.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, telegram_store.py, next_actions.py
translated: f7bce3034a1358aa
---
## Cosa legge

Le tue chat private e i gruppi fino a 50 persone, come farebbe un dispositivo connesso al tuo account Telegram, per esempio Telegram Desktop. Quando la colleghi, legge gli ultimi 7 giorni di messaggi e poi quelli in arrivo. Un nuovo messaggio arriva sulla tua Machine in circa 15 secondi.

Nella [Posta in arrivo](inbox.md), una spunta significa che Telegram ha ricevuto il messaggio. Due spunte indicano che qualcuno l’ha letto. In un gruppo, potrebbe essere qualsiasi altro membro. Telegram non mostra una spunta separata per la consegna.

Non legge mai canali, bot, Messaggi salvati o i messaggi di servizio di Telegram. Salta anche le chat silenziate e archiviate.

Non modifica il tuo stato di lettura o di connessione: nessun messaggio viene segnato come letto e il tuo telefono continua a mostrare come nuovi i messaggi appena arrivati.

È separata da [Telegram](telegram.md), dove il tuo bot ti invia le attività.

## Cosa può inviare

Un messaggio di testo in una chat già esistente, solo dopo che lo approvi nell’attività. I messaggi vengono inviati uno alla volta, con una pausa tra l’uno e l’altro.

Se un’attività è arrivata via email ma parli con quella persona su Telegram, scrivilo nella chat dell’attività. La Machine trova la chat esistente con quella persona e passa la bozza a Telegram, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

Passa il cursore su un messaggio o tienilo premuto per reagire dal tuo account Telegram collegato. Scegli di nuovo la stessa emoji per rimuoverla oppure scegline un’altra per sostituirla. La chat potrebbe limitare le emoji accettate.

## Collegala

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli le chat di Telegram.
2. Scegli **Scansiona un codice QR con Telegram su un altro dispositivo**.
3. Sul telefono, apri Telegram, vai su Impostazioni, Dispositivi, **Collega dispositivo desktop** e scansiona il codice.
4. Se il tuo account ha una password cloud, inseriscila quando richiesto. Viene inviata a Telegram e non viene mai salvata.

Sul telefono, il modulo mostra prima **Ricevi un codice per il tuo numero di telefono**, perché non puoi scansionare un codice QR dallo stesso schermo. Indica dove Telegram ha inviato il codice: all’app Telegram su un altro dispositivo, via SMS o all’email usata per accedere. Non hai ricevuto il codice? Premi **Invia di nuovo il codice**.

Sul tuo computer personale ti serve anche un ID app Telegram personale. Creane uno su [my.telegram.org](https://my.telegram.org), nella sezione API development tools, poi inserisci nel modulo l’App ID (api_id) e l’App hash (api_hash).

Oppure esegui `assistant connect telegram` in un terminale e scansiona il codice che compare.

## Quando si disconnette

- **Disconnessa da Telegram**: Telegram ha terminato l’accesso di questo dispositivo oppure hai effettuato la disconnessione dal telefono. Premi **Riconnetti** in **Connessioni**.
- **Telegram non accetta più l’ID dell’app**: Telegram non accetta più l’ID dell’app usato da questa Machine. Non viene letto né inviato nulla finché non premi **Riconnetti** e aggiungi un ID app personale.

Telegram potrebbe limitare o terminare gli accessi da app come The Machine.

## Immagini

La Machine chiede a Telegram le foto profilo delle persone nel tuo Graph che non ne hanno una, fino a un massimo di 50 al giorno, usando lo stesso accesso con cui legge le tue chat e solo per le persone nelle chat che legge. Non invia loro nulla. Chi nasconde la propria foto a te continuerà a non averne una.

## Rimuovila

Apri **Connessioni**, vai alle chat di Telegram, scegli **Dettagli** e poi **Disconnetti**. La tua Machine si disconnette da Telegram e cancella i dati che aveva conservato per Telegram.

Oppure termina la sessione dal telefono: in Telegram, apri Impostazioni, Dispositivi, tocca The Machine e termina la sessione.
