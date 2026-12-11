---
title: Slack
area: connections
summary: Leggi le conversazioni Slack di cui fai parte e invia messaggi a tuo nome dalla Posta in arrivo.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: c318882d06fc9c40
---
## Cosa legge

Le conversazioni di cui fai parte: canali, canali privati, messaggi diretti e messaggi di gruppo. Al momento della connessione legge gli ultimi 7 giorni, poi tutti i nuovi messaggi. Non entra mai in un canale né apre una conversazione di propria iniziativa. Un canale poco attivo viene letto circa una volta al giorno; quando un’attività ha bisogno dei messaggi più recenti, la Machine lo legge subito.

I messaggi più vecchi, fino a circa un anno, arrivano in seguito come [cronologia](history.md), poco per volta.

Le persone vengono mostrate con il loro nome e le app con il proprio, mai con un ID Slack. Chi non ha più un account Slack appare come ex utente Slack.

## Cosa può inviare

Dalla [Posta in arrivo](people.md#reply-from-the-timeline), apri un canale Slack o una chat di gruppo e scrivi nella casella in basso. Per rispondere a un messaggio specifico, passaci sopra con il cursore e scegli **Rispondi nella conversazione**, oppure tocca il messaggio sul telefono. Il messaggio a cui rispondi viene evidenziato con un bordo. Se rispondi a un messaggio già in un thread, la risposta resta in quel thread. Seleziona **×** per tornare al canale.

Il messaggio non viene inviato finché non premi **Invia**; con Invio vai a capo. Se digiti `@name`, la persona non riceve una notifica. Se digiti `@channel`, `@here` o `@everyone`, prima dell’invio compare un avviso. Se la connessione non può inviare messaggi o non fai più parte della conversazione, puoi solo leggerla.

Un’attività può comunque preparare una bozza di messaggio diretto a una persona. La risposta al messaggio Slack da cui nasce un’attività viene inserita nel thread di quel messaggio. La bozza mostra **Nel thread** e resta in attesa della tua approvazione.

## Cosa conserva

I dati che legge restano sulla tua Machine finché non li elimini o non elimini la Machine. Il servizio di hosting non conserva copie dei tuoi messaggi né i dati di accesso a Slack, e nessun modello di IA viene addestrato sui tuoi contenuti Slack. La Machine usa l’IA, che può sbagliare, quindi puoi controllare ogni messaggio prima che venga inviato.

Quando arriva un messaggio, Slack comunica al servizio di hosting quale conversazione ha nuovi messaggi. Il servizio trasmette solo questa informazione alla tua Machine e non conserva nulla.

## Connetti Slack

1. Apri **Connessioni**, **Chat**, **Slack**, poi Accedi con Slack e autorizza l’accesso in Slack. Sul tuo computer, prima associa la tua Machine al tuo account su themachine.computer.
2. I nuovi messaggi e i messaggi diretti arrivano per primi: le conversazioni con nuovi messaggi vengono lette per prime, di solito entro pochi minuti. Slack consente alle app di leggere circa una conversazione al minuto, quindi i messaggi più vecchi arrivano nel giro di qualche ora.

Oppure usa una chiave API di Maton: accedi su maton.ai, collega Slack e copia la chiave API Maton dalla pagina principale. Poi apri **Oppure usa una chiave API di Maton** sotto Slack e incollala, oppure esegui `assistant connect slack` sul tuo computer. Una connessione Slack tramite Maton continua a funzionare come prima.

## Rimuovi la connessione

- Nella dashboard: apri **Connessioni**, seleziona Slack, poi **Dettagli** e **Disconnetti**. I dati già importati restano.
- Su una Machine in hosting, puoi anche premere **Rimuovi** accanto a Slack nella pagina di configurazione.

## Disinstalla Slack

Se hai effettuato l’accesso con Slack, apri la pagina Gestisci app del tuo spazio di lavoro in Slack e rimuovi The Machine. La Machine smette subito di leggere e ti chiede di accedere di nuovo; i dati già importati restano. Se usi Maton, elimina la connessione Slack in Maton e la chiave API Maton che hai fornito. Anche un amministratore di Slack può rimuovere una delle due app dallo spazio di lavoro, dalla pagina Gestisci app.
