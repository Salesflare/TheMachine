---
title: Storico
area: connections
summary: Un anno di email, riunioni, chat e pagine Notion, per impostazione predefinita, oppure tutto lo storico. Puoi cercare e leggere i contenuti e conoscere meglio le persone. Non crea mai attività.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 3bf6c3e240485640
---
## Cosa conserva

La tua Machine importa circa un anno di email, riunioni, pagine [Notion](notion.md) e messaggi di WhatsApp, Slack e Teams, o un periodo più lungo se lo scegli (vedi Quanto indietro, più avanti). Puoi trovarli con la ricerca, anche per significato; le conversazioni li mostrano e il [Calendario](calendar.md) mostra le riunioni passate.

In **Connessioni** puoi vedere fin dove arriva lo storico di ogni connessione, per esempio **Storico: fino a** novembre 2025.

## Cosa aggiunge al tuo Graph

Il tuo [Graph](graph.md) usa questi dati per calcolare quanto sei in confidenza con le persone, quando ci hai parlato l’ultima volta e chi conosce chi, oltre a raccogliere informazioni sulle persone e sulle organizzazioni. Anche la cronologia di una persona o di un’organizzazione li mostra, così l’ultimo contatto è sempre visibile. Le risposte di Fleet di lavoro alla domanda «chi conosce qualcuno» usano questi dati dagli account di lavoro, seguendo le stesse [regole di condivisione](sharing-rules.md) delle nuove email.

Vengono conteggiati i dati degli ultimi 13 mesi circa. Lo storico più vecchio resta disponibile per cercare e leggere.

## Cosa non fa mai

Non crea mai un’attività o una promessa, non conta mai come nuovo, non avvia mai un controllo e non aggiunge mai contenuti a un progetto. Lo storico personale resta personale, come le email personali.

Anche le email di più di un mese fa che vengono trovate solo adesso contano come storico, per esempio i vecchi messaggi che archivi o sposti in un’altra cartella. Le attività create in precedenza da queste email e che non hai modificato vengono chiuse una sola volta con lo stato Non serve. Puoi usare Annulla per un giorno.

A parte la ricerca per significato, il tuo modello IA legge questi contenuti solo in quattro casi:

