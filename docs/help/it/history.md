---
title: Storico
area: connections
summary: Per impostazione predefinita, un anno di email, riunioni, chat e pagine Notion meno recenti, oppure tutto lo storico, per cercare, leggere e conoscere le persone. Mai un’attività.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 84c4557052fc89d5
---
## Cosa conserva

La tua Machine importa circa un anno di email, riunioni, pagine [Notion](notion.md) e messaggi di WhatsApp, Slack e Teams, o un periodo più lungo se lo scegli (vedi «Quanto indietro», più sotto). Puoi trovarli con la ricerca, anche per significato; le conversazioni li mostrano e il [Calendario](calendar.md) mostra le riunioni passate.

In **Connessioni** trovi per ciascuna connessione il periodo coperto, per esempio **Storico: fino a** novembre 2025.

## Cosa aggiunge al tuo Graph

Il tuo [Graph](graph.md) usa questi dati per calcolare quanto sei in contatto con le persone, quando hai parlato con loro l’ultima volta, chi conosce chi e per tenere traccia delle persone e delle organizzazioni. Li trovi anche nella cronologia di una persona o organizzazione, così l’ultimo contatto è sempre visibile. Le risposte di Fleet di lavoro a domande come «chi conosce questa persona?» si basano sui dati degli account di lavoro e seguono le stesse [regole di condivisione](sharing-rules.md) delle nuove email.

I dati conteggiati coprono circa gli ultimi 13 mesi. Lo storico più vecchio è disponibile per cercare e leggere.

## Cosa non fa mai

Non crea mai un’attività o una promessa, non considera mai i dati come nuovi, non avvia mai una verifica e non aggiunge mai nulla a un progetto. Lo storico personale resta personale, proprio come le email personali.

Oltre alla ricerca per significato, il tuo modello di IA legge questi dati solo in quattro casi:

- nei risultati di una ricerca, per esempio per rispondere a una domanda o per svolgere un’attività
- nelle email con dettagli di prenotazioni, per [viaggi ed eventi](calendar.md#trips-and-events)
- nella [preparazione alle riunioni](calendar.md#ready-for-your-meetings): note di riunioni precedenti e alcuni messaggi meno recenti delle persone che incontrerai
- nelle email che hai scritto tu, per imparare come lavori (vedi «Note dai tuoi messaggi», più sotto)

## Quando viene eseguito

Inizia dopo la prima analisi dei messaggi e, per ogni connessione, solo dopo che è trascorsa la prima settimana. Vale anche per le connessioni che aggiungi in seguito. Viene eseguito lentamente in background e si mette in pausa mentre è in corso una verifica o una sincronizzazione, quando un servizio chiede di rallentare o quando lo spazio sulla tua Machine è limitato. I nuovi messaggi hanno sempre la precedenza.

Quando lo storico di una casella di posta è stato importato, la tua Machine legge di nuovo le email conservate per cercare dettagli di prenotazioni e biglietti. Così anche le prenotazioni più vecchie compaiono in [viaggi ed eventi](calendar.md#trips-and-events). La lettura procede altrettanto lentamente e si mette in pausa per gli stessi motivi.

Usa gli accessi già concessi a ogni connessione. Non serve approvare altro.

## Note dai tuoi messaggi

Quando lo storico e i nuovi messaggi di una casella Gmail sono stati importati, la tua Machine legge una volta le email che hai scritto tu e conserva informazioni sul tuo modo di lavorare: tariffe e condizioni, come preferisci che vengano fatte le cose e di cosa ti occupi.

È in fase di sperimentazione la lettura anche dei messaggi che scrivi su Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X e altri servizi di posta, e dei nuovi messaggi che scrivi, circa una volta al giorno: `history_notes_channels` nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) attiva questa funzione.

Le informazioni compaiono in **Apprendimento**, nella sezione **Ciò che ho imparato**, con l’indicazione di dove e quando hai scritto ciascuna e le tue parole esatte. Puoi **Modifica** o **Rimuovi** qualsiasi informazione. Una volta rimossa, non ricompare, anche se la ripeti.

- Conta solo ciò che scrivi tu. Le domande degli altri non descrivono il tuo modo di lavorare, e lo stesso vale per reazioni, citazioni e messaggi inoltrati.
- Conta solo ciò che dura nel tempo: «Non faccio mai telefonate prima delle 10» viene conservato, «Mandalo domani» no.
- Ciò che hai detto a un cliente resta associato a quel cliente. Solo ciò che hai detto ai tuoi colleghi, e a nessun altro, vale per tutti.
- Ciò che dici di te, del tuo prodotto o della tua casa viene conservato come informazione su di te, in «Ciò che ho imparato», mai sotto la persona a cui l’hai detto. La pagina di quella persona contiene solo informazioni che la riguardano, come il suo prezzo o il suo ordine, se ne hai parlato facendo il suo nome.
- Vengono letti solo i dati che la tua Machine ha già. Non viene richiesto nulla a Slack, WhatsApp o ad altri servizi.
- Ciò che hai detto a un cliente resta associato a lui, nella sua pagina Graph. Vale per tutti solo se lo hai detto soltanto ai tuoi colleghi, via email o con un messaggio diretto. Le chat di gruppo e i canali Slack non stabiliscono mai una regola valida per tutti. Più persone della stessa azienda contano comunque come un solo cliente. Un accordo per un cliente resta associato a quel cliente anche se ne hai parlato con un collega. Nelle altre chat di gruppo viene conservato solo ciò che riguarda una persona, per esempio chi svolge un’attività.
- Se un tuo messaggio più recente modifica un’informazione, prevale quello più recente e l’informazione sostituita viene rimossa da «Ciò che ho imparato». Puoi **Annulla** l’operazione in **Modifiche**. Un messaggio meno recente che arriva in ritardo non sostituisce mai un’informazione più recente.
- Ogni connessione viene analizzata a parte, in qualsiasi lingua tu scriva.
- La stessa regola scritta due volte con parole diverse, da due punti di vista o in più parti (un obiettivo e il suo traguardo) viene conservata una sola volta.
- Se una nota direbbe solo «lui» o «lei», viene specificato chi è usando il tuo messaggio oppure la nota viene omessa.
- La classificazione come lavoro o personale dipende dal motivo: tenere libera una serata per il tuo coro è un’informazione personale, anche se ne hai parlato con un cliente. Le informazioni personali non vengono incluse nei dati di lavoro.
- Mai un’attività, una promessa o una risposta. Ciò che è finito resta finito.

Viene eseguito in background dopo la prima analisi e aspetta mentre è in corso una verifica o viene preparata un’attività. Rispetta i limiti del tuo piano, come gli altri processi in background, e usa al massimo 8 passaggi brevi per analisi. `history_notes: false` nel file delle impostazioni lo disattiva.

## Quanto indietro

Circa un anno. Per modificare il periodo di una connessione, apri la relativa scheda in **Connessioni**, poi **Dettagli**, quindi scegli **Storico**: **Disattivata**, **1 anno**, **2 anni** o **Tutti**. Se scegli un periodo più lungo, l’importazione riprende da dove si era interrotta; se scegli un periodo più breve, i dati già importati restano. Sul tuo computer, `history_days` nel file delle impostazioni definisce il periodo per tutte le connessioni (0 lo disattiva, oppure `"all"`). Telegram e le altre fonti non importano lo storico meno recente.

**Tutti** arriva fino ai dati disponibili nella fonte, con la stessa lentezza, dopo i nuovi messaggi e dopo il primo anno o i primi due anni di ogni altra connessione. Una casella con 100,000 email richiede circa un giorno e mezzo e occupa da 0.3 a 1.5 GB di spazio su disco.

I messaggi di LinkedIn e X coprono 90 giorni e vengono letti molto lentamente: poche letture brevi all’ora, solo di giorno, e nessuna per un giorno se il sito oppone resistenza, così il tuo account resta al sicuro (`social_history_days`, 0 lo disattiva).
