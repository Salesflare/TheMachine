---
title: Telegram
area: connections
summary: Ricevi le tue attività su Telegram, con gli stessi pulsanti della dashboard. Puoi anche chiedere qualsiasi cosa alla Machine tramite un bot creato da te. È facoltativo.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Add my bot, Add more any time, Disconnect Telegram
translated: 2d385d0461f784bd
---
## Cosa fa

Ricevi le tue attività su Telegram, da un bot creato da te, durante il tuo [orario di lavoro](work-hours.md). Ogni attività include gli stessi pulsanti della dashboard: **Fallo**, **Posticipa**, **Chiedi modifiche**, **Segna come fatto**, **Non serve** e **Invia** per un messaggio già pronto. Per far leggere alla Machine le tue chat di Telegram, consulta [Chat di Telegram](telegram-chats.md).

È facoltativo: l’app per il telefono invia le stesse attività come notifiche.

## Cosa può inviare

Solo messaggi diretti a te, dal tuo bot. Per inviare un messaggio a chiunque altro serve comunque la tua approvazione sull’attività.

## Collegalo

Su una Machine ospitata:

1. Su Telegram, scrivi a @BotFather e invia /newbot. Copia il token che ti dà.
2. Nella pagina di configurazione, sotto **Aggiungi altro quando vuoi**, apri Telegram, incolla il token e premi **Aggiungi il mio bot**.

Puoi aggiungerlo quando vuoi.

Sul tuo computer, te lo chiede il programma di installazione oppure esegui `assistant telegram on` con il tuo ID utente Telegram.

## Cosa cambia in OpenClaw

Solo sul tuo computer e solo finché le tue attività passano dal bot di OpenClaw. Il programma di installazione imposta una volta due cose in OpenClaw, solo se non le avevi già configurate, e te lo dice:

- Anteprime dei link disattivate (`channels.telegram.linkPreview`). Altrimenti Telegram apre da solo il primo link di un messaggio, prima che tu lo tocchi.
- Una nota che indica a quale messaggio è stata data risposta (`logging.audit.messages`), se hai collegato [Salute della tua Machine](gateway-log.md). Resta sul tuo computer, senza il testo dei messaggi. Così puoi sapere se un messaggio è rimasto senza risposta.

Puoi ripristinare le impostazioni precedenti quando vuoi: The Machine non le imposterà di nuovo. Con un bot usato solo da The Machine (vedi sotto), non ne ha bisogno e non imposta nessuna delle due.

## Dai alle tue attività un bot tutto loro

Dopo aver attivato Telegram, la Machine può avere un bot che usa solo lei. I suoi pulsanti funzionano sempre e puoi rispondere a **Chiedi modifiche** anche con un messaggio vocale.

1. Su Telegram, scrivi a @BotFather e invia /newbot. Copia il token che ti dà.
2. In Impostazioni, **Notifiche**, accanto a Telegram, premi **Configura**, incolla il token e premi **Collega**.
3. Premi **Apri Telegram**, poi **Avvia** nel nuovo bot. Puoi farlo solo tu: il bot non risponde a nessun altro.

Da quel momento, le nuove attività, i promemoria e le domande arrivano lì. Gli ultimi messaggi nel vecchio bot avranno un link alla dashboard al posto dei pulsanti. Non devi modificare altro in @BotFather.

## Chiedile qualsiasi cosa

Nel bot, scrivi o pronuncia quello che vuoi sapere: «Cosa ho promesso a Sam?». Cerca tra i tuoi messaggi, le riunioni, le persone e le attività.

- Il lavoro diventa un’attività e inizia subito: «Scrivi a Sam che venerdì va bene». La risposta ti arriva su Telegram. Non viene inviato nulla senza il tuo OK.
- Foto e file: inviane uno insieme alla domanda oppure inoltra un messaggio e spiega cosa vuoi farne.
- Se la tua Machine si sta riavviando o Telegram non funziona, la risposta arriva quando entrambi sono di nuovo disponibili.
- Per continuare, basta scrivere. Ricorda gli ultimi messaggi per una settimana. Invia /new per ricominciare.

Ecco cosa puoi chiedere, con alcuni esempi: [Fai domande a The Machine su Slack e Telegram](ask-in-chat.md).

**Disconnetti**, nella stessa sezione, ripristina il vecchio bot e rimuove il token dalla tua Machine.

## Rimuovilo

- Su una Machine ospitata: premi **Disconnetti Telegram** nella pagina di configurazione. Il bot e il suo token vengono rimossi dalla tua Machine.
- Sul tuo computer: `assistant telegram off`. Aggiungi `--remove-bot` per dimenticare anche il bot.

## Elimina il bot su Telegram

Scrivi a @BotFather, invia /deletebot e seleziona il tuo bot.
