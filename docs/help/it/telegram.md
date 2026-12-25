---
title: Telegram
area: connections
summary: Ricevi le tue attività su Telegram con gli stessi pulsanti della dashboard e chiedi qualsiasi cosa a The Machine tramite un bot tutto tuo. Facoltativo.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
translated: c3f57d1bec794d67
---
## Cosa fa

Ricevi le tue attività su Telegram da un bot tutto tuo, durante il tuo [orario di lavoro](work-hours.md). Ognuna include i pulsanti della dashboard: **Fallo**, **Posticipa**, **Chiedi modifiche**, **Segna come fatto**, **Non serve** e **Invia** per un messaggio precompilato. Per far leggere a The Machine le tue chat di Telegram, consulta [Chat di Telegram](telegram-chats.md).

È facoltativo: l’app per il telefono invia le stesse attività come notifiche.

## Cosa può inviare

Solo messaggi diretti a te, dal tuo bot. Per inviare un messaggio a chiunque altro, devi comunque approvare l’attività.

## Collega Telegram

Su una Machine ospitata:

1. Su Telegram, scrivi a @BotFather e invia /newbot. Copia il token che ti fornisce.
2. Nella pagina di configurazione, sotto **Aggiungi altro quando vuoi**, apri Telegram, incolla il token e premi **Aggiungi il mio bot**.

Puoi aggiungerlo quando vuoi.

Sul tuo computer, te lo chiede il programma di installazione oppure esegui `assistant telegram on` con il tuo ID utente Telegram.

## Un bot dedicato alle tue attività

Una volta attivato Telegram, The Machine può avere un bot che usa solo lei. I pulsanti funzionano sempre e puoi rispondere a **Chiedi modifiche** anche con un messaggio vocale.

1. Su Telegram, scrivi a @BotFather e invia /newbot. Copia il token che ti fornisce.
2. In Impostazioni, apri **Notifiche**, premi **Configura** accanto a Telegram, incolla il token e premi **Collega**.
3. Premi **Apri Telegram**, poi **Avvia** nel nuovo bot. Puoi farlo solo tu: il bot non risponde a nessun altro.

Da quel momento, le nuove attività, i promemoria e le domande arriveranno lì. Gli ultimi messaggi nel vecchio bot avranno un link alla dashboard al posto dei pulsanti. Non devi modificare altro in @BotFather.

## Chiedi qualsiasi cosa

Scrivi o di’ al bot quello che vuoi sapere: «Che cosa ho promesso a Sam?». Cerca nei tuoi messaggi, nelle riunioni, nelle persone e nelle attività.

- Il lavoro diventa un’attività e inizia subito: «Scrivi a Sam che venerdì va bene». Il risultato arriva su Telegram. Non viene inviato nulla senza il tuo OK.
- Foto e file: inviane uno insieme alla tua domanda oppure inoltra un messaggio e spiega cosa farne.
- Per continuare, basta scrivere. Ricorda gli ultimi messaggi per una settimana. Invia /new per ricominciare.

**Disconnetti**, nello stesso punto, ripristina il vecchio bot e rimuove il token dalla tua Machine.

## Rimuovi Telegram

- Su una Machine ospitata: premi **Disconnetti Telegram** nella pagina di configurazione. Il bot e il relativo token vengono rimossi dalla tua Machine.
- Sul tuo computer: `assistant telegram off`. Aggiungi `--remove-bot` per eliminare anche il bot dalla memoria.

## Elimina il bot su Telegram

Scrivi a @BotFather, invia /deletebot e seleziona il tuo bot.
