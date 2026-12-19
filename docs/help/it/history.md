---
title: Storico
area: connections
summary: Per impostazione predefinita, un anno di email, riunioni, chat e pagine Notion meno recenti, oppure tutto lo storico, da cercare e consultare per conoscere meglio le persone. Mai un’attività.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: c246491e3006d55d
---
## Cosa conserva

La tua Machine importa circa un anno di email, riunioni, pagine [Notion](notion.md) e messaggi di WhatsApp, Slack e Teams, o un periodo più lungo se lo scegli (vedi «Periodo dello storico» più sotto). Puoi cercarli anche per significato, visualizzarli nelle conversazioni e trovare le riunioni passate nel [Calendario](calendar.md).

In **Connessioni** trovi per ogni connessione il periodo coperto, per esempio **Storico: dal** novembre 2025.

## Cosa aggiunge al tuo Graph

Il tuo [Graph](graph.md) usa questi dati per calcolare quanto sei in contatto con le persone, quando vi siete sentiti l’ultima volta, chi conosce chi e per raccogliere informazioni sulle persone e le organizzazioni. Li trovi anche nella cronologia di ogni persona e organizzazione, così l’ultimo contatto è sempre visibile. Le risposte della tua Fleet di lavoro su «chi conosce qualcuno» usano i dati degli account di lavoro, secondo le stesse [regole di condivisione](sharing-rules.md) delle nuove email.

Tiene conto degli ultimi 13 mesi circa. Lo storico più vecchio resta disponibile per le ricerche e la consultazione.

## Cosa non fa mai

Lo storico, da solo, non crea mai un’attività o una promessa, non viene mai considerato come nuovo, non avvia mai un controllo e non viene mai aggiunto a un progetto. Lo storico personale resta privato, come le email personali.

Anche le email di oltre un mese fa che trovi solo adesso vengono considerate parte dello storico, per esempio i vecchi messaggi che archivi o sposti in un’altra cartella. Le attività create in precedenza da queste email e che non hai modificato vengono chiuse una volta come Non serve, con la possibilità di annullare per un giorno.

Oltre a usarlo per le ricerche per significato, il tuo modello di IA lo legge in questi casi:

