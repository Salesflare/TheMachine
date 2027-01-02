---
title: Telegram
area: connections
summary: Ricevi le tue attività su Telegram con gli stessi pulsanti della dashboard e chiedi qualsiasi cosa a The Machine. È facoltativo.
covers: telegram
code: assistant.py, onboarding.py, cli.py, machine/app/telegram_own.py, machine/app/telegram_shared.py, machine/app/telegram_chat.py, dashboard/settings-telegram-own.js
site: Use a bot of your own, Add my bot, Add more any time, Disconnect Telegram
translated: 9f76a3bde95a2b41
---
## Cosa fa

Ricevi le tue attività su Telegram, durante il tuo [orario di lavoro](work-hours.md). Ognuna include gli stessi pulsanti della dashboard: **Fallo**, **Posticipa**, **Chiedi modifiche**, **Segna come fatto**, **Non serve** e **Invia** per un messaggio già pronto. Per far leggere a The Machine le tue chat di Telegram, consulta [Chat di Telegram](telegram-chats.md).

È facoltativo: l’app per il telefono invia le stesse attività come notifiche.

## Cosa può inviare

Solo i messaggi rivolti a te. Per inviare un messaggio a chiunque altro, serve comunque la tua approvazione nell’attività.

## Collegalo

Non c’è nulla da creare o copiare: The Machine ha un bot per tutti.

1. In **Impostazioni**, **Notifiche**, tocca **Collega** accanto a Telegram. Si aprirà Telegram sul bot di The Machine.
2. Tocca **Inizia** nel bot entro 10 minuti.
3. Controlla il nome nelle impostazioni. Se non è il tuo, tocca **Annulla**.

