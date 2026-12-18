---
title: Slack
area: connections
summary: Leggi le conversazioni Slack a cui partecipi e invia messaggi a tuo nome dalla Posta in arrivo.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: f0a2d92c75e5b916
---
## Cosa legge

Le conversazioni di cui fai parte: canali, canali privati, messaggi diretti e messaggi di gruppo. Quando ti connetti, legge gli ultimi 7 giorni e poi tutti i nuovi messaggi. Non entra mai in un canale né apre una conversazione da sola. Legge i canali poco attivi circa una volta al giorno. Se un’attività ha bisogno dei messaggi più recenti, la Machine li legge subito.

Più avanti, importa un po’ alla volta circa un anno di messaggi meno recenti come [cronologia](history.md).

Le persone vengono mostrate con il loro nome e le app con il proprio, mai con un ID Slack. Se l’account Slack di una persona non esiste più, viene indicata come ex utente Slack.

## Cosa può inviare

Dalla [Posta in arrivo](people.md#reply-from-the-timeline), apri un canale Slack o un messaggio diretto di gruppo e scrivi nella casella in basso. Per rispondere a un messaggio specifico, passaci sopra con il puntatore e scegli **Rispondi nella conversazione**, oppure tocca il messaggio sul telefono. Il messaggio a cui stai rispondendo viene evidenziato con un contorno. Se rispondi a un messaggio già in una conversazione, la risposta resta lì. Seleziona **×** per tornare al canale.

Il messaggio non viene inviato finché non premi **Invia**. Con Invio vai a capo. Se scrivi `@name`, la persona non riceve una notifica. Se scrivi `@channel`, `@here` o `@everyone`, prima dell’invio compare un avviso. Se la connessione non può pubblicare o non fai più parte della conversazione, puoi solo leggerla.

Un’attività può comunque preparare una bozza di messaggio diretto per una persona. Se rispondi al messaggio Slack da cui è nata l’attività, la risposta viene inserita nella conversazione di quel messaggio. La bozza mostra **Nel thread** e aspetta la tua approvazione.

Le reazioni di Slack compaiono sul messaggio. Con **Accedi con Slack**, puoi aggiungere o rimuovere una tua reazione dalla dashboard. La reazione viene inviata solo quando la selezioni. Se avevi effettuato l’accesso prima che fossero aggiunte le reazioni, non vedrai il pulsante per reagire. La scheda Slack mostra **Riconnetti per aggiungere reazioni**. Riconnettiti quando vuoi aggiungerle. Con una chiave API Maton, Slack non può inviare reazioni.

## The Machine in Slack

Se il tuo team ha accesso a questa funzione, menziona The Machine o scrivile su Slack: risponderà la tua Machine. In **Connessioni**, **Chat**, **The Machine in Slack** trovi gli spazi di lavoro in cui è presente. Il proprietario o un amministratore di una Fleet di lavoro può premere **Aggiungi a Slack**. Si aprirà nel browser la pagina del tuo account, poi potrai autorizzare l’accesso in Slack. La funzione è in prova con alcuni team.

Chiedile quello che chiederesti a Claude o ChatGPT con The Machine collegata: quali attività hai in programma, cosa c’è per oggi, cosa ha scritto qualcuno, oppure di posticipare, rinominare o completare un’attività. Usa gli stessi strumenti, sulla tua Machine. Le operazioni che scrivono o inviano qualcosa diventano un’attività e non viene inviato nulla senza la tua approvazione. A un saluto, un grazie o **help** risponde subito.

## Cosa conserva

Quello che legge resta sulla tua Machine finché non lo elimini o non elimini la Machine. Il servizio di hosting non conserva copie dei tuoi messaggi né dati di accesso a Slack, e nessun modello di IA viene addestrato sui tuoi contenuti Slack. La Machine usa l’IA, che può sbagliare. Per questo non invia nulla senza la tua approvazione.

Quando arriva un messaggio, Slack comunica al servizio di hosting quale conversazione ha novità. Il servizio inoltra solo questa informazione alla tua Machine e non conserva nulla.

## Collegala

1. Vai su **Connessioni**, **Chat**, **Slack**, poi **Accedi con Slack** e autorizza l’accesso in Slack. Se usi il tuo computer, abbinalo prima al tuo account su themachine.computer.
2. Prima arrivano i nuovi messaggi e i messaggi diretti: poi viene letta la conversazione con un nuovo messaggio, di solito entro pochi minuti. Slack consente alle app di leggere circa una conversazione al minuto, quindi gli altri messaggi vengono importati nel giro di qualche ora.

Una connessione Maton già esistente continua a funzionare. Aprila in **Connessioni**, poi **Chat**, e premi **Accedi con Slack**. Accedi con lo stesso utente Slack e nello stesso spazio di lavoro per mantenere la cronologia e le impostazioni.

## Rimuovila

- Nella dashboard: vai su **Connessioni**, apri Slack, seleziona **Dettagli**, poi **Disconnetti**. Quello che ha già importato resta.
- Su una Machine ospitata puoi anche premere **Rimuovi** accanto a Slack nella pagina di configurazione.

## Disinstallala da Slack

Se hai effettuato l’accesso con Slack, apri la pagina Gestisci app dello spazio di lavoro in Slack e rimuovi The Machine. Smetterà subito di leggere e ti chiederà di accedere di nuovo. Quello che ha già importato resta. Se usi Maton, rimuovi la connessione Slack in Maton ed elimina la chiave API Maton che hai fornito. Un amministratore Slack può anche rimuovere una delle due app dallo spazio di lavoro, dalla sezione Gestisci app.
