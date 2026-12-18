---
title: Slack
area: connections
summary: Leggi le conversazioni Slack a cui partecipi e invia messaggi a tuo nome dalla Posta in arrivo.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: 0518bc059832e45b
---
## Cosa legge

Le conversazioni di cui fai parte: canali, canali privati, messaggi diretti e messaggi di gruppo. Quando ti connetti, legge gli ultimi 7 giorni e, da quel momento, tutti i nuovi messaggi. Non entra mai in un canale né apre una conversazione da sola. Un canale poco attivo viene letto circa una volta al giorno; se un’attività ha bisogno dei messaggi più recenti, The Machine li legge subito.

In seguito, arrivano gradualmente anche i messaggi più vecchi, fino a circa un anno fa, come [cronologia](history.md).

Le persone vengono mostrate con il loro nome e le app con il proprio, mai con un ID Slack. Se l’account Slack di una persona non esiste più, viene mostrata come ex utente Slack.

## Cosa può inviare

Dalla [Posta in arrivo](people.md#reply-from-the-timeline), apri un canale Slack o un messaggio diretto di gruppo e scrivi nella casella in basso. Per rispondere a un messaggio specifico, passaci sopra con il puntatore e scegli **Rispondi nella conversazione**, oppure tocca il messaggio sul telefono. Il messaggio a cui stai rispondendo viene evidenziato con un bordo. Se rispondi a un messaggio che è già in un thread, la risposta resta in quel thread. Seleziona **×** per tornare al canale.

I messaggi vengono inviati solo quando premi **Invia**; con Invio vai a capo. Se scrivi `@name`, la persona non riceve una notifica. Se scrivi `@channel`, `@here` o `@everyone`, prima dell’invio viene mostrato un avviso. Se la connessione non può pubblicare messaggi o non fai più parte della conversazione, puoi solo leggerla.

Un’attività può comunque preparare una bozza di messaggio diretto a una persona. Se rispondi al messaggio Slack da cui proviene un’attività, la risposta viene inserita nel thread di quel messaggio. La bozza mostra **Nel thread** e resta in attesa della tua approvazione.

Le reazioni di Slack vengono mostrate sul messaggio. Con Accedi con Slack, puoi aggiungere o rimuovere una tua reazione dalla dashboard; viene inviata solo quando la premi. Se hai effettuato l’accesso prima che fossero aggiunte le reazioni, non vedrai il pulsante per reagire. La scheda Slack mostra **Riconnetti per aggiungere reazioni**; riconnettiti quando vuoi usarle. Se Slack è stato collegato tramite una chiave API Maton, non è possibile inviare reazioni.

## Cosa conserva

I dati letti restano sulla tua Machine finché non li elimini o non elimini la Machine. Il servizio di hosting non conserva copie dei messaggi né i dati di accesso a Slack, e nessun modello di IA viene addestrato sui tuoi messaggi Slack. The Machine usa l’IA, che può sbagliare, quindi non viene inviato nulla senza la tua approvazione.

Quando arriva un messaggio, Slack comunica al servizio di hosting quale conversazione contiene novità. Il servizio inoltra solo questa informazione alla tua Machine e non conserva nulla.

## Collegala

1. Seleziona **Connessioni**, **Chat**, **Slack**, poi **Accedi con Slack** e autorizza l’accesso in Slack. Se usi il tuo computer, prima associala al tuo account su themachine.computer.
2. Prima vengono importati i nuovi messaggi e i messaggi diretti: una conversazione con un nuovo messaggio viene letta subito dopo, di solito entro pochi minuti. Slack consente alle app di leggere circa una conversazione al minuto, quindi i messaggi più vecchi arrivano nell’arco di qualche ora.

Una connessione Maton esistente continua a funzionare. Aprila in **Connessioni**, poi **Chat**, e premi **Accedi con Slack**. Accedi con lo stesso utente Slack e nello stesso spazio di lavoro per conservare la cronologia e le impostazioni.

## Rimuovila

- Dalla dashboard: seleziona **Connessioni**, apri Slack, seleziona **Dettagli**, poi **Disconnetti**. I dati già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Slack nella pagina di configurazione.

## Disinstallala da Slack

Se hai effettuato l’accesso con Slack, apri la pagina Gestisci app del tuo spazio di lavoro in Slack e rimuovi The Machine. Smetterà subito di leggere e ti chiederà di accedere di nuovo; i dati già importati restano. Se usi Maton, rimuovi la connessione Slack in Maton ed elimina la chiave API Maton che hai fornito. Un amministratore Slack può rimuovere una delle due app dallo spazio di lavoro, nella sezione Gestisci app.