Su una Machine ospitata, trovi **Collega** anche nella pagina di configurazione. Sul tuo computer, prima [abbina la tua Machine a un account](friends.md#a-machine-on-your-own-computer). Non trovi **Collega**? Potrebbe essere necessario aggiornare la tua Machine. Un bot tuo funziona in entrambi i casi.

Puoi associare un account Telegram a una sola Machine. Se lo colleghi a un’altra Machine, la precedente smette di inviarti messaggi.

Il bot di The Machine inoltra i tuoi messaggi tramite i nostri server. Quello che invii viene cifrato per la tua Machine ed eliminato quando arriva, entro un massimo di 24 ore. Quello che la tua Machine ti invia viene inoltrato, ma non conservato. Se la tua Machine è spenta, il bot ti avvisa che il messaggio è in attesa. Con un bot tuo, i messaggi passano direttamente dalla tua Machine a Telegram. Telegram può leggere i messaggi inviati a qualsiasi bot e quelli ricevuti da un bot.

## Passa dal tuo bot a quello di The Machine

Il bot che hai creato continua a funzionare e non cambia nulla finché non decidi tu. Per passare al bot di The Machine, accanto a Telegram in **Impostazioni**, **Notifiche**, tocca **Usa il bot di The Machine**, poi **Inizia**. Se lì trovi il pulsante **Collega**, toccalo.

Da quel momento, le nuove attività arrivano dal bot di The Machine. Gli ultimi messaggi nel vecchio bot avranno un link alla dashboard al posto dei pulsanti. Nei primi 10 minuti, tocca **Annulla** per tornare al vecchio bot. Dopo, **Disconnetti** disattiva il bot di The Machine. Per aggiungere di nuovo il tuo bot, inserisci il relativo token.

## Usa invece un bot tuo

Su una Machine ospitata:

1. Su Telegram, scrivi a @BotFather e invia /newbot. Copia il token che ti dà.
2. Nella pagina di configurazione, sotto **Aggiungi altro in qualsiasi momento**, apri Telegram e seleziona **Usa un tuo bot**. Incolla il token e tocca **Aggiungi il mio bot**.

Puoi aggiungerlo quando vuoi.

Sul tuo computer, te lo chiede il programma di installazione oppure esegui `assistant telegram on` con il tuo ID utente Telegram.

## Cosa cambia in OpenClaw

Solo sul tuo computer e solo finché le tue attività passano dal bot di OpenClaw. Il programma di installazione imposta una volta due cose in OpenClaw, solo se non le avevi già configurate, e te lo dice:

- Anteprime dei link disattivate (`channels.telegram.linkPreview`). Altrimenti Telegram apre da solo il primo link di un messaggio, prima che tu lo tocchi.
- Una nota che indica a quale messaggio è stata data risposta (`logging.audit.messages`), se hai collegato [Salute della tua Machine](gateway-log.md). Resta sul tuo computer, senza il testo dei messaggi. Così puoi sapere se un messaggio è rimasto senza risposta.

Puoi ripristinare le impostazioni precedenti quando vuoi: The Machine non le imposterà di nuovo. Con un bot usato solo da The Machine (vedi sotto), non ne ha bisogno e non imposta nessuna delle due.

## Dai alle tue attività un bot tutto loro

Dopo aver attivato Telegram tramite il bot di OpenClaw, puoi creare un bot riservato a The Machine. In questo modo i suoi pulsanti funzionano sempre e puoi rispondere a **Chiedi modifiche** anche con un messaggio vocale.

1. Su Telegram, scrivi a @BotFather e invia /newbot. Copia il token che ti dà.
2. In **Impostazioni**, **Notifiche**, accanto a Telegram, tocca **Configura** o **Usa un tuo bot**, incolla il token e tocca **Collega**.
3. Tocca **Apri Telegram**, poi tocca **Inizia** nel nuovo bot. Puoi farlo solo tu: il bot non risponde a nessun’altra persona.

Da quel momento, le nuove attività, i promemoria e le domande arrivano lì. Gli ultimi messaggi nel vecchio bot avranno un link alla dashboard al posto dei pulsanti. Non devi modificare altro in @BotFather.

## Chiedile qualsiasi cosa

Nel bot di The Machine o nel tuo, scrivi o di’ quello che vuoi sapere: «Cosa ho promesso a Sam?». Cerca nei tuoi messaggi, nelle riunioni, tra le persone e nelle attività.

- Il lavoro diventa un’attività e inizia subito: «Scrivi a Sam che venerdì va bene». La risposta ti arriva su Telegram. Non viene inviato nulla senza il tuo OK.
- Foto e file: inviane uno insieme alla domanda oppure inoltra un messaggio e spiega cosa vuoi farne.
- Adesivi: invia un cuore, come adesivo o semplicemente come emoji, e riceverai un adesivo dal suo pacchetto di adesivi robot. Oppure chiedine uno: «Mandami un adesivo per fare festa». Se non trova un adesivo adatto, o ne invii uno mentre aspetta una risposta, lo manda nella chat. Puoi rispondere di sì scrivendo 👍, ma non con un adesivo.
- Reazioni, in fase di test per alcune persone: aggiungi una reazione a una risposta e la vedrai anche nell’app. Se reagisci a una domanda, la reazione vale come risposta. Le reazioni che aggiungi nell’app non vengono mostrate su Telegram. Vedi [Reagisci con un’emoji](main-chat.md#react-with-an-emoji).
- Se la tua Machine si sta riavviando o Telegram non funziona, riceverai la risposta quando sarà di nuovo disponibile. Se la risposta si interrompe durante l’invio, la tua Machine ti avvisa che potrebbe non esserti arrivata.
- Per continuare, basta scrivere. È la stessa conversazione di [Chat](main-chat.md) nell’app, che resta lì finché non la elimini. Invia /new per ricominciare.

Ecco cosa puoi chiedere, con alcuni esempi: [Fai domande a The Machine su Slack e Telegram](ask-in-chat.md).

**Disconnetti**, nella stessa sezione, ripristina il vecchio bot e rimuove il token dalla tua Machine.

## Rimuovilo

- Bot di The Machine: tocca **Disconnetti** accanto a Telegram in **Impostazioni**, **Notifiche**, oppure invia /disconnect al bot.
- Il tuo bot, su una Machine ospitata: nella pagina di configurazione, tocca **Disconnetti Telegram**. Il bot e il relativo token vengono rimossi dalla tua Machine.
- Il tuo bot, sul tuo computer: `assistant telegram off`. Aggiungi `--remove-bot` per rimuovere anche il bot.

## Elimina il tuo bot su Telegram

Scrivi a @BotFather, invia /deletebot e seleziona il tuo bot.
