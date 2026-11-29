---
title: Cronologia
area: connections
summary: Circa un anno di email, riunioni e messaggi di WhatsApp, Slack e Teams da cercare e leggere, per conoscere le persone con cui lavori. Non crea mai attività.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails
translated: d3a8872155938421
---
## Cosa conserva

La tua Machine importa circa un anno di email, riunioni e messaggi di WhatsApp, Slack e Teams. Puoi trovarli con la ricerca, anche per significato; le conversazioni li mostrano e il [Calendario](calendar.md) mostra le riunioni passate.

In **Connessioni** puoi vedere fino a quando risale ogni connessione, per esempio **Cronologia: fino a** novembre 2025.

## Cosa aggiunge al tuo Graph

Il tuo [Graph](graph.md) ne tiene conto: quanto sei in contatto con le persone, quando ci hai parlato l’ultima volta, chi conosce chi, e le persone e le organizzazioni stesse. Lo mostra anche la Cronologia di una persona o di un’organizzazione, così l’ultimo contatto è sempre visibile. Le risposte del tuo Fleet alla domanda «chi conosce qualcuno?» usano queste informazioni dagli account di lavoro, con le stesse [regole di condivisione](sharing-rules.md) delle nuove email.

## Cosa non fa mai

Non crea mai attività o promesse, non conta mai come nuovo, non avvia mai un controllo e non aggiunge nulla a un progetto. La cronologia personale resta privata, come le email personali.

A parte la ricerca per significato, il tuo modello IA legge questi contenuti solo in quattro casi:

- ciò che trova una ricerca, per esempio per rispondere a una domanda o svolgere un’attività
- le email con i dettagli di una prenotazione, per [viaggi ed eventi](calendar.md#trips-and-events)
- un [promemoria per una riunione](calendar.md#ready-for-your-meetings): note di riunioni precedenti e alcuni messaggi meno recenti delle persone che incontrerai
- una volta per casella email, le email che hai scritto tu, per imparare come lavori (vedi Note dalle tue vecchie email, qui sotto)

## Quando viene eseguita

Inizia dopo la prima analisi dei messaggi. Per ogni connessione, inizia solo quando è trascorsa la prima settimana, anche se la aggiungi in seguito. Procede lentamente in background e si mette in pausa mentre è in corso un controllo o una sincronizzazione, quando un servizio chiede di rallentare o quando la tua Machine ha poco spazio. I nuovi messaggi hanno sempre la precedenza.

Quando la cronologia di una casella email è stata importata, la tua Machine rilegge una volta le email che conserva per cercare dettagli di prenotazioni e biglietti. Così anche le prenotazioni meno recenti compaiono in [viaggi ed eventi](calendar.md#trips-and-events). La lettura procede altrettanto lentamente e si interrompe per gli stessi motivi.

Usa gli accessi già concessi a ogni connessione. Non devi approvare nulla di nuovo.

## Note dalle tue vecchie email

Quando sono state importate la cronologia e le nuove email di una casella, la tua Machine legge una volta le email che hai scritto tu e conserva informazioni su come lavori: tariffe e condizioni, come preferisci che si facciano le cose e di cosa ti occupi. Le trovi in **Apprendimento**, sotto **Cosa ho imparato**. Ogni nota riporta il giorno in cui l’hai scritta e le tue parole. Puoi **Modifica** o **Rimuovi** qualsiasi nota; una nota rimossa non verrà ripristinata.

- Conta solo ciò che hai scritto tu. Una richiesta di un’altra persona non dice come lavori.
- Ciò che hai detto a un cliente resta nella sua pagina del Graph, a meno che il testo non mostri che è il tuo modo di lavorare con tutti o che tu l’abbia detto solo ai tuoi colleghi. Più persone della stessa azienda cliente contano comunque come un solo cliente. Anche un accordo per un cliente resta suo se ne hai parlato con un collega.
- Se una tua email più recente modifica un’informazione, prevale quella nuova.
- Ogni casella email viene elaborata separatamente, in tutte le lingue in cui scrivi.
- Se scrivi due volte la stessa regola con parole diverse, da due punti di vista o in parti separate, per esempio un obiettivo e il suo traguardo, viene conservata una sola volta.
- Una nota che direbbe solo «lui» o «lei» specifica di chi si tratta in base al messaggio, oppure omette il riferimento.
- La distinzione tra Lavoro e Personale dipende dal motivo: una serata che tieni libera per il coro è Personale, anche se ne hai parlato con un cliente. Le note personali restano fuori dal lavoro.
- Non crea mai attività, promesse o risposte. Ciò che è finito resta finito.

Viene eseguita in background dopo la prima analisi e rispetta i limiti del tuo piano come gli altri processi in background. Usa al massimo 8 brevi passaggi per casella email. `history_notes: false` nel file delle impostazioni la disattiva.

## Fino a quando risale

Circa un anno. Sul tuo computer, `history_days` nel file delle impostazioni modifica il periodo: 0 lo disattiva, fino a un massimo di 730 giorni. Telegram e le altre fonti non importano la cronologia meno recente.

I messaggi di LinkedIn e X risalgono a 90 giorni prima. Vengono letti molto lentamente: pochi brevi caricamenti all’ora, solo di giorno, e nessun caricamento per un giorno se il sito oppone resistenza, così il tuo account resta al sicuro (`social_history_days`, 0 lo disattiva).
