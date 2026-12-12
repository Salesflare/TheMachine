---
title: Slack
area: connections
summary: Leggi le conversazioni Slack a cui partecipi e invia messaggi a tuo nome dalla Posta in arrivo.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: d84a4dd3068f6f84
---
## Cosa legge

Le conversazioni di cui fai parte: canali, canali privati, messaggi diretti e messaggi di gruppo. Legge gli ultimi 7 giorni quando ti connetti, poi tutti i nuovi messaggi. Non entra mai in un canale né apre una conversazione di propria iniziativa. Legge i canali inattivi circa una volta al giorno. Se un'attività ha bisogno dei messaggi più recenti, The Machine li legge subito.

In seguito arrivano, poco alla volta, circa un anno di messaggi precedenti, come [cronologia](history.md).

Le persone vengono mostrate con il proprio nome e le app con il loro, mai con un ID Slack. Se l'account Slack di una persona non esiste più, viene mostrata come ex utente Slack.

## Cosa può inviare

Dalla [Posta in arrivo](people.md#reply-from-the-timeline), apri un canale Slack o un messaggio diretto di gruppo e scrivi nel campo in basso. Per rispondere a un messaggio specifico, passaci sopra con il cursore e scegli **Rispondi nella conversazione**, oppure tocca il messaggio dal telefono. Il messaggio a cui rispondi viene evidenziato. Se rispondi a un messaggio che fa già parte di una conversazione, la risposta resta in quella conversazione. Seleziona **×** per tornare al canale.

I messaggi non vengono inviati finché non premi **Invia**. Con Enter vai a capo. Se scrivi `@name`, la persona non riceve una notifica. Se scrivi `@channel`, `@here` o `@everyone`, prima dell'invio compare un avviso. Se la connessione non può pubblicare messaggi o non fai più parte della conversazione, puoi solo leggerla.

Un'attività può comunque preparare un messaggio diretto per una persona. Se rispondi al messaggio Slack da cui proviene un'attività, la risposta viene inserita nella conversazione di quel messaggio. La bozza indica **Nel thread** e resta in attesa della tua approvazione.

Le reazioni di Slack vengono mostrate sul messaggio. Puoi aggiungere o rimuovere reazioni solo se hai già effettuato l'accesso con un account Slack che ha il permesso di aggiungerle. La connessione standard non richiede questo permesso.

## Cosa conserva

I dati che legge restano sulla tua Machine finché non li elimini o non elimini la Machine. Il servizio di hosting non conserva copie dei messaggi né i dati di accesso a Slack, e nessun modello di IA viene addestrato sui tuoi messaggi Slack. The Machine usa l'IA, che può sbagliare, quindi puoi controllare ogni messaggio prima che venga inviato.

Quando arriva un messaggio, Slack comunica al servizio di hosting quale conversazione contiene novità. Il servizio inoltra alla tua Machine solo questa informazione e non conserva nulla.

## Connetti Slack

1. Seleziona **Connessioni**, **Chat**, **Slack**, poi **Accedi con Slack** e autorizza l'accesso in Slack. Se usi il tuo computer, prima associala al tuo account su themachine.computer.
2. I nuovi messaggi e i messaggi diretti arrivano per primi: una conversazione con un nuovo messaggio viene letta subito dopo, di solito nel giro di pochi minuti. Slack consente alle app di leggere circa una conversazione al minuto, quindi i messaggi meno recenti arrivano nell'arco di qualche ora.

Oppure usa una chiave API di Maton: accedi su maton.ai, collega Slack e copia la chiave API di Maton dalla pagina iniziale. Poi apri **Oppure usa una chiave API di Maton** sotto Slack e incollala, oppure esegui `assistant connect slack` sul tuo computer. Una connessione a Slack tramite Maton continua a funzionare come prima.

## Rimuovi Slack

- Nella dashboard: apri Slack in **Connessioni**, seleziona **Dettagli** e poi **Disconnetti**. I dati già importati restano.
- Su una Machine ospitata puoi anche selezionare **Rimuovi** accanto a Slack nella pagina di configurazione.

## Disinstalla Slack

Se hai effettuato l'accesso con Slack: apri la pagina Gestisci app del tuo spazio di lavoro in Slack e rimuovi The Machine. Smette subito di leggere e ti chiede di accedere di nuovo. I dati già importati restano. Se usi Maton, rimuovi la connessione a Slack da Maton ed elimina la chiave API di Maton che hai fornito. Anche un amministratore Slack può rimuovere una delle due app dallo spazio di lavoro, dalla sezione Gestisci app.
