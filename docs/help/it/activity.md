---
title: Movimenti
area: settings
summary: Un unico elenco, dal più recente, di tutto quello che la tua Machine ha fatto per te: messaggi, documenti, risposte di Fleet, apprendimenti, connessioni e altro.
covers: settings:activity
code: activity_log.py, dashboard/settings-activity.js
order: 2
keywords: log, history, audit, what did it do, sent, refused, blocked
translated: 5800e9964ab89419
---
## Cosa mostra

Apri **Impostazioni**, **Movimenti**. Ogni riga mostra una cosa che la tua Machine ha fatto, in ordine dal più recente, giorno per giorno:

- cosa ha fatto e come è andata: inviata, rifiutata, non riuscita o annullata; per un messaggio [programmato per l’invio](send-later.md), anche quando è stato programmato, modificato o annullato
- quando è successo, l’account o l’app usati e [cosa l’ha autorizzata](activity.md#what-allowed-it)
- un link alla relativa attività, se disponibile
- per un’IA a cui hai connesso la tua Machine, come ChatGPT o Claude: il nome seguito da **(IA connessa)**, per distinguerla dalla tua Machine

L’elenco include messaggi e risposte, modifiche a documenti e calendari, azioni sul web, correzioni unite, agenti di programmazione, domande e risposte di Fleet, apprendimenti inviati al team di The Machine, skill, importazioni di Graph, informazioni che hai chiesto alla tua chat di dimenticare (con **Annulla**), connessioni aggiunte o rimosse e ogni accesso del nostro team tramite [Accesso all’assistenza](get-support.md#support-access), inclusi quelli rifiutati.

## Cosa l’ha autorizzata

Per ogni messaggio, modifica a documenti o calendari, azione sul web e correzione unita, trovi cosa ne ha autorizzato l’esecuzione, così come è successo:

- **Approvato nell’attività** o **Approvato su Telegram**: hai toccato Invia, Conferma o Unisci
- **Approvato a voce**: hai detto di sì in Talk
- Per un’[IA connessa](ai-connections.md#send-when-i-say-so), Movimenti indica l’IA che ha richiesto l’invio e riporta le parole che ha comunicato. Puoi annullare l’invio qui finché non è iniziato. Le parole riportate non sono incluse nell’esportazione delle conoscenze.
- **Approvato con Siri**: hai dato l’ok alla conferma di Siri, nell’app per iPhone
- **Toccato «Fallo»**: hai toccato Fallo nell’attività
- **Chiesto in chat**: l’hai chiesto a parole, con l’inizio del tuo messaggio tra virgolette. La citazione compare solo finché quelle parole sono ancora nel tuo messaggio.
- **Ricontatto inviato da sola**, **Piccola correzione, unita da sola**, **Nuovo documento privato, creato da sola** o **Preparata in anticipo, da sola**: è stata una tua impostazione o una regola della tua Machine
- **Nessuna approvazione registrata**: non è stata registrata alcuna approvazione. L’azione compare anche nelle [segnalazioni di errore](error-reports.md), così possiamo trovare il passaggio che non ha funzionato.

Le azioni sul web includono anche l’esecuzione di un’attività che ha fatto clic o digitato su una pagina, con l’indicazione di cosa l’ha autorizzata. Le attività che proseguono dopo essere state posticipate mantengono l’autorizzazione precedente.

Le righe meno recenti, registrate prima di questa modifica, mantengono le diciture precedenti, come **Dopo il tuo OK**.

## Filtra l’elenco

Scegli un tipo dall’elenco in alto, come **Messaggi** o **Fleet**. **Rifiutato o bloccato** mostra solo le azioni non eseguite e il motivo. Tocca **Mostra altro** per caricare le righe meno recenti.

## Altri luoghi

La chat di un’attività racconta comunque la sua storia: Movimenti contiene un link per aprirla. In Fleet, **Movimenti** mostra le stesse righe relative alle tue Fleet e agli apprendimenti, con l’opzione **Ritira** per un apprendimento. In **Impostazioni**, **Sicurezza**, **Vedi ogni accesso in Movimenti** apre l’elenco degli accessi del nostro team.

Movimenti mostra solo quello che è successo. Non cambia mai cosa può fare la tua Machine.
