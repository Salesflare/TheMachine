---
title: Storico
area: connections
summary: Un anno di email, riunioni, chat e pagine Notion precedenti, per impostazione predefinita, oppure tutto, per cercare, leggere e conoscere le persone. Mai un’attività.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 178f1cc22d06b1fe
---
## Cosa conserva

La tua Machine importa circa un anno di email, riunioni, pagine [Notion](notion.md) e messaggi di WhatsApp, Slack e Teams, o anche di più se lo scegli (vedi Più indietro, qui sotto). Puoi trovarli con la ricerca, anche per significato; le conversazioni li mostrano e il [Calendario](calendar.md) mostra le riunioni passate.

Ogni connessione in **Connessioni** indica fino a che punto arriva, per esempio **Storico: fino a** novembre 2025.

## Cosa aggiunge al tuo Graph

Il tuo [Graph](graph.md) ne tiene conto: quanto sono stretti i tuoi rapporti con le persone, quando ci hai parlato l’ultima volta, chi conosce chi e le persone e organizzazioni stesse. Anche la Cronologia di una persona o di un’organizzazione li mostra, così l’ultimo contatto è sempre visibile. Le risposte della tua Fleet alla domanda «chi conosce qualcuno» usano questi dati dagli account di lavoro, con le stesse [regole di condivisione](sharing-rules.md) delle nuove email.

Il conteggio riguarda circa gli ultimi 13 mesi. Lo storico più vecchio è disponibile per cercare e leggere.

## Cosa non fa mai

Lo storico, da solo, non crea mai un’attività o una promessa, non viene mai considerato nuovo, non avvia mai un controllo e non viene mai aggiunto a un progetto. Lo storico personale resta personale, come le email personali.

Anche le email più vecchie di un mese che compaiono solo ora vengono considerate storico, per esempio i vecchi messaggi che archivi o sposti in un’altra cartella. Le attività create in precedenza da email di questo tipo, che non hai modificato, vengono chiuse una sola volta con lo stato Non serve. Puoi annullare per un giorno.

Oltre alla ricerca per significato, il tuo modello IA legge lo storico in questi casi:

