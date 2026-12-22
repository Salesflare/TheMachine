---
title: Slack
area: connections
summary: Leggi le conversazioni Slack a cui partecipi e invia messaggi a tuo nome dalla Posta in arrivo.
covers: connector:slack
code: assistant.py, next_actions.py, onboarding.py, slack_api.py
site: Connect, Remove
translated: 3643ad23d6cc9ee7
---
## Cosa legge

Le conversazioni di cui fai parte: canali, canali privati, messaggi diretti e messaggi di gruppo. Quando ti connetti, legge gli ultimi 7 giorni e poi tutti i nuovi messaggi. Non entra mai in un canale né apre una conversazione di sua iniziativa. Legge i canali poco attivi circa una volta al giorno. Se un’attività ha bisogno dei messaggi più recenti, la tua Machine li legge subito.

Circa un anno di messaggi più vecchi arriva in seguito, un po’ alla volta, come [cronologia](history.md).

Un messaggio inoltrato include il nome di chi l’ha scritto, un post di un’app include il suo contenuto e un file condiviso viene indicato con il suo nome. Il contenuto del file non viene letto.

Le persone sono indicate con il loro nome e le app con il loro, mai con un ID Slack. Se l’account Slack di una persona non esiste più, viene indicata come ex utente Slack.

## Cosa può inviare

Dalla [Posta in arrivo](people.md#reply-from-the-timeline), apri un canale Slack o un messaggio diretto di gruppo e scrivi nel campo in basso. Per rispondere a un messaggio specifico, passaci sopra con il puntatore e scegli **Rispondi nella conversazione**, oppure tocca il messaggio sul telefono. Il messaggio a cui stai rispondendo viene evidenziato con un contorno. Se rispondi a un messaggio che è già in una conversazione, la risposta resta in quella conversazione. Seleziona **×** per tornare al canale.

I messaggi non vengono inviati finché non premi **Invia**. Premi Invio per aggiungere una nuova riga. Se scrivi `@name`, la persona non riceverà una notifica. Se scrivi `@channel`, `@here` o `@everyone`, vedrai un avviso prima dell’invio. Se la connessione non può pubblicare o non fai più parte della conversazione, puoi solo leggerla.

Un’attività può comunque preparare una bozza di messaggio diretto per una persona. Se rispondi al messaggio Slack da cui proviene un’attività, la risposta viene inserita nella conversazione di quel messaggio. La bozza indica **Nel thread** e attende la tua approvazione.

Le reazioni di Slack compaiono sul messaggio. Con Accedi con Slack puoi aggiungere o rimuovere una tua reazione dalla dashboard. La reazione viene inviata solo quando la selezioni. Un accesso effettuato prima dell’introduzione delle reazioni non mostra il pulsante per reagire. La scheda Slack indica **Riconnetti per aggiungere reazioni**. Riconnettiti quando vuoi usare le reazioni. Una connessione Slack tramite una chiave API Maton non può inviare reazioni.

## The Machine in Slack

Se disponibile per il tuo team, menziona The Machine o scrivile in Slack: risponderà la tua Machine. In **Connessioni**, **Chat**, **The Machine in Slack** trovi gli spazi di lavoro in cui è presente. Chi possiede una Fleet di lavoro o ne è amministratore può premere **Aggiungi a Slack**: la pagina del tuo account si apre nel browser, poi puoi autorizzare l’accesso in Slack. Al momento è disponibile per alcuni team, mentre viene testata.

Chiedile quello che chiederesti a Claude o ChatGPT con The Machine collegata: quali attività hai in elenco, cosa c’è in programma per oggi, cosa ha scritto una persona, oppure di posticipare, rinominare o completare un’attività. Usa gli stessi strumenti di Claude o ChatGPT, sulla tua Machine. Le operazioni che scrivono o inviano qualcosa diventano un’attività e non viene inviato nulla senza la tua approvazione. A un saluto, un ringraziamento o a **help** risponde subito.

## Cosa conserva

Quello che legge resta sulla tua Machine finché non lo elimini o non elimini la Machine. Il servizio di hosting non conserva copie dei tuoi messaggi né i dati di accesso a Slack, e nessun modello di IA viene addestrato sui tuoi messaggi Slack. La Machine usa l’IA, che può commettere errori, quindi non viene inviato nulla senza la tua approvazione.

Quando arriva un messaggio, Slack comunica al servizio di hosting quale conversazione contiene novità. Il servizio trasmette solo questa informazione alla tua Machine e non conserva nulla.

## Connetti Slack

1. Vai in **Connessioni**, **Chat**, **Slack**, poi scegli **Accedi con Slack** e autorizza l’accesso in Slack. Se usi il tuo computer, prima abbinalo al tuo account su themachine.computer.
2. I nuovi messaggi e i messaggi diretti arrivano per primi: la conversazione con un nuovo messaggio viene letta subito dopo, in genere entro pochi minuti. Slack consente alle app di leggere circa una conversazione al minuto, quindi i messaggi più vecchi arrivano nell’arco di qualche ora.

Una connessione Maton esistente continuerà a funzionare. Aprila in **Connessioni**, poi **Chat**, e premi **Accedi con Slack**. Accedi con lo stesso utente Slack e nello stesso spazio di lavoro per conservare la cronologia e le impostazioni.

## Rimuovi la connessione

- Dalla dashboard: vai in **Connessioni**, apri Slack, scegli **Dettagli**, poi **Disconnetti**. I contenuti già importati restano.
- Su una Machine ospitata puoi anche premere **Rimuovi** accanto a Slack nella pagina di configurazione.

## Disinstalla da Slack

Se hai effettuato l’accesso con Slack, apri la pagina Gestisci app del tuo spazio di lavoro in Slack e rimuovi The Machine. Smetterà subito di leggere e ti chiederà di accedere di nuovo. I contenuti già importati restano. Se usi Maton, rimuovi la connessione Slack in Maton ed elimina la chiave API Maton che hai fornito. Un amministratore Slack può anche rimuovere una delle due app dallo spazio di lavoro, dalla sezione Gestisci app.