- quando li trova una ricerca, per esempio per rispondere a una tua domanda o per svolgere un’attività
- nelle email con i dettagli di prenotazioni, per [viaggi ed eventi](calendar.md#trips-and-events)
- nella [preparazione alle riunioni](calendar.md#ready-for-your-meetings): appunti delle riunioni precedenti e alcuni vecchi messaggi con le persone che incontrerai
- nelle email che hai scritto tu, per imparare come lavori (vedi Appunti dai tuoi messaggi, più avanti)

## Quando viene eseguito

Inizia dopo la prima analisi dei tuoi messaggi. Per ogni connessione, parte solo quando è trascorsa la prima settimana, anche se la aggiungi in seguito. Funziona lentamente in background e si interrompe mentre è in corso un controllo o una sincronizzazione, quando un servizio gli chiede di rallentare o quando lo spazio sulla tua Machine è insufficiente. I nuovi messaggi hanno sempre la priorità.

Quando lo storico di una casella di posta è stato importato, la tua Machine rilegge una volta le email conservate per trovare dettagli di prenotazioni e biglietti. Così anche le prenotazioni più vecchie compaiono in [viaggi ed eventi](calendar.md#trips-and-events). La lettura procede altrettanto lentamente e si interrompe per gli stessi motivi.

Usa le autorizzazioni già concesse a ogni connessione. Non devi approvare niente di nuovo.

## Appunti dai tuoi messaggi

Quando sono stati importati lo storico e i nuovi messaggi di una casella Gmail, la tua Machine legge una volta le email che hai scritto tu e annota come lavori: le tue tariffe e condizioni, come preferisci che vengano fatte le cose e di cosa ti occupi.

La lettura anche di Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X e altre email, oltre a ciò che scrivi man mano, circa una volta al giorno, è in fase di prova: `history_notes_channels` nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) la attiva.

Gli appunti compaiono in **Apprendimento**, sotto **Cosa ho imparato**. Ognuno mostra dove e quando hai scritto e riporta le tue parole. Puoi **Modifica** o **Rimuovi**re qualsiasi appunto. Un appunto rimosso non ricompare, nemmeno se ripeti la stessa cosa.

- Conta solo ciò che scrivi tu. Le richieste degli altri non descrivono il tuo modo di lavorare, e nemmeno le reazioni, le citazioni o i messaggi inoltrati.
- Conta solo ciò che dura: «Non faccio mai chiamate prima delle 10» viene conservato, «mandalo domani» no.
- Ciò che hai detto a un cliente resta associato a quel cliente. Solo ciò che hai detto ai tuoi colleghi, e a nessun altro, vale per tutti.
- Ciò che dici di te, del tuo prodotto o della tua Casa viene conservato come informazione su di te, in Cosa ho imparato, mai sotto il nome della persona a cui l’hai detto. La pagina di quella persona elenca solo informazioni che la riguardano, come il suo prezzo o il suo ordine, quando la nomini.
- La tua Machine legge ciò che ha già. Non chiede nulla a Slack, WhatsApp o altri servizi.
- Ciò che hai detto a un cliente resta suo, nella sua pagina Graph. Vale per tutti solo se l’hai detto esclusivamente ai tuoi colleghi, via email o in un messaggio diretto. Le chat di gruppo e i canali Slack non creano mai regole valide per tutti. Più persone della stessa azienda sono comunque un solo cliente. Un accordo con un cliente resta associato a quel cliente anche se ne hai parlato con un collega. Nelle altre chat di gruppo viene conservato solo ciò che riguarda una persona, per esempio chi svolge un compito.
- Se un tuo messaggio più recente modifica un’informazione, prevale quello nuovo e l’informazione sostituita viene rimossa da Cosa ho imparato. Puoi usare **Annulla** in **Modifiche**. Un messaggio più vecchio che arriva in ritardo non sostituisce mai un’informazione più recente.
- Ogni connessione viene analizzata a parte, in tutte le lingue in cui scrivi.
- Una regola che hai scritto due volte, con parole diverse o da due prospettive, oppure in parti (un obiettivo e il suo traguardo), viene conservata una sola volta.
- Se un appunto direbbe solo «lui» o «lei», viene indicato a chi si riferisce, se si capisce dal tuo messaggio, altrimenti viene escluso.
- L’etichetta Lavoro o Personale dipende dal motivo: una serata tenuta libera per il tuo coro è Personale, anche se ne hai parlato con un cliente. Gli appunti personali non vengono usati per il lavoro.
- Non crea mai un’attività, una promessa o una risposta. Ciò che è passato resta passato.

Funziona in background dopo la prima analisi, aspetta che termini un controllo o la preparazione di un’attività, rispetta i limiti del tuo piano come gli altri processi in background e usa al massimo 8 turni brevi per passaggio. `history_notes: false` nel file delle impostazioni lo disattiva.

## Quanto indietro

Circa un anno. Per cambiare il periodo di una connessione, apri la sua scheda in **Connessioni**, poi **Dettagli**, e scegli **Storico**: **Disattivata**, **1 anno**, **2 anni** o **Tutti**. Se scegli un periodo più lungo, l’importazione riprende da dove si era interrotta; se scegli un periodo più breve, i dati già importati restano. Sul tuo computer, `history_days` nel file delle impostazioni imposta il periodo per tutte le connessioni (0 lo disattiva, oppure `"all"`). Telegram e le altre fonti non importano lo storico più vecchio.

**Tutti** importa tutto lo storico disponibile nella fonte, con lo stesso ritmo lento, dopo i nuovi messaggi e dopo il primo o il secondo anno di ogni altra connessione. Una casella con 100,000 email richiede circa un giorno e mezzo e occupa da 0.3 a 1.5 GB sul disco.

I messaggi di LinkedIn e X risalgono a 90 giorni fa e vengono letti molto lentamente: poche letture brevi all’ora, solo di giorno, e nessuna per un giorno se il sito blocca le richieste, così il tuo account resta al sicuro (`social_history_days`, 0 lo disattiva).