- nei risultati delle ricerche, per esempio quando fai una domanda o mentre svolge un’attività
- nelle email con i dettagli delle prenotazioni, per [viaggi ed eventi](calendar.md#trips-and-events)
- nei [briefing delle riunioni](calendar.md#ready-for-your-meetings): note di riunioni precedenti e alcuni messaggi meno recenti con le persone che incontrerai
- nei messaggi che hai scritto tu, per capire come lavori, comprese le decisioni durature, le motivazioni, le alternative e le ipotesi che hai indicato
- se aggiungi **Cos’è cambiato?** alle [Routine](routines.md), nelle email meno recenti della stessa casella di posta che corrispondono a quelle nuove

## Quando viene eseguito

Inizia dopo la prima analisi dei messaggi e, per ogni connessione, solo una volta completata la prima settimana. Vale anche per le connessioni aggiunte in seguito. Viene eseguito lentamente in background e si mette in pausa durante un controllo o una sincronizzazione, quando un servizio chiede di rallentare o quando lo spazio sulla tua Machine è limitato. I nuovi messaggi hanno sempre la priorità.

Dopo aver importato lo storico di una casella di posta, la tua Machine legge di nuovo le email che conserva per cercare dettagli di prenotazioni e biglietti. Così anche le prenotazioni meno recenti compaiono in [viaggi ed eventi](calendar.md#trips-and-events). L’operazione procede altrettanto lentamente e si mette in pausa per gli stessi motivi.

Usa gli stessi accessi già concessi a ogni connessione. Non devi autorizzare altro.

## Note dai tuoi messaggi

Dopo aver importato lo storico e i nuovi messaggi di una casella Gmail, la tua Machine legge una volta le email che hai scritto e conserva informazioni sul tuo modo di lavorare: tariffe e condizioni, come preferisci che vengano fatte le cose e di cosa ti occupi.

La lettura anche di Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X e altre email, e dei messaggi che scrivi man mano, circa una volta al giorno, è in fase di test: `history_notes_channels` nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) la attiva.

Le note compaiono in **Apprendimento**, alla voce **Cosa ho imparato**, ognuna con il luogo e la data in cui hai scritto e le tue parole esatte. Puoi **Modifica**re o **Rimuovi**re le note. Una nota rimossa non ricompare, nemmeno se ripeti la stessa cosa.

- Vengono considerate solo le tue parole. Le richieste di altre persone non descrivono il tuo modo di lavorare, e lo stesso vale per reazioni, citazioni e messaggi inoltrati.
- Solo ciò che vale nel tempo: «Non faccio mai telefonate prima delle 10» viene conservato, «mandalo domani» no.
- Ciò che hai detto a un cliente vale solo per quel cliente. Ciò che hai detto solo ai tuoi colleghi vale per tutti.
- Ciò che dici di te, del tuo prodotto o di casa tua viene conservato come informazione su di te, in Cosa ho imparato, mai sotto la persona a cui l’hai detto. La pagina di quella persona riporta solo informazioni che la riguardano, come il suo prezzo o il suo ordine, se ne hai parlato usando il suo nome.
- Legge ciò che la tua Machine ha già. Non chiede niente a Slack, WhatsApp o altri servizi.
- Ciò che hai detto a un cliente resta sulla sua pagina Graph. Vale per tutti solo se l’hai detto ai tuoi colleghi e a nessun altro, via email o con un messaggio diretto. Le chat di gruppo e i canali Slack non stabiliscono mai una regola valida per tutti. Più persone della stessa azienda contano comunque come un solo cliente. Un accordo per un cliente resta valido solo per quel cliente anche se ne hai parlato con un collega. Nelle altre chat di gruppo vengono conservate solo le informazioni su una persona, per esempio chi si occupa di un’attività.
- Se un tuo messaggio più recente modifica un’informazione, prevale quello nuovo e l’informazione sostituita viene rimossa da Cosa ho imparato. Puoi **Annulla**re l’operazione da **Modifiche**. Un messaggio meno recente che arriva in ritardo non sostituisce mai un’informazione più nuova.
- Ogni connessione viene analizzata a parte, in qualsiasi lingua tu scriva.
- Una regola ripetuta due volte con parole diverse, da due prospettive o in parti separate (un obiettivo e il suo traguardo) viene conservata una sola volta.
- Se una nota direbbe solo «lui» o «lei», viene indicato il nome della persona se si capisce dal messaggio; altrimenti la nota viene esclusa.
- La distinzione tra Lavoro e Personale dipende dal motivo: tenere libera una sera per il tuo coro è un’informazione personale, anche se l’hai detto a un cliente. Le note personali restano fuori dalle informazioni di lavoro.
- Non crea mai un’attività, una promessa o una risposta. Ciò che è passato resta passato.

Viene eseguito in background dopo la prima analisi, si mette in pausa durante un controllo o mentre viene preparata un’attività, rispetta i limiti del tuo piano come gli altri processi in background e usa al massimo 8 brevi passaggi per ogni ciclo. `history_notes: false` nel file delle impostazioni lo disattiva.

## Periodo dello storico

Circa un anno. Per modificarlo per una connessione, apri la relativa scheda in **Connessioni**, poi **Dettagli**, e scegli **Storico**: **Disattivata**, **1 anno**, **2 anni** o **Tutti**. Se scegli un periodo più lungo, l’importazione riprende da dove si era fermata; se ne scegli uno più breve, i dati già importati restano. Sul tuo computer puoi impostare il periodo per tutte le connessioni con `history_days` nel file delle impostazioni (0 lo disattiva, oppure `"all"`). Telegram e le altre fonti non importano lo storico più vecchio.

**Tutti** importa tutto lo storico disponibile nella fonte, allo stesso ritmo lento, dopo i nuovi messaggi e dopo il primo o il secondo anno di ogni altra connessione. Una casella con 100,000 email richiede circa un giorno e mezzo e occupa da 0.3 a 1.5 GB di spazio su disco.

I messaggi di LinkedIn e X risalgono a 90 giorni prima e vengono letti molto lentamente: poche letture brevi all’ora, solo durante il giorno. Se il sito blocca l’accesso, non viene effettuata nessuna lettura per un giorno, così il tuo account resta al sicuro (`social_history_days`, 0 lo disattiva).
