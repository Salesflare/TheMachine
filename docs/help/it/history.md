---
title: Storico
area: connections
summary: Un anno di email, riunioni, chat e pagine Notion meno recenti, oppure tutto lo storico, per cercare, leggere e conoscere le persone. Mai un’attività.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: feadb24218b6c38a
---
## Cosa conserva

La tua Machine importa circa un anno di email, riunioni, pagine [Notion](notion.md) e messaggi di WhatsApp, Slack e Teams, o di più se lo scegli (vedi Quanto indietro, qui sotto). Puoi cercarli anche per significato, consultarli nelle conversazioni e vedere le riunioni passate nel [Calendario](calendar.md).

In **Connessioni** trovi per ogni connessione il periodo coperto, per esempio **Storico: fino a** novembre 2025.

## Cosa aggiunge al tuo Graph

Il tuo [Graph](graph.md) ne tiene conto: quanto sei in confidenza con le persone, quando ci hai parlato l’ultima volta, chi conosce chi e le persone e organizzazioni stesse. Anche la Timeline di una persona o di un’organizzazione mostra queste informazioni, così il suo ultimo contatto è sempre visibile. Le risposte della tua Fleet di lavoro su «chi conosce qualcuno» usano i dati degli account di lavoro, con le stesse [regole di condivisione](sharing-rules.md) delle nuove email.

Tiene conto degli ultimi 13 mesi circa. Puoi cercare e leggere anche lo storico più vecchio.

## Cosa non fa mai

Non crea mai un’attività o una promessa, non considera mai i messaggi come nuovi, non avvia mai un controllo e non aggiunge mai contenuti a un progetto. Lo storico personale resta personale, come le email personali.

A parte la ricerca per significato, il tuo modello di IA legge queste informazioni solo in quattro casi:

- nei risultati di una ricerca, per esempio per rispondere a una tua domanda o mentre lavora a un’attività
- nelle email con dettagli di prenotazioni, per [viaggi ed eventi](calendar.md#trips-and-events)
- nel [briefing per una riunione](calendar.md#ready-for-your-meetings): appunti delle riunioni precedenti e alcuni messaggi meno recenti delle persone che incontri
- nelle email che hai scritto tu, per imparare come lavori (vedi Appunti dai tuoi messaggi, qui sotto)

## Quando si avvia

Si avvia dopo la prima scansione dei messaggi. Per ogni connessione, parte solo quando è stata completata la prima settimana di sincronizzazione, anche se la connessione è stata aggiunta in seguito. Procede lentamente in background e si mette in pausa mentre è in corso un controllo o una sincronizzazione, quando un servizio chiede di rallentare o quando la tua Machine ha poco spazio. I nuovi messaggi hanno sempre la precedenza.

Una volta importato lo storico di una casella di posta, la tua Machine rilegge una volta le email che conserva per trovare i dettagli di prenotazioni e biglietti. Così anche le prenotazioni più vecchie compaiono in [viaggi ed eventi](calendar.md#trips-and-events). Il processo procede altrettanto lentamente e si mette in pausa per gli stessi motivi.

Usa i permessi già concessi a ogni connessione. Non devi approvare nulla di nuovo.

## Appunti dai tuoi messaggi

Dopo aver importato lo storico e i nuovi messaggi di una casella Gmail, la tua Machine legge una volta le email che hai scritto tu e conserva informazioni sul tuo modo di lavorare: tariffe e condizioni, come preferisci che vengano fatte le cose e di cosa ti occupi.

La lettura anche dei messaggi di Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X e di altre email, e dei messaggi che scrivi man mano, circa una volta al giorno, è in fase di test: `history_notes_channels` nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) la attiva.

Gli appunti compaiono in **Apprendimento**, **Cosa ho imparato**, insieme al luogo e alla data in cui hai scritto ogni cosa e alle tue parole esatte. Puoi **Modifica**re o **Rimuovi**re qualsiasi appunto. Un appunto rimosso non ricompare, nemmeno se ripeti la stessa cosa.

- Conta solo quello che hai scritto tu. Le richieste di altre persone non descrivono il tuo modo di lavorare, e lo stesso vale per una reazione, una citazione o un messaggio inoltrato.
- Conta solo ciò che resta valido: conserva «Non accetto mai chiamate prima delle 10», ma non «mandalo domani».
- Quello che hai detto a un cliente resta associato a quel cliente. Vale per tutti solo ciò che hai detto ai tuoi colleghi, e a nessun altro.
- Legge ciò che la tua Machine ha già. Non chiede nulla a Slack, WhatsApp o altri servizi.
- Ciò che hai detto a un cliente resta nella sua pagina Graph. Vale per tutti solo quando l’hai detto esclusivamente ai tuoi colleghi, via email o con un messaggio diretto. Le chat di gruppo e i canali Slack non creano mai una regola valida per tutti. Più persone dello stesso cliente contano comunque come un solo cliente. Un accordo per un cliente resta associato a quel cliente anche se ne hai parlato con un collega. Dalle altre chat di gruppo conserva solo le informazioni che riguardano una singola persona, per esempio chi si occupa di un’attività.
- Se un tuo messaggio più recente modifica un’informazione, prevale quello nuovo e l’informazione sostituita viene rimossa da Cosa ho imparato. Puoi usare **Annulla** in **Modifiche** per ripristinarla. Un messaggio più vecchio che arriva in ritardo non sostituisce mai un’informazione più recente.
- Ogni connessione viene elaborata a parte, in tutte le lingue in cui scrivi.
- Una regola ripetuta due volte, detta con parole diverse o da due punti di vista, o suddivisa in parti (un obiettivo e il suo traguardo), viene conservata una sola volta.
- Se un appunto direbbe solo «lui» o «lei», identifica la persona dal tuo messaggio o non lo include.
- Lavoro o Personale dipende dal motivo: una serata che tieni libera per il coro è Personale, anche se ne hai parlato con un cliente. Un appunto Personale non viene usato per il lavoro.
- Mai un’attività, una promessa o una risposta. Ciò che è finito resta finito.

Il processo si avvia in background dopo la prima scansione, aspetta che finisca un controllo o la preparazione di un’attività, rispetta i limiti del tuo piano come gli altri processi in background e usa al massimo 8 turni brevi per ogni elaborazione. `history_notes: false` nel file delle impostazioni lo disattiva.

## Quanto indietro

Circa un anno. Per modificare il periodo di una connessione, apri la relativa scheda in **Connessioni**, poi **Dettagli** e scegli **Storico**: **Disattivata**, **1 anno**, **2 anni** o **Tutti**. Se scegli un periodo più lungo, l’importazione riprende da dove si era fermata; se ne scegli uno più breve, conserva i dati già importati. Sul tuo computer, `history_days` nel file delle impostazioni imposta il periodo per tutte le connessioni (0 lo disattiva, oppure `"all"`). Telegram e le altre fonti non importano lo storico più vecchio.

**Tutti** importa tutto ciò che è disponibile nella fonte, con la stessa lentezza, dopo i nuovi messaggi e dopo il primo o il secondo anno di storico di ogni altra connessione. Una casella con 100,000 email richiede circa un giorno e mezzo e da 0.3 a 1.5 GB di spazio su disco.

I messaggi di LinkedIn e X risalgono a 90 giorni prima e vengono letti molto lentamente: poche letture brevi all’ora, solo di giorno, e nessuna per un giorno intero se il sito oppone resistenza, così il tuo account resta al sicuro (`social_history_days`, 0 lo disattiva).
