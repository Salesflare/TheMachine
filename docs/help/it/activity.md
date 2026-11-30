---
title: Movimenti
area: settings
summary: Un unico elenco, dal più recente, di tutto ciò che la tua Machine ha fatto per te: messaggi, documenti, risposte di Fleet, apprendimenti, connessioni e altro.
covers: settings:activity
code: activity_log.py, dashboard/settings-activity.js
order: 2
keywords: log, history, audit, what did it do, sent, refused, blocked
translated: a1d2f4138bada157
---
## Cosa mostra

Apri **Impostazioni** e poi **Movimenti**. Ogni riga mostra un’azione della tua Machine, in ordine dal più recente, raggruppata per giorno:

- cosa ha fatto e come è andata: inviata, rifiutata, non riuscita o annullata; per un messaggio [inviato più tardi](send-later.md), anche quando è stato programmato, modificato o annullato
- quando è successo, quale account o app ha usato e [cosa ha autorizzato l’azione](activity.md#what-allowed-it)
- un link alla relativa attività, se presente
- per un’IA che hai collegato, come ChatGPT o Claude: il suo nome seguito da **(IA connessa)**, così puoi distinguerla dalla tua Machine

L’elenco include messaggi e risposte, modifiche a documenti e calendari, azioni sul web, correzioni unite, agenti di programmazione, domande e risposte di Fleet, apprendimenti inviati al team di The Machine, skill, importazioni da Graph, informazioni che hai chiesto alla chat di dimenticare (con **Annulla**), connessioni aggiunte o rimosse e ogni accesso del nostro team tramite [Accesso dell’assistenza](get-support.md#support-access), inclusi quelli rifiutati.

## Cosa ha autorizzato l’azione

Ogni messaggio, modifica a un documento o a un calendario, azione sul web e correzione unita indica cosa l’ha autorizzata, al momento in cui è avvenuta:

- **Approvato nell’attività** o **Approvato su Telegram**: hai toccato Invia, Conferma o Unisci
- **Approvato a voce**: hai detto sì in Talk
- **Approvato con Siri**: hai confermato direttamente con Siri nell’app per iPhone
- **Toccato «Fallo»**: hai toccato Fallo sull’attività
- **Chiesto in chat**: l’hai chiesto a parole, con l’inizio del tuo messaggio tra virgolette. La citazione è visibile solo finché quelle parole restano nel tuo messaggio.
- **Ricontatto inviato da sola**, **Piccola correzione, unita da sola**, **Nuovo documento privato, creato da sola** o **Preparata in anticipo, da sola**: l’azione è stata consentita da un’impostazione tua o da una regola della tua Machine
- **Nessuna approvazione registrata**: non è stata registrata alcuna approvazione. L’azione viene inclusa anche nelle [segnalazioni di errore](error-reports.md), così possiamo capire cosa è andato storto.

Le azioni sul web mostrano anche l’esecuzione di un’attività che ha fatto clic o digitato su una pagina, insieme a ciò che l’ha autorizzata. Le attività che proseguono dopo un posticipo mantengono la stessa autorizzazione di prima.

Le righe più vecchie, create prima che queste informazioni venissero registrate, mantengono le diciture precedenti, come **Dopo il tuo OK**.

## Filtra l’elenco

Scegli un tipo dall’elenco in alto, come **Messaggi** o **Fleet**. **Rifiutato o bloccato** mostra solo le azioni non andate a buon fine e il motivo. Tocca **Mostra altro** per caricare le righe più vecchie.

## Altri luoghi

La chat di un’attività racconta comunque la sua storia; Movimenti contiene un link. In Fleet, **Movimenti** mostra le stesse righe per le tue Fleet e i tuoi apprendimenti; per un apprendimento puoi usare **Ritira**. In **Impostazioni**, apri **Sicurezza** e tocca **Vedi ogni accesso in Movimenti** per vedere gli accessi del nostro team.

Movimenti mostra solo ciò che è successo. Non cambia mai ciò che la tua Machine può fare.
