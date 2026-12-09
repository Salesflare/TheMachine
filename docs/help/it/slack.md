---
title: Slack
area: connections
summary: I canali e i messaggi diretti a cui partecipi. Invia un messaggio diretto solo dopo la tua approvazione.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: fb272d630b59b5f2
---
## Cosa legge

Le conversazioni di cui fai parte: canali, canali privati, messaggi diretti e messaggi di gruppo. Quando colleghi Slack, legge gli ultimi 7 giorni; da quel momento, legge tutti i nuovi messaggi. Non entra mai in un canale né apre una conversazione da sola. Legge un canale poco attivo circa una volta al giorno; se un’attività ha bisogno dei messaggi più recenti, la Machine li legge subito.

In seguito, importa circa un anno di messaggi meno recenti come [cronologia](history.md), poco alla volta.

Le persone vengono indicate con il loro nome e le app con il proprio, mai con un ID Slack. Se l’account Slack di una persona non esiste più, viene indicata come ex utente Slack.

## Cosa può inviare

Può inviare un messaggio diretto a una persona, a tuo nome, solo dopo che lo approvi nell’attività. Se un’attività nasce da un messaggio Slack, la risposta viene inserita nel thread di quel messaggio, nella conversazione diretta o nel canale. La bozza indica **Nel thread**. Non crea mai un nuovo post in un canale.

## Cosa conserva

Quello che legge resta sulla tua Machine finché non lo elimini tu o non elimini la Machine. Il servizio di hosting non conserva copie dei tuoi messaggi né i dati di accesso a Slack, e nessun modello di IA viene addestrato sui tuoi messaggi Slack. La Machine usa l’IA, che può commettere errori, quindi puoi vedere ogni messaggio prima che venga inviato.

Quando arriva un messaggio, Slack comunica al servizio di hosting in quale conversazione ci sono novità. Il servizio invia solo questa informazione alla tua Machine e non conserva nulla.

## Collegalo

1. Vai su **Connessioni**, **Chat**, **Slack**, poi scegli **Accedi con Slack** e autorizza l’accesso in Slack. Se usi un computer tuo, prima associalo al tuo account su themachine.computer.
2. Per prima cosa arrivano i nuovi messaggi e i messaggi diretti: le conversazioni con nuovi messaggi vengono lette subito dopo, di solito entro pochi minuti. Slack consente alle app di leggere circa una conversazione al minuto, quindi gli altri messaggi vengono importati nell’arco di qualche ora.

Oppure usa una chiave API di Maton: accedi su maton.ai, collega Slack e copia la tua chiave API di Maton dalla Home. Poi apri **Oppure usa una chiave API di Maton** sotto Slack e incollala, oppure esegui `assistant connect slack` sul tuo computer. Una connessione Slack tramite Maton continua a funzionare come prima.

## Rimuovilo

- Nella dashboard: vai su **Connessioni**, apri Slack, scegli **Dettagli** e poi **Disconnetti**. I dati già importati restano.
- Su una Machine ospitata puoi anche premere **Rimuovi** accanto a Slack nella pagina di configurazione.

## Disinstalla Slack

Se hai effettuato l’accesso con Slack, apri la pagina Gestisci app del tuo workspace in Slack e rimuovi The Machine. La Machine smette subito di leggere i messaggi e ti chiede di accedere di nuovo; i dati già importati restano. Se usi Maton, rimuovi la connessione Slack in Maton ed elimina la chiave API di Maton che hai fornito. Anche un amministratore Slack può rimuovere una delle due app dal workspace, da Gestisci app.
