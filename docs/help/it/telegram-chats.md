---
title: Chat di Telegram
area: connections
summary: Le tue chat e i piccoli gruppi di Telegram, letti come un dispositivo del tuo account. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, telegram_store.py, next_actions.py
translated: 08acb70bc3207c6a
---
## Cosa legge

Le tue chat private e i gruppi fino a 50 persone, come dispositivo connesso al tuo account Telegram, proprio come Telegram Desktop. Quando la colleghi, legge gli ultimi 7 giorni di messaggi e poi quelli in arrivo. Un nuovo messaggio raggiunge la tua Machine in circa 15 secondi.

Nella [Posta in arrivo](inbox.md), una spunta significa che Telegram ha ricevuto il messaggio. Due spunte significano che qualcuno l’ha letto. In un gruppo, potrebbe essere un qualsiasi altro membro. Telegram non mostra una spunta separata per la consegna.

Non legge mai i canali, i bot, i Messaggi salvati o i messaggi di servizio di Telegram. Salta anche le chat silenziate e archiviate.

Non modifica il tuo stato di lettura o online: non segna nulla come letto e sul tuo telefono i nuovi messaggi continuano a risultare nuovi.

È separata da [Telegram](telegram.md), dove il tuo bot ti invia le tue attività.

## Cosa può inviare

Un messaggio di testo in una chat già esistente, solo dopo che lo approvi nell’attività. I messaggi vengono inviati uno alla volta, con una pausa tra l’uno e l’altro.

Se un’attività è arrivata via email ma parli con quella persona su Telegram, scrivilo nella chat dell’attività. La Machine trova la chat esistente con quella persona e sposta la bozza su Telegram, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

Passa il cursore su un messaggio o tienilo premuto per reagire dal tuo account Telegram collegato. Seleziona di nuovo la stessa emoji per rimuoverla, oppure scegline un’altra per sostituirla. La chat potrebbe limitare le emoji accettate.

## Collega Telegram

1. Nella dashboard, apri **Connessioni**, poi **Chat**, e scegli le chat di Telegram.
2. Scegli **Scansiona un codice QR con Telegram su un altro dispositivo**.
3. Sul telefono, apri Telegram, vai su Impostazioni, Dispositivi, **Collega dispositivo desktop** e scansiona il codice.
4. Se il tuo account ha una password cloud, inseriscila quando richiesto. Viene inviata a Telegram e non viene mai salvata.

Sul telefono, il modulo propone prima **Ricevi un codice sul tuo numero di telefono**, perché non puoi scansionare un codice QR dallo stesso schermo. Indica dove Telegram ha inviato il codice: all’app Telegram su un altro dispositivo, via SMS o all’email di accesso. Non hai ricevuto il codice? Premi **Invia di nuovo il codice**.

Sul tuo computer, ti serve anche un ID app Telegram personale. Creane uno su [my.telegram.org](https://my.telegram.org), nella sezione API development tools, poi inserisci api_id e api_hash nel modulo.

In alternativa, esegui `assistant connect telegram` in un terminale e scansiona il codice che appare.

## Se smette di funzionare

- **Disconnessa da Telegram**: Telegram ha terminato l’accesso di questo dispositivo oppure l’hai disconnesso dal telefono. Premi **Riconnetti** in **Connessioni**.
- **Telegram non accetta più l’ID dell’app**: Telegram non accetta più l’ID app usato da questa Machine. Non viene letto né inviato nulla finché non premi **Riconnetti** e aggiungi un ID app personale.

Telegram potrebbe limitare o terminare gli accessi da app come The Machine.

## Immagini

La Machine chiede a Telegram le foto del profilo delle persone nel tuo Graph che ne sono sprovviste, fino a un massimo di 50 al giorno. Usa lo stesso accesso con cui legge le tue chat e richiede foto solo per le persone nelle chat che legge. Non invia loro nulla. Se qualcuno ti nasconde la propria foto, continuerà a non averne una.

## Rimuovi Telegram

Apri **Connessioni**, poi le chat di Telegram, **Dettagli** e infine **Disconnetti**. La tua Machine termina la sessione su Telegram ed elimina i dati che aveva salvato per Telegram.

Puoi anche terminare la sessione dal telefono: apri Telegram, vai su Impostazioni, Dispositivi, tocca The Machine e termina la sessione.
