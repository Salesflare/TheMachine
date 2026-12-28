---
title: Movimenti
area: settings
summary: Un unico elenco di tutto ciò che The Machine ha fatto per te, dal più recente al meno recente: messaggi, documenti, risposte di Fleet, apprendimenti, connessioni e altro.
covers: settings:activity
code: machine/runs/activity_log.py, dashboard/settings-activity.js
order: 2
keywords: log, history, audit, what did it do, sent, refused, blocked
translated: 9047874a3edebf75
---
## Cosa mostra

Apri **Impostazioni**, **Movimenti**. Ogni riga mostra un’attività svolta da The Machine, in ordine cronologico inverso e raggruppata per giorno:

- cosa ha fatto e come è finita: inviata, rifiutata, non riuscita o annullata; per un messaggio [programmato per dopo](send-later.md), anche quando è stato programmato, modificato o annullato
- quando è successo e quale account o app ha usato, oltre a [cosa l’ha permesso](activity.md#what-allowed-it)
- un link all’attività corrispondente, se presente
- per un’IA che hai collegato, come ChatGPT o Claude: il suo nome seguito da **(IA collegata)**, così puoi distinguerla da The Machine

L’elenco include messaggi e risposte, modifiche a documenti e calendari, azioni sul web, correzioni unite, agenti di programmazione, domande e risposte di Fleet, apprendimenti inviati al team di The Machine, skill, importazioni nel Graph, informazioni che hai chiesto alla tua chat di dimenticare (con **Annulla**), connessioni aggiunte o rimosse e ogni accesso del nostro team tramite [Accesso per l’assistenza](get-support.md#support-access), anche quelli rifiutati.

## Cosa ha permesso l’azione

Per ogni messaggio, modifica a documenti o calendari, azione sul web e correzione unita, trovi indicato cosa ne ha permesso l’esecuzione:

- **Approvato nell’attività** o **Approvato su Telegram**: hai toccato Invia, Conferma o Unisci
- **Approvato a voce**: hai risposto di sì in Parla
- Per un’[IA collegata](ai-connections.md#send-when-i-say-so), Movimenti indica l’IA che ha richiesto l’invio e riporta le parole che ha dichiarato. Puoi annullare l’invio da qui finché non è iniziato. Le parole riportate non sono incluse nell’esportazione delle conoscenze.
- **Approvato con Siri**: hai confermato la richiesta di Siri nell’app per iPhone
- **Toccato «Fallo»**: hai toccato Fallo nell’attività
- **Chiesto in chat**: l’hai chiesto a parole, con l’inizio del tuo messaggio tra virgolette. La citazione è visibile solo finché quelle parole sono ancora nel tuo messaggio.
- **Ricontatto inviato da sola**, **Piccola correzione, unita da sola**, **Nuovo documento privato, creato da sola** o **Preparata in anticipo, da sola**: è stata un’impostazione tua o una regola di The Machine
- **Nessuna approvazione registrata**: non è stata registrata alcuna approvazione. L’attività viene aggiunta anche alle nostre [segnalazioni di errore](error-reports.md), così possiamo individuare il passaggio che non è andato a buon fine.

Le azioni sul web mostrano anche l’esecuzione di un’attività che ha fatto clic o digitato su una pagina, insieme a cosa l’ha permessa. Le attività che proseguono dopo essere state posticipate mantengono l’autorizzazione precedente al posticipo.

Le righe meno recenti, registrate prima che iniziassimo a salvare queste informazioni, mantengono la dicitura precedente, per esempio **Dopo il tuo OK**.

## Filtra l’elenco

Scegli un tipo nell’elenco in alto, per esempio **Messaggi** o **Fleet**. **Rifiutato o bloccato** mostra solo le attività non eseguite e il motivo. **Mostra altro** carica le righe meno recenti.

## Altri luoghi

La chat di un’attività racconta comunque la sua storia, e Movimenti contiene un link per aprirla. In Fleet, **Movimenti** mostra le stesse righe relative alle tue Fleet e ai tuoi apprendimenti, con **Ritira** per un apprendimento. In Impostazioni, **Sicurezza**, **Vedi ogni accesso in Movimenti** apre l’elenco degli accessi del nostro team.

Movimenti mostra solo ciò che è successo. Non cambia mai ciò che The Machine può fare.
