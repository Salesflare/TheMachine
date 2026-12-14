---
title: Slack
area: connections
summary: Leggi le conversazioni Slack a cui partecipi e invia messaggi dall’Inbox a tuo nome.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: 5bf3b07b04dc9495
---
## Cosa legge

Le conversazioni di cui fai parte: canali, canali privati, messaggi diretti e messaggi di gruppo. Quando ti connetti, legge gli ultimi 7 giorni, poi tutti i nuovi messaggi. Non entra mai in un canale né apre una conversazione da sola. Legge un canale poco attivo circa una volta al giorno; se un’attività richiede i messaggi più recenti, The Machine li legge subito.

In seguito arrivano i messaggi più vecchi, risalenti a circa un anno, come [cronologia](history.md), un po’ alla volta.

Le persone vengono mostrate con il loro nome e le app con il proprio, mai con un ID Slack. Se l’account Slack di una persona non esiste più, viene indicata come ex utente Slack.

## Cosa può inviare

Dall’[Inbox](people.md#reply-from-the-timeline), apri un canale Slack o un messaggio diretto di gruppo e scrivi nel campo in basso. Per rispondere a un messaggio specifico, passaci sopra con il mouse e scegli **Rispondi nella conversazione**, oppure tocca il messaggio sul telefono. Il messaggio a cui stai rispondendo viene evidenziato. Se rispondi a un messaggio già in una conversazione, la risposta resta in quella conversazione. Seleziona **×** per tornare al canale.

Il messaggio non viene inviato finché non premi **Invia**; con Invio vai a capo. Se scrivi `@name`, la persona non riceve una notifica. Se scrivi `@channel`, `@here` o `@everyone`, prima dell’invio compare un avviso. Se la connessione non può pubblicare o non fai più parte della conversazione, puoi solo leggerla.

Un’attività può comunque preparare una bozza di messaggio diretto a una persona. La risposta al messaggio Slack da cui proviene un’attività viene inserita nella conversazione di quel messaggio. La bozza indica **Nel thread** e resta in attesa della tua approvazione.

Le reazioni di Slack vengono mostrate sul messaggio. Con **Accedi con Slack**, puoi aggiungere o rimuovere una tua reazione dalla dashboard. La reazione viene inviata solo quando la selezioni. Se hai effettuato l’accesso prima che fossero aggiunte le reazioni, non vedrai il pulsante per reagire. La scheda Slack indica **Riconnetti per aggiungere reazioni**; riconnettiti quando vuoi usarle. Se Slack viene letto tramite una chiave API Maton, non è possibile inviare reazioni.

## Cosa conserva

I contenuti letti restano sulla tua Machine finché non li elimini o non elimini la Machine. Il servizio di hosting non conserva copie dei tuoi messaggi né le credenziali di accesso a Slack. Inoltre, nessun modello di IA viene addestrato sui tuoi contenuti Slack. The Machine usa l’IA, che può commettere errori, quindi puoi controllare ogni messaggio prima che venga inviato.

Quando arriva un messaggio, Slack comunica al servizio di hosting quale conversazione contiene novità. Il servizio inoltra solo questa informazione alla tua Machine e non conserva nulla.

## Connetti Slack

1. Seleziona **Connessioni**, **Chat**, **Slack**, poi **Accedi con Slack** e autorizza l’accesso in Slack. Se usi il tuo computer, prima associala al tuo account su themachine.computer.
2. Prima arrivano i nuovi messaggi e i messaggi diretti: una conversazione con un nuovo messaggio viene letta subito dopo, di solito entro pochi minuti. Slack consente alle app di leggere circa una conversazione al minuto, quindi i messaggi più vecchi arrivano nell’arco di alcune ore.

Una connessione Maton esistente continua a funzionare. Aprila in **Connessioni**, poi **Chat**, e premi **Accedi con Slack**. Accedi con lo stesso utente Slack e nello stesso workspace per conservare la cronologia e le impostazioni.

## Rimuovi Slack

- Dalla dashboard: seleziona **Connessioni**, apri Slack, scegli **Dettagli** e poi **Disconnetti**. I contenuti già importati restano.
- Se usi una Machine ospitata, puoi anche selezionare **Rimuovi** accanto a Slack nella pagina di configurazione.

## Disinstalla Slack

Se hai effettuato l’accesso con Slack, apri la pagina Gestisci app del tuo workspace in Slack e rimuovi The Machine. Smetterà subito di leggere e ti chiederà di accedere di nuovo; i contenuti già importati restano. Se usi Maton, rimuovi la connessione Slack in Maton ed elimina la chiave API Maton che hai fornito. Un amministratore Slack può anche rimuovere entrambe le app dal workspace, dalla sezione Gestisci app.