- nei risultati di una ricerca, per esempio per rispondere a una domanda o per lavorare a un’attività
- nelle email con dettagli di prenotazioni, per [viaggi ed eventi](calendar.md#trips-and-events)
- in un [resoconto prima di una riunione](calendar.md#ready-for-your-meetings): note di riunioni precedenti e alcuni vecchi messaggi con le persone che incontrerai
- nei messaggi che hai scritto tu, per imparare come lavori, comprese decisioni durature, motivazioni, alternative e ipotesi che hai indicato
- se aggiungi **Cos’è cambiato?** nelle [Routine](routines.md), nelle email e nei messaggi di chat precedenti che corrispondono a quelli nuovi dello stesso ambito, Lavoro o Personale

## Quando viene eseguito

L’elaborazione inizia dopo la prima scansione dei messaggi e, per ogni connessione, solo quando è stata importata la prima settimana di messaggi. Vale anche per le connessioni che aggiungi in seguito. Avviene lentamente in background e si interrompe mentre è in corso un controllo o una sincronizzazione, quando un servizio chiede di rallentare o quando la tua Machine ha poco spazio. I nuovi messaggi hanno sempre la precedenza.

Quando lo storico di una casella di posta è stato importato, la tua Machine legge un’altra volta le email che conserva per cercare dettagli di prenotazioni e biglietti. Così anche le prenotazioni più vecchie compaiono in [viaggi ed eventi](calendar.md#trips-and-events). La lettura procede altrettanto lentamente e si interrompe per gli stessi motivi.

Usa gli accessi già concessi a ogni connessione. Non devi approvare nulla di nuovo.

## Note dai messaggi che hai scritto

Dopo aver importato lo storico e i nuovi messaggi di una casella Gmail, la tua Machine legge una volta le email che hai scritto tu e conserva informazioni su come lavori: tariffe e condizioni, come preferisci che vengano fatte le cose e di cosa ti occupi.

La lettura anche di Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X e di altre email, oltre a ciò che scrivi man mano, circa una volta al giorno, è in fase di prova: `history_notes_channels` nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) la attiva.

Le informazioni compaiono in **Apprendimento**, **Cosa ho imparato**, ognuna con il luogo e la data in cui l’hai scritta e le tue parole originali. Puoi **Modifica** o **Rimuovi** qualsiasi informazione. Una volta rimossa, non ricompare, neanche se la dici di nuovo.

- Conta solo ciò che hai scritto tu. Le richieste di altre persone non descrivono il tuo modo di lavorare, così come non lo descrivono una reazione, una citazione o un inoltro.
- Solo ciò che dura nel tempo: «Non faccio mai chiamate prima delle 10» viene conservato, «mandalo domani» no.
- Ciò che hai detto a un cliente resta associato a quel cliente. Solo ciò che hai detto ai tuoi colleghi, e a nessun altro, vale per tutti.
- Ciò che dici di te, del tuo prodotto o di casa tua viene conservato come informazione su di te, in Cosa ho imparato, mai sotto il nome della persona a cui l’hai detto. La pagina di quella persona elenca solo informazioni che la riguardano, come il suo prezzo o il suo ordine, se ne hai parlato indicando il suo nome.
- La tua Machine legge ciò che ha già. Non chiede nulla a Slack, WhatsApp o agli altri servizi.
- Ciò che hai detto a un cliente resta associato a lui, nella sua pagina Graph. Vale per tutti solo se l’hai detto esclusivamente ai tuoi colleghi, via email o in un messaggio diretto. Le chat di gruppo e i canali Slack non creano mai una regola valida per tutti. Più persone della stessa azienda cliente contano comunque come un solo cliente. Un accordo per un cliente resta associato a quel cliente anche se ne hai parlato con un collega. Dalle altre chat di gruppo viene conservato solo ciò che riguarda una persona, per esempio chi svolge un’attività.
- Se un tuo messaggio più recente modifica un’informazione, prevale quello nuovo e l’informazione sostituita viene rimossa da Cosa ho imparato. Puoi **Annulla** l’operazione in **Modifiche**. Un messaggio più vecchio che arriva in seguito non sostituisce mai un’informazione più recente.
- Ogni connessione viene elaborata a parte, in qualsiasi lingua tu scriva.
- La stessa regola, scritta due volte con parole diverse, da due punti di vista o in più parti (un obiettivo e il suo traguardo), viene conservata una sola volta.
- Se una nota userebbe solo «lui» o «lei», viene indicato chi è in base al tuo messaggio, altrimenti la nota viene esclusa.
- L’ambito, Lavoro o Personale, dipende dal motivo: una serata che tieni libera per il tuo coro è Personale, anche se ne hai parlato con un cliente. Le note personali restano fuori dal lavoro.
- Mai un’attività, una promessa o una risposta. Ciò che è concluso resta tale.

L’elaborazione avviene in background dopo la prima scansione e aspetta mentre è in corso un controllo o viene preparata un’attività. Rispetta i limiti del tuo piano, come gli altri processi in background, e usa al massimo 8 passaggi brevi per ogni elaborazione. `history_notes: false` nel file delle impostazioni la disattiva.

## Più indietro

Circa un anno. Per modificare l’intervallo di una connessione, apri la relativa scheda in **Connessioni**, poi **Dettagli**, e scegli **Storico**: **Disattivata**, **1 anno**, **2 anni** o **Tutti**. Se scegli un periodo più lungo, l’importazione riprende da dove si era fermata; se ne scegli uno più breve, conserva ciò che è già stato importato. Sul tuo computer, `history_days` nel file delle impostazioni definisce l’intervallo per ogni connessione (0 lo disattiva, oppure `"all"`). Telegram e le altre fonti non importano lo storico più vecchio.

**Tutti** risale a tutto lo storico disponibile nella fonte, procedendo alla stessa velocità ridotta, dopo i nuovi messaggi e dopo il primo o il secondo anno di ogni altra connessione. Una casella di posta con 100,000 email richiede circa un giorno e mezzo e occupa da 0.3 a 1.5 GB su disco.

I messaggi di LinkedIn e X risalgono a 90 giorni prima e vengono letti molto lentamente: poche letture brevi all’ora, solo di giorno. Se il sito oppone resistenza, l’elaborazione si ferma per un giorno, per proteggere il tuo account (`social_history_days`, 0 la disattiva).
