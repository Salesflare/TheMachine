---
title: Slack
area: connections
summary: Leggi le conversazioni Slack a cui partecipi e invia messaggi a tuo nome dalla Posta in arrivo.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, machine/sources/slack_api.py
site: Connect, Remove
translated: 8953d0e8d7467a75
---
## Cosa legge

Le conversazioni di cui fai parte: canali, canali privati, messaggi diretti e messaggi di gruppo. Al momento della connessione legge gli ultimi 7 giorni, poi tutti i nuovi messaggi. Non entra mai in un canale né apre una conversazione di sua iniziativa. Legge un canale poco attivo circa una volta al giorno; quando un’attività ha bisogno degli ultimi messaggi, The Machine li legge subito.

In seguito arrivano anche circa un anno di messaggi meno recenti, come [cronologia](history.md), un po’ alla volta.

Un messaggio inoltrato include il nome di chi l’ha scritto, un post di un’app include il suo contenuto e un file condiviso include il suo nome. Il file in sé non viene letto.

Le persone vengono mostrate con il loro nome e le app con il proprio, mai con un ID Slack. Chi non ha più un account Slack viene indicato come ex utente Slack.

## Cosa può inviare

Dalla [Posta in arrivo](people.md#reply-from-the-timeline), apri un canale Slack o un messaggio diretto di gruppo e scrivi nel campo in basso. Per rispondere a un messaggio specifico, passaci sopra con il cursore e scegli **Rispondi nella conversazione**, oppure tocca il messaggio sul telefono. Il messaggio a cui rispondi viene evidenziato con un contorno. Se rispondi a un messaggio che è già in una conversazione, la risposta resta in quella conversazione. Seleziona **×** per tornare al canale.

Il messaggio non viene inviato finché non premi **Invia**; con Invio vai a capo. Se scrivi `@name`, la persona non riceve una notifica. Se scrivi `@channel`, `@here` o `@everyone`, prima dell’invio compare un avviso. Se la connessione non può pubblicare o non fai più parte della conversazione, puoi solo leggerla.

Un’attività può comunque preparare una bozza di messaggio diretto per una persona. La risposta al messaggio Slack da cui è nata un’attività viene inserita nella conversazione di quel messaggio. La bozza mostra **Nel thread** e aspetta la tua approvazione.

Le reazioni di Slack vengono mostrate sul messaggio. Con **Accedi con Slack**, puoi aggiungere o rimuovere una tua reazione dalla dashboard; viene inviata solo quando la selezioni. Se hai effettuato l’accesso prima che fossero aggiunte le reazioni, non vedrai il pulsante per reagire. La scheda Slack mostra **Riconnetti per aggiungere reazioni**; riconnettiti quando vuoi usarle. Slack collegato tramite una chiave API Maton non può inviare reazioni.

## The Machine in Slack

Se il tuo team la usa, menziona The Machine o scrivile su Slack e la tua Machine ti risponderà. In **Connessioni**, **Chat**, **The Machine in Slack** puoi vedere gli spazi di lavoro in cui è presente. Chi possiede una Fleet di lavoro o ne è amministratore può premere **Aggiungi a Slack**: nel browser si apre la pagina del tuo account, poi puoi autorizzarla in Slack. Per ora è disponibile per alcuni team, durante la fase di test.

Puoi chiederle quello che chiederesti a Claude o ChatGPT con The Machine collegata: quali attività hai da fare, cosa c’è in programma oggi, cosa ha scritto una persona oppure di posticipare, rinominare o completare un’attività. Usa gli stessi strumenti di Claude e ChatGPT, sulla tua Machine. Le attività che scrivono o inviano qualcosa diventano attività da fare e nulla viene inviato senza la tua conferma. A un saluto, un grazie o **aiuto** risponde subito.

Esempi e dettagli su come risponde in un canale: [Fai domande a The Machine su Slack e Telegram](ask-in-chat.md).

## Cosa conserva

Ciò che legge resta sulla tua Machine finché non lo elimini o non elimini la Machine. Il servizio di hosting non conserva copie dei tuoi messaggi né i dati di accesso a Slack, e nessun modello di IA viene addestrato sui tuoi messaggi Slack. The Machine usa l’IA, che può sbagliare, quindi nulla viene inviato senza la tua approvazione.

Quando arriva un messaggio, Slack comunica al servizio di hosting quale conversazione contiene novità. Il servizio inoltra solo questa informazione alla tua Machine e non conserva nulla.

## Collegare Slack

1. Vai in **Connessioni**, **Chat**, **Slack**, poi seleziona **Accedi con Slack** e autorizza l’accesso in Slack. Se usi il tuo computer, prima abbinalo al tuo account su themachine.computer.
2. I nuovi messaggi e i messaggi diretti arrivano per primi: la conversazione con un nuovo messaggio viene letta subito dopo, in genere entro pochi minuti. Slack permette alle app di leggere circa una conversazione al minuto, quindi gli altri messaggi vengono caricati nell’arco di qualche ora.

Una connessione Maton già esistente continua a funzionare. Aprila in **Connessioni**, poi **Chat**, e premi **Accedi con Slack**. Accedi con lo stesso utente Slack e nello stesso spazio di lavoro per conservare la cronologia e le impostazioni.

## Rimuovere la connessione

- Dalla dashboard: vai in **Connessioni**, apri Slack, seleziona **Dettagli** e poi **Disconnetti**. I contenuti già importati restano.
- Su una Machine ospitata puoi anche premere **Rimuovi** accanto alla connessione nella pagina di configurazione.

## Disinstallare Slack

Se hai effettuato l’accesso con Slack: apri la pagina Gestisci app del tuo spazio di lavoro in Slack e rimuovi The Machine. Smetterà subito di leggere e ti chiederà di accedere di nuovo; i contenuti già importati restano. Se usi Maton: rimuovi la connessione Slack in Maton ed elimina la chiave API Maton che hai fornito. Anche un amministratore Slack può rimuovere entrambe le app dallo spazio di lavoro, dalla sezione Gestisci app.
