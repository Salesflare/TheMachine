---
title: Storico
area: connections
summary: Per impostazione predefinita, un anno di email, riunioni, chat e pagine Notion meno recenti, oppure tutto lo storico, per cercare, leggere e conoscere le persone. Mai un’attività.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 87395620bfa90c43
---
## Cosa conserva

La tua Machine importa circa un anno di email, riunioni, pagine [Notion](notion.md) e messaggi di WhatsApp, Slack e Teams, o anche di più se lo scegli (vedi Più indietro, sotto). Puoi trovarli con la ricerca, anche per significato. Le conversazioni li mostrano e il [Calendario](calendar.md) mostra le riunioni passate.

In **Connessioni** trovi per ogni connessione il periodo coperto, per esempio **Storico: fino a** novembre 2025.

## Cosa aggiunge al tuo Graph

Il tuo [Graph](graph.md) ne tiene conto: quanto sei in confidenza con le persone, quando hai parlato con loro l’ultima volta, chi conosce chi e le persone e le organizzazioni stesse. Anche la Cronologia della pagina di una persona o di un’organizzazione li mostra, così l’ultimo contatto è sempre visibile. Le risposte di Fleet di lavoro a domande come «chi conosce questa persona?» usano i dati degli account di lavoro, con le stesse [regole di condivisione](sharing-rules.md) delle nuove email.

Tiene conto degli ultimi 13 mesi circa. Lo storico più vecchio si può cercare e leggere.

## Cosa non fa mai

Non crea mai attività o promesse, non conta mai come contenuto nuovo, non avvia mai un controllo e non aggiunge mai nulla a un progetto. Lo storico personale resta privato, come le email personali.

A parte la ricerca per significato, il tuo modello IA lo legge solo in questi quattro casi:

- nei risultati di una ricerca, per esempio per una domanda che fai o un’attività in corso
- nelle email con i dettagli di una prenotazione, per [viaggi ed eventi](calendar.md#trips-and-events)
- in un [riepilogo per una riunione](calendar.md#ready-for-your-meetings): appunti delle riunioni precedenti e alcuni messaggi meno recenti con le persone che incontrerai
- una volta per casella di posta, nelle email che hai scritto tu, per imparare come lavori (vedi Note dalle email meno recenti, sotto)

## Quando viene elaborato

Inizia dopo la prima scansione dei messaggi e, per ogni connessione, solo dopo la prima settimana dall’aggiunta. Vale anche per le connessioni che aggiungi in seguito. L’elaborazione avviene lentamente in background e si interrompe durante un controllo o una sincronizzazione, quando un servizio chiede di rallentare o quando la tua Machine ha poco spazio. I nuovi messaggi hanno sempre la priorità.

Una volta importato lo storico di una casella di posta, la tua Machine legge ancora una volta le email conservate per trovare i dettagli di prenotazioni e biglietti. Così anche le prenotazioni meno recenti compaiono in [viaggi ed eventi](calendar.md#trips-and-events). L’elaborazione procede altrettanto lentamente e si interrompe per gli stessi motivi.

Usa gli accessi già autorizzati per ogni connessione. Non devi approvare nulla di nuovo.

## Note dalle email meno recenti

Una volta importati lo storico e le nuove email di una casella di posta, la tua Machine legge una volta le email che hai scritto tu e conserva informazioni su come lavori: tariffe e condizioni, come preferisci che vengano fatte le cose e di cosa ti occupi. Le trovi in **Apprendimento**, in **Cosa ho imparato**, ognuna con il giorno in cui l’hai scritta e le tue parole esatte. Puoi **Modifica** o **Rimuovi** ciascuna nota; una volta rimossa, non ricompare.

- Conta solo quello che hai scritto tu. Le richieste di altre persone non indicano come lavori.
- Ciò che hai detto a un cliente resta nella sua pagina Graph, a meno che quello che hai scritto non indichi che è il tuo modo di lavorare con tutti o che tu l’abbia detto solo ai tuoi colleghi. Più persone che lavorano per lo stesso cliente contano comunque come un solo cliente. Anche un accordo con un cliente resta suo, pure se ne hai parlato con un collega.
- Se un’email più recente che hai scritto modifica un’informazione, prevale quella più recente.
- Ogni casella di posta viene elaborata separatamente, in tutte le lingue in cui scrivi.
- Se hai scritto due volte la stessa regola, con parole diverse, da due punti di vista o in più parti (un obiettivo e il suo valore), viene conservata una sola volta.
- Se una nota dicesse solo «lui» o «lei», viene indicato chi è in base al tuo messaggio, oppure la nota viene esclusa.
- La distinzione tra lavoro e personale si basa sul motivo: una serata lasciata libera per il tuo coro è personale, anche se ne hai parlato con un cliente. Le note personali non vengono incluse nel lavoro.
- Non crea mai un’attività, una promessa o una risposta. Ciò che è finito resta finito.

L’elaborazione avviene in background dopo la prima scansione, rispetta i limiti del tuo piano come gli altri processi in background e usa al massimo 8 brevi passaggi per casella di posta. `history_notes: false` nel file delle impostazioni la disattiva.

## Più indietro

Circa un anno. Per modificare il periodo di una connessione, apri la relativa scheda in **Connessioni**, poi **Dettagli**, e scegli **Storico**: **Disattivata**, **1 anno**, **2 anni** o **Tutti**. Se scegli un periodo più lungo, l’importazione riprende da dove si era interrotta; se ne scegli uno più breve, i dati già importati restano. Sul tuo computer, `history_days` nel file delle impostazioni imposta il periodo per tutte le connessioni (0 lo disattiva, oppure `"all"`). Telegram e le altre fonti non importano lo storico meno recente.

**Tutti** importa tutti i dati disponibili nella fonte, con la stessa lentezza, dopo i nuovi messaggi e dopo il primo o il secondo anno di ogni altra connessione. Una casella con 100,000 email richiede circa un giorno e mezzo e da 0.3 a 1.5 GB di spazio su disco.

I messaggi di LinkedIn e X risalgono a 90 giorni fa. Vengono letti molto lentamente: pochi brevi passaggi all’ora, solo di giorno, e nessun passaggio per un giorno se il sito oppone resistenza. Così il tuo account resta al sicuro (`social_history_days`, 0 disattiva questa funzione).
