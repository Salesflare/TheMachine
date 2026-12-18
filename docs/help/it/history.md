---
title: Storico
area: connections
summary: Per impostazione predefinita, conserva un anno di email, riunioni, chat e pagine Notion meno recenti, oppure tutto lo storico, per cercare, leggere e conoscere le persone della tua rete. Non crea mai attività.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 18f25c02a31809b0
---
## Cosa conserva

La tua Machine importa circa un anno di email, riunioni, pagine [Notion](notion.md) e messaggi di WhatsApp, Slack e Teams, oppure un periodo più lungo se lo scegli (vedi Quanto indietro, qui sotto). Puoi trovarli con la ricerca, anche per significato, nelle conversazioni e nel [Calendario](calendar.md) per le riunioni passate.

In **Connessioni**, ogni connessione indica fino a che data arriva, per esempio **Storico: fino a** novembre 2025.

## Cosa aggiunge al tuo Graph

Il tuo [Graph](graph.md) ne tiene conto: quanto sei in contatto con le persone, quando hai parlato con loro l’ultima volta, chi conosce chi e le persone e organizzazioni stesse. Anche la cronologia di una persona o di un’organizzazione ne tiene conto, così l’ultimo contatto è sempre visibile. Le risposte di Fleet alla domanda «chi conosce qualcuno» usano questi dati degli account di lavoro, con le stesse [regole di condivisione](sharing-rules.md) delle nuove email.

Ai fini del conteggio, considera circa gli ultimi 13 mesi. Puoi cercare e leggere anche lo storico più vecchio.

## Cosa non fa mai

Non crea mai attività né promesse, non considera mai questi dati nuovi, non avvia mai un controllo e non li aggiunge a un progetto. Lo storico personale resta personale, proprio come le email personali.

Anche le email più vecchie di un mese che vengono trovate solo ora sono considerate storico, per esempio i vecchi messaggi che archivi o sposti in un’altra cartella.

Oltre alla ricerca per significato, il tuo modello di IA legge questi dati solo in quattro casi:

- nei risultati di una ricerca, per esempio per rispondere a una domanda o per lavorare a un’attività
- nelle email con dettagli di prenotazioni, per [viaggi ed eventi](calendar.md#trips-and-events)
- nei [riepiloghi delle riunioni](calendar.md#ready-for-your-meetings): appunti di riunioni precedenti e alcuni messaggi più vecchi con le persone che incontri
- nelle email che hai scritto tu, per imparare come lavori (vedi Appunti dai tuoi messaggi, qui sotto)

## Quando viene elaborato

L’elaborazione inizia dopo il primo controllo dei messaggi e, per ogni connessione, solo una volta completata la prima settimana di dati. Lo stesso vale per le connessioni che aggiungi in seguito. Procede lentamente in background e si mette in pausa mentre è in corso un controllo o una sincronizzazione, se un servizio le chiede di rallentare o se la tua Machine ha poco spazio. I nuovi messaggi hanno sempre la priorità.

Quando lo storico di una casella di posta è stato importato, la tua Machine rilegge una volta le email che conserva per trovare dettagli di prenotazioni e biglietti, così anche le prenotazioni più vecchie compaiono in [viaggi ed eventi](calendar.md#trips-and-events). Procede altrettanto lentamente e si mette in pausa per gli stessi motivi.

Usa gli accessi che ogni connessione ha già. Non serve approvare nulla di nuovo.

## Appunti dai tuoi messaggi

Una volta importati lo storico e i nuovi messaggi di una casella Gmail, la tua Machine legge una volta le email che hai scritto tu e conserva informazioni su come lavori: tariffe e condizioni, come preferisci che vengano fatte le cose e di cosa ti occupi.

È in fase di sperimentazione la lettura anche di Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X e altre email, insieme a ciò che scrivi man mano che arriva, circa una volta al giorno: per attivarla, usa `history_notes_channels` nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Le informazioni compaiono in **Apprendimento**, sotto **Cosa ho imparato**. Ognuna indica dove e quando l’hai scritta e riporta le tue parole. Puoi **Modifica** o **Rimuovi** qualsiasi informazione. Se la rimuovi, non ricompare, nemmeno se la ripeti.

- Conta solo ciò che scrivi tu. La richiesta di qualcun altro non descrive il tuo modo di lavorare, e lo stesso vale per una reazione, una citazione o un inoltro.
- Vengono conservate solo le informazioni che durano nel tempo: «Non faccio mai telefonate prima delle 10» viene conservato, «mandalo domani» no.
- Quello che dici a un cliente resta associato a quel cliente. Vale per tutti solo ciò che dici ai tuoi colleghi, e a nessun altro.
- Quello che dici di te, del tuo prodotto o della tua casa viene conservato come informazione che ti riguarda, in Cosa ho imparato, mai sotto il nome della persona a cui l’hai detto. La pagina dell’altra persona elenca solo ciò che la riguarda, come il suo prezzo o il suo ordine, quando ne hai parlato usando il suo nome.
- La tua Machine legge ciò che ha già. Non chiede nulla a Slack, WhatsApp o altri servizi per farlo.
- Quello che dici a un cliente resta associato a quel cliente, nella sua pagina Graph. Vale per tutti solo se l’hai detto esclusivamente ai tuoi colleghi, via email o in un messaggio diretto. Le chat di gruppo e i canali Slack non creano mai regole valide per tutti. Anche se presso un cliente ci sono più persone, resta un solo cliente. Un accordo per un cliente resta associato a quel cliente anche se ne hai parlato con un collega. Negli altri gruppi, viene conservato solo ciò che riguarda una singola persona, per esempio chi svolge un compito.
- Se un tuo messaggio più recente modifica un’informazione, prevale quello nuovo e l’informazione sostituita viene rimossa da Cosa ho imparato. Puoi usare **Annulla** in **Modifiche**. Un messaggio più vecchio che arriva in seguito non sostituisce mai un’informazione più recente.
- Ogni connessione viene elaborata a parte, in qualsiasi lingua tu scriva.
- Una regola che hai scritto due volte, con parole diverse o da due punti di vista, oppure in più parti (un obiettivo e il suo traguardo), viene conservata una sola volta.
- Se un appunto direbbe solo «lui» o «lei», viene indicato chi è in base al tuo messaggio, oppure l’appunto viene omesso.
- L’informazione viene classificata come Lavoro o Personale in base al motivo: una serata che tieni libera per il coro è Personale, anche se ne hai parlato con un cliente. Le informazioni Personali non vengono incluse nel lavoro.
- Non crea mai attività, promesse o risposte. Ciò che è finito resta finito.

L’elaborazione avviene in background dopo il primo controllo, attende mentre è in corso un controllo o viene preparata un’attività, rispetta i limiti del tuo piano come gli altri processi in background e usa al massimo 8 brevi iterazioni per passata. `history_notes: false` nel file delle impostazioni la disattiva.

## Quanto indietro

Circa un anno. Per modificare il periodo per una singola connessione, apri la relativa scheda in **Connessioni**, poi **Dettagli** e scegli **Storico**: **Disattivata**, **1 anno**, **2 anni** o **Tutti**. Se scegli un periodo più lungo, riprende da dove si era fermata; se ne scegli uno più breve, conserva i dati già importati. Sul tuo computer, `history_days` nel file delle impostazioni definisce il periodo per tutte le connessioni (0 disattiva la funzione, oppure `"all"`). Telegram e le altre fonti non importano lo storico più vecchio.

**Tutti** importa tutto ciò che è disponibile nella fonte, con la stessa lentezza, dopo i nuovi messaggi e dopo il primo o il secondo anno di storico di ogni altra connessione. Una casella con 100,000 email richiede circa un giorno e mezzo e occupa da 0.3 a 1.5 GB su disco.

I messaggi di LinkedIn e X risalgono a 90 giorni fa e vengono letti molto lentamente: poche letture brevi all’ora, solo di giorno, e nessuna per un giorno se il sito oppone resistenza, così il tuo account resta al sicuro (`social_history_days`, 0 disattiva la funzione).
