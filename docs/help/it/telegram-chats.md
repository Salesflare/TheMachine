---
title: Chat di Telegram
area: connections
summary: Le tue chat e i piccoli gruppi di Telegram, letti come dispositivo del tuo account. Le risposte partono solo dopo la tua approvazione.
covers: connector:telegram
code: onboarding.py, telegram_mirror.py, telegram_store.py, next_actions.py
translated: 474076162fdfb5b2
---
## Cosa legge

Le tue chat private e i gruppi fino a 50 persone, come dispositivo connesso al tuo account Telegram, proprio come Telegram Desktop. Quando la colleghi, legge gli ultimi 7 giorni di messaggi e poi quelli in arrivo. Un nuovo messaggio arriva sulla tua Machine in circa 15 secondi.

Nella [Posta in arrivo](inbox.md), una spunta significa che Telegram ha ricevuto il messaggio. Due spunte significano che qualcuno l’ha letto. In un gruppo, può essere un qualsiasi altro membro. Telegram non mostra una spunta di consegna separata.

Non legge mai i canali, i bot, i messaggi salvati o i messaggi di servizio di Telegram. Salta anche le chat silenziate e archiviate.

Non modifica il tuo stato di lettura o quello online: nessun messaggio viene contrassegnato come letto e sul telefono i nuovi messaggi continuano a risultare nuovi.

È separata da [Telegram](telegram.md), dove il tuo bot ti invia le tue attività.

## Cosa può inviare

Un messaggio di testo in una chat già esistente, solo dopo che lo approvi nell’attività. Gli invii partono uno alla volta, con una pausa tra l’uno e l’altro.

Se un’attività è arrivata via email ma parli con quella persona su Telegram, scrivilo nella chat dell’attività. La tua Machine trova la chat esistente con quella persona e sposta la bozza su Telegram, così puoi controllarla e inviarla. Non avvia mai una nuova chat.

## Collegala

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli Chat di Telegram.
2. Seleziona **Scansiona un codice QR con Telegram su un altro dispositivo**.
3. Sul telefono, apri Telegram, vai su Impostazioni, Dispositivi, tocca **Collega un dispositivo desktop** e scansiona il codice.
4. Se il tuo account ha una password cloud, inseriscila quando ti viene chiesto. Viene inviata a Telegram e non viene mai salvata.

Da telefono, il modulo propone per prima l’opzione **Richiedi un codice per il tuo numero di telefono**, perché non puoi scansionare un codice QR dallo stesso schermo. Indica dove Telegram ha inviato il codice: all’app Telegram su un altro dispositivo, via SMS o all’indirizzo email che usi per accedere. Non hai ricevuto il codice? Premi **Invia di nuovo il codice**.

Sul tuo computer ti serve anche un app ID Telegram personale. Creane uno su [my.telegram.org](https://my.telegram.org), nella sezione API development tools, e inserisci api_id e api_hash nel modulo.

In alternativa, esegui `assistant connect telegram` in un terminale e scansiona il codice che appare.

## Quando si interrompe

- **Disconnessa da Telegram**: Telegram ha terminato l’accesso di questo dispositivo oppure hai chiuso la sessione dal telefono. Premi **Riconnetti** in **Connessioni**.
- **Telegram non accetta più l’ID dell’app**: Telegram non accetta più l’app ID usato da questa Machine. Non viene letto né inviato nulla finché non premi **Riconnetti** e aggiungi un app ID personale.

Telegram potrebbe limitare o terminare gli accessi da app come The Machine.

## Immagini

La tua Machine chiede a Telegram le foto del profilo delle persone nel tuo Graph che non ne hanno una: al massimo 50 al giorno, tramite lo stesso accesso usato per leggere le chat e solo per le persone nelle chat che legge. Non invia loro nulla. Chi nasconde la propria foto a te continua a non averne una.

## Rimuovila

Apri **Connessioni**, scegli Chat di Telegram, poi **Dettagli** e **Disconnetti**. La tua Machine chiude la propria sessione su Telegram ed elimina i dati salvati per Telegram.

Oppure termina la sessione dal telefono: in Telegram, apri Impostazioni, Dispositivi, tocca The Machine e termina la sessione.
