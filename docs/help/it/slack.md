---
title: Slack
area: connections
summary: Leggi le conversazioni Slack a cui partecipi e invia messaggi a tuo nome dalla Posta in arrivo.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, machine/sources/slack_api.py
site: Connect, Remove
translated: 2692138da5604a7c
---
## Cosa legge

Le conversazioni di cui fai parte: canali, canali privati, messaggi diretti e messaggi di gruppo. Quando ti connetti, legge gli ultimi 7 giorni, poi tutti i nuovi messaggi. Non entra mai in un canale né apre una conversazione da sola. Legge i canali poco attivi circa una volta al giorno; se un’attività ha bisogno degli ultimi messaggi, The Machine li legge subito.

Più avanti, importa circa un anno di messaggi meno recenti come [cronologia](history.md), poco alla volta.

Un messaggio inoltrato arriva con il nome di chi l’ha scritto, un post di un’app con il suo testo e un file condiviso con il suo nome. Il file in sé non viene letto.

Le persone vengono mostrate con il loro nome e le app con il proprio, mai con un ID Slack. Se l’account Slack di qualcuno non esiste più, viene indicato come ex utente Slack.

## Cosa può inviare

Dalla [Posta in arrivo](people.md#reply-from-the-timeline), apri un canale Slack o un messaggio diretto di gruppo e scrivi nel campo in basso. Per rispondere a un messaggio specifico, passaci sopra con il mouse e scegli **Rispondi nella conversazione**, oppure, dal telefono, tocca il messaggio. Il messaggio a cui stai rispondendo viene evidenziato con un contorno. Se rispondi a un messaggio già in una conversazione, la risposta resta lì. Seleziona **×** per tornare al canale.

Il messaggio non viene inviato finché non premi **Invia**. Invio aggiunge una nuova riga. Se scrivi `@name`, la persona non riceve una notifica. Se scrivi `@channel`, `@here` o `@everyone`, prima dell’invio compare un avviso. Se la connessione non può pubblicare o non fai più parte della conversazione, puoi solo leggerla.

Un’attività può comunque preparare una bozza di messaggio diretto per una persona. Se un’attività nasce da un messaggio Slack, la risposta viene inviata nella conversazione di quel messaggio. La bozza mostra **Nel thread** e resta in attesa della tua approvazione.

Le reazioni di Slack vengono mostrate sul messaggio. Con **Accedi con Slack**, puoi aggiungere o rimuovere una tua reazione dalla dashboard. La reazione viene inviata solo quando la selezioni. Se hai effettuato l’accesso prima che fossero aggiunte le reazioni, non vedrai il pulsante per reagire. La scheda Slack mostra **Ricollega per aggiungere reazioni**. Ricollegati quando vuoi aggiungerle. Se Slack è stato letto tramite una chiave API di Maton, non è possibile inviare reazioni.

## The Machine in Slack

Se la funzione è disponibile per il tuo team, menziona The Machine o scrivile in Slack: risponderà la tua Machine. In **Connessioni** > **Chat** > **The Machine in Slack** trovi gli spazi di lavoro a cui è collegata. Il proprietario o un amministratore di una Fleet di lavoro può premere **Aggiungi a Slack**. Nel browser si apre la pagina del tuo account, poi puoi autorizzare l’accesso in Slack. Durante la fase di prova, la funzione è disponibile solo per alcuni team.

Puoi chiederle quello che chiederesti a Claude o ChatGPT con The Machine collegata: quali attività hai da fare, cosa c’è in programma oggi, cosa ha scritto una persona oppure di posticipare, rinominare o completare un’attività. Usa gli stessi strumenti di Claude e ChatGPT, sulla tua Machine. Le richieste che prevedono di scrivere o inviare qualcosa diventano attività e nulla viene inviato senza la tua approvazione. A un saluto, un grazie o a **help** risponde subito.

## Cosa conserva

Quello che legge resta sulla tua Machine finché non lo elimini o non elimini la Machine. Il servizio di hosting non conserva copie dei tuoi messaggi né i dati di accesso a Slack, e nessun modello di IA viene addestrato sui tuoi dati Slack. The Machine usa l’IA, che può sbagliare, quindi nulla viene inviato senza la tua approvazione.

Quando arriva un messaggio, Slack comunica al servizio di hosting quale conversazione ha nuovi messaggi. Il servizio inoltra alla tua Machine solo questa informazione e non conserva nulla.

## Collegare Slack

1. Vai su **Connessioni** > **Chat** > **Slack**, poi scegli **Accedi con Slack** e autorizza l’accesso in Slack. Se usi un computer personale, prima abbina la tua Machine al tuo account su themachine.computer.
2. I nuovi messaggi e i messaggi diretti arrivano per primi: viene letta per prima una conversazione con un nuovo messaggio, di solito entro pochi minuti. Slack permette alle app di leggere circa una conversazione al minuto, quindi gli altri messaggi vengono importati nell’arco di qualche ora.

Una connessione Maton già esistente continua a funzionare. Aprila in **Connessioni** > **Chat** e premi **Accedi con Slack**. Accedi con lo stesso utente Slack nello stesso spazio di lavoro per conservare la cronologia e le impostazioni.

## Rimuovere la connessione

- Dalla dashboard: apri Slack in **Connessioni**, scegli **Dettagli**, poi **Disconnetti**. I dati già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Slack nella pagina di configurazione.

## Disinstallare Slack

Se hai effettuato l’accesso con Slack, apri la pagina Gestisci app del tuo spazio di lavoro in Slack e rimuovi The Machine. Smetterà subito di leggere e ti chiederà di accedere di nuovo. I dati già importati restano. Se usi Maton, rimuovi la connessione Slack in Maton ed elimina la chiave API Maton che hai fornito. Anche un amministratore Slack può rimuovere una delle due app dallo spazio di lavoro, dalla sezione Gestisci app.
