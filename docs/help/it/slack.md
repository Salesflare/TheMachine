---
title: Slack
area: connections
summary: Leggi le conversazioni Slack a cui partecipi e invia messaggi a tuo nome dalla Posta in arrivo.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: 4d32dda44775365b
---
## Cosa legge

Le conversazioni di cui fai parte: canali, canali privati, messaggi diretti e messaggi di gruppo. Legge gli ultimi 7 giorni quando colleghi Slack, poi tutti i nuovi messaggi. Non entra mai in un canale né apre una conversazione di sua iniziativa. Legge un canale poco attivo circa una volta al giorno; se un’attività richiede i messaggi più recenti, The Machine li legge subito.

In seguito, importa i messaggi più vecchi, fino a circa un anno, un po’ alla volta come [cronologia](history.md).

Le persone sono mostrate con il loro nome e le app con il proprio, mai con un ID Slack. Se l’account Slack di una persona non esiste più, viene indicata come persona che non usa più Slack.

## Cosa può inviare

Dalla [Posta in arrivo](people.md#reply-from-the-timeline), apri un canale Slack o un messaggio diretto di gruppo e scrivi nel campo in basso. Per rispondere a un messaggio specifico, passaci sopra con il puntatore e scegli **Rispondi nella conversazione**, oppure tocca il messaggio dal telefono. Il messaggio a cui stai rispondendo viene evidenziato. Se rispondi a un messaggio che è già in una conversazione, la risposta resta in quella conversazione. Seleziona **×** per tornare al canale.

Il messaggio viene inviato solo quando premi **Invia**; Invio aggiunge una nuova riga. Se scrivi `@name`, la persona non riceve una notifica. Se scrivi `@channel`, `@here` o `@everyone`, vedrai un avviso prima di inviare. Se la connessione non può pubblicare messaggi o non fai più parte della conversazione, puoi solo leggerla.

Un’attività può comunque preparare una bozza di messaggio diretto a una persona. Se rispondi al messaggio Slack da cui proviene un’attività, la risposta viene inserita nella conversazione di quel messaggio. La bozza mostra **Nel thread** e aspetta la tua approvazione.

Le reazioni di Slack vengono mostrate sul messaggio. Con Accedi con Slack, puoi aggiungere o rimuovere una tua reazione dalla dashboard; viene inviata solo quando la selezioni. Se hai effettuato l’accesso prima che fossero aggiunte le reazioni, non vedrai il pulsante per reagire. La scheda Slack mostra **Riconnetti per aggiungere reazioni**; riconnettiti quando vuoi aggiungerle. Slack collegato tramite una chiave API di Maton non può inviare reazioni.

## Cosa conserva

Ciò che legge resta sulla tua Machine, finché non lo elimini o non elimini la Machine. Il servizio di hosting non conserva copie dei tuoi messaggi né i dati di accesso a Slack, e nessun modello di IA viene addestrato sui tuoi messaggi Slack. The Machine usa l’IA, che può sbagliare, quindi puoi controllare ogni messaggio prima che venga inviato.

Quando arriva un messaggio, Slack comunica al servizio di hosting quale conversazione contiene novità. Il servizio inoltra solo questa informazione alla tua Machine e non conserva nulla.

## Collegare Slack

1. Seleziona **Connessioni**, **Chat**, **Slack**, poi Accedi con Slack e autorizza l’accesso in Slack. Se usi il tuo computer, prima abbinalo al tuo account su themachine.computer.
2. I nuovi messaggi e i messaggi diretti vengono importati per primi: la conversazione con un nuovo messaggio viene letta dopo, di solito entro pochi minuti. Slack consente alle app di leggere circa una conversazione al minuto, quindi i messaggi più vecchi vengono importati nell’arco di qualche ora.

Oppure usa una chiave API di Maton: accedi su maton.ai, collega Slack e copia la tua chiave API di Maton dalla pagina Home. Poi, sotto Slack, apri **Oppure usa una chiave API di Maton** e incollala, oppure esegui `assistant connect slack` sul tuo computer. Slack collegato tramite Maton continua a funzionare come prima.

## Rimuovere Slack

- Dalla dashboard: seleziona **Connessioni**, apri Slack, seleziona **Dettagli**, poi **Disconnetti**. I dati già importati restano.
- Se usi una Machine ospitata, puoi anche selezionare **Rimuovi** accanto a Slack nella pagina di configurazione.

## Disinstallare Slack

Se hai effettuato l’accesso con Slack, apri la pagina Gestisci app del tuo spazio di lavoro in Slack e rimuovi The Machine. Smetterà subito di leggere i messaggi e ti chiederà di accedere di nuovo; i dati già importati restano. Se usi Maton, rimuovi la connessione a Slack in Maton ed elimina la chiave API di Maton che hai fornito. Un amministratore Slack può anche rimuovere entrambe le app dallo spazio di lavoro, dalla sezione Gestisci app.
