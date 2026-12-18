---
title: Slack
area: connections
summary: Leggi le conversazioni Slack a cui partecipi e invia messaggi a tuo nome dalla Posta in arrivo.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: c17781ad2df3d670
---
## Cosa legge

Le conversazioni di cui fai parte: canali, canali privati, messaggi diretti e messaggi di gruppo. Quando colleghi Slack, legge gli ultimi 7 giorni e poi tutti i nuovi messaggi. Non entra mai in un canale né apre una conversazione da sola. Legge un canale poco attivo circa una volta al giorno; se un’attività richiede i messaggi più recenti, The Machine li legge subito.

Circa un anno di messaggi meno recenti arriva in seguito tramite la [cronologia](history.md), un po’ alla volta.

Le persone vengono mostrate con il loro nome e le app con il loro, mai con un ID Slack. Se l’account Slack di una persona non esiste più, viene mostrata come ex utente Slack.

## Cosa può inviare

Dalla [Posta in arrivo](people.md#reply-from-the-timeline), apri un canale Slack o un messaggio diretto di gruppo e scrivi nel campo in basso. Per rispondere a un messaggio specifico, passaci sopra con il cursore e scegli **Rispondi nella conversazione**, oppure tocca il messaggio sul telefono. Il messaggio a cui stai rispondendo viene contornato. Se rispondi a un messaggio che è già in una conversazione, la risposta resta in quella conversazione. Seleziona **×** per tornare al canale.

Il messaggio non viene inviato finché non premi **Invia**; con Invio vai a capo. Se scrivi `@name`, la persona non riceve una notifica. Se scrivi `@channel`, `@here` o `@everyone`, prima dell’invio compare un avviso. Se la connessione non può inviare messaggi o non fai più parte della conversazione, puoi solo leggerla.

Un’attività può comunque preparare una bozza di messaggio diretto per una persona. Se rispondi al messaggio Slack da cui proviene un’attività, la risposta viene inserita nella conversazione di quel messaggio. La bozza mostra **Nel thread** e aspetta la tua approvazione.

Le reazioni Slack vengono mostrate sul messaggio. Con **Accedi con Slack**, puoi aggiungere o rimuovere una tua reazione dalla dashboard; viene inviata solo quando la selezioni. Se hai effettuato l’accesso prima che fossero aggiunte le reazioni, non vedrai il pulsante per reagire. La scheda Slack mostra **Riconnetti per aggiungere reazioni**; riconnetti Slack quando vuoi aggiungerle. Se Slack è stato letto tramite una chiave API Maton, non è possibile inviare reazioni.

## The Machine in Slack

Se il tuo team ha accesso a questa funzione, menziona The Machine o scrivile su Slack e la tua Machine ti risponderà. In **Connessioni** > **Chat** > **The Machine in Slack** puoi vedere le aree di lavoro a cui è collegata. Chi possiede una Fleet di lavoro o ha il ruolo di amministratore può premere **Aggiungi a Slack**: si apre nel browser la pagina del tuo account, poi puoi autorizzarla su Slack. La funzione è disponibile per alcuni team durante la fase di prova.

## Cosa conserva

Quello che legge resta sulla tua Machine finché non lo elimini o non elimini la Machine. Il servizio di hosting non conserva copie dei tuoi messaggi né i dati di accesso a Slack, e nessun modello di IA viene addestrato sui tuoi contenuti Slack. The Machine usa l’IA, che può commettere errori, quindi non invia nulla senza la tua approvazione.

Quando arriva un messaggio, Slack comunica al servizio di hosting quale conversazione contiene novità. Il servizio inoltra solo questa informazione alla tua Machine e non conserva nulla.

## Collega Slack

1. Vai in **Connessioni** > **Chat** > **Slack**, poi scegli **Accedi con Slack** e autorizza l’accesso su Slack. Se usi il tuo computer, prima collegalo al tuo account su themachine.computer.
2. Per prima cosa arrivano i nuovi messaggi e i messaggi diretti: una conversazione con un nuovo messaggio viene letta subito dopo, di solito entro pochi minuti. Slack consente alle app di leggere circa una conversazione al minuto, quindi i messaggi meno recenti vengono caricati nell’arco di qualche ora.

Una connessione Maton già esistente continua a funzionare. Aprila in **Connessioni** > **Chat** e premi **Accedi con Slack**. Accedi con lo stesso utente Slack nella stessa area di lavoro per conservare la cronologia e le impostazioni.

## Rimuovi Slack

- Nella dashboard: apri Slack da **Connessioni**, scegli **Dettagli** e poi **Disconnetti**. I contenuti già importati restano.
- Su una Machine ospitata puoi anche premere **Rimuovi** accanto a Slack nella pagina di configurazione.

## Disinstalla Slack

Se hai effettuato l’accesso con Slack, apri la pagina Gestisci app della tua area di lavoro su Slack e rimuovi The Machine. Smetterà subito di leggere e ti chiederà di accedere di nuovo; i contenuti già importati restano. Se usi Maton, rimuovi la connessione Slack in Maton ed elimina la chiave API Maton che hai fornito. Anche un amministratore Slack può rimuovere una delle due app dall’area di lavoro, nella sezione Gestisci app.
