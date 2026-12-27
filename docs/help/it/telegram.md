---
title: Telegram
area: connections
summary: Ricevi le tue attività su Telegram con gli stessi pulsanti della dashboard e fai qualsiasi domanda alla tua Machine tramite un bot personale. È facoltativo.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
translated: d51225b1e54e4973
---
## Cosa fa

Ricevi le tue attività su Telegram da un bot personale, durante il tuo [orario di lavoro](work-hours.md). Ognuna include i pulsanti della dashboard: **Fallo**, **Posticipa**, **Chiedi modifiche**, **Segna come fatto**, **Non serve** e **Invia** per un messaggio preparato. Per consentire alla tua Machine di leggere le tue chat di Telegram, consulta [Chat di Telegram](telegram-chats.md).

È facoltativo: l’app per telefono invia le stesse attività come notifiche.

## Cosa può inviare

Solo messaggi a te, dal tuo bot personale. Per inviare un messaggio a chiunque altro, serve comunque la tua approvazione sull’attività.

## Collegalo

Su una Machine in hosting:

1. Su Telegram, scrivi a @BotFather e invia /newbot. Copia il token che ti fornisce.
2. Nella pagina di configurazione, sotto **Aggiungi altro in qualsiasi momento**, apri Telegram, incolla il token e premi **Aggiungi il mio bot**.

Puoi aggiungerlo quando vuoi.

Sul tuo computer, te lo chiede il programma di installazione. In alternativa, esegui `assistant telegram on` con il tuo ID utente Telegram.

## Crea un bot dedicato alle tue attività

Dopo aver collegato Telegram, la tua Machine può avere un bot dedicato. I suoi pulsanti funzioneranno sempre e potrai rispondere a **Chiedi modifiche** anche con un messaggio vocale.

1. Su Telegram, scrivi a @BotFather e invia /newbot. Copia il token che ti fornisce.
2. In Impostazioni, apri **Notifiche**. Accanto a Telegram, premi **Configura**, incolla il token e premi **Collega**.
3. Premi **Apri Telegram**, poi **Inizia** nel nuovo bot. Puoi farlo solo tu: il bot non risponde a nessun altro.

Da quel momento, le nuove attività, i promemoria e le domande arriveranno lì. Ai messaggi più recenti del vecchio bot verrà aggiunto un link alla dashboard al posto dei pulsanti. Non serve modificare altro in @BotFather.

## Chiedile qualsiasi cosa

Nel bot, scrivi o pronuncia la tua domanda: «Che cosa ho promesso a Sam?». La tua Machine cerca nei tuoi messaggi, nelle riunioni, tra le persone e nelle attività.

- Il lavoro diventa un’attività e inizia subito: «Scrivi a Sam che venerdì va bene». Il risultato ti arriva su Telegram. Non viene inviato nulla senza la tua conferma.
- Foto e file: inviane uno con la tua domanda oppure inoltra un messaggio e indica cosa farne.
- Se la tua Machine si sta riavviando o Telegram non è disponibile, la risposta arriverà quando saranno di nuovo disponibili.
- Per continuare, scrivi un altro messaggio. La tua Machine ricorda gli ultimi messaggi per una settimana. Invia /new per ricominciare.

**Disconnetti**, nello stesso punto, ripristina il vecchio bot e rimuove il token dalla tua Machine.

## Rimuovilo

- Su una Machine in hosting: premi **Disconnetti Telegram** nella pagina di configurazione. Il bot e il relativo token vengono rimossi dalla tua Machine.
- Sul tuo computer: `assistant telegram off`. Aggiungi `--remove-bot` per eliminare anche il bot dalla memoria.

## Elimina il bot su Telegram

Scrivi a @BotFather, invia /deletebot e seleziona il tuo bot.
