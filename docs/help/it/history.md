---
title: Storico
area: connections
summary: Per impostazione predefinita, un anno di email, riunioni, chat e pagine Notion meno recenti, oppure tutto lo storico, da cercare e consultare per conoscere meglio le persone. Non crea mai attività.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: b6e949f4a44a7452
---
## Cosa conserva

La tua Machine importa circa un anno di email, riunioni, pagine [Notion](notion.md) e messaggi di WhatsApp, Slack e Teams, o un periodo più lungo se lo scegli (vedi «Quanto indietro», qui sotto). Puoi trovarli con la ricerca, anche per significato; le conversazioni li mostrano e il [Calendario](calendar.md) mostra le riunioni passate.

In **Connessioni** trovi fino a che data risale ogni connessione, per esempio **Storico: fino a** novembre 2025.

## Cosa aggiunge al tuo Graph

Il tuo [Graph](graph.md) usa questi dati per calcolare quanto sei in contatto con le persone, quando avete parlato l’ultima volta e chi conosce chi, oltre a raccogliere informazioni sulle persone e sulle organizzazioni. Anche la cronologia di una persona o di un’organizzazione li mostra, così il contatto più recente è sempre disponibile. Le risposte della tua Fleet alla domanda «chi conosce questa persona» usano i dati degli account di lavoro, con le stesse [regole di condivisione](sharing-rules.md) delle nuove email.

I dati vengono conteggiati per circa gli ultimi 13 mesi. Lo storico più vecchio resta disponibile per la ricerca e la lettura.

## Cosa non fa mai

Lo storico, da solo, non crea mai un’attività o una promessa, non viene mai considerato come nuovo, non avvia mai un controllo e non aggiunge mai elementi a un progetto. Lo storico personale resta privato, come le email personali.

Anche un messaggio più vecchio di un mese che viene trovato solo ora viene considerato storico, per esempio una vecchia email che archivi o sposti in un’altra cartella. Le attività create in precedenza da queste email e che non hai modificato vengono chiuse una volta come Non serve, con **Annulla** disponibile per un giorno.

A parte la ricerca per significato, il tuo modello di IA legge questi dati nei seguenti casi:

- nei risultati di ricerca, per esempio quando fai una domanda o mentre viene svolta un’attività
- nelle email con dettagli di prenotazioni, per [viaggi ed eventi](calendar.md#trips-and-events)
- nel [riepilogo prima di una riunione](calendar.md#ready-for-your-meetings): note delle riunioni precedenti e alcuni messaggi meno recenti scambiati con le persone che incontrerai
- nei messaggi che hai scritto tu, per imparare come lavori, incluse le decisioni durature, le motivazioni, le alternative e le ipotesi che hai espresso
- se aggiungi **Cos’è cambiato?** nelle [Routine](routines.md), nei messaggi email e nelle chat meno recenti che corrispondono a quelli nuovi, nella stessa area, Lavoro o Personale

## Quando viene eseguito

L’importazione inizia dopo la prima occhiata ai messaggi. Per ogni connessione, parte solo quando i messaggi della sua prima settimana sono stati importati, anche per una connessione aggiunta in seguito. Viene eseguita lentamente in background e si interrompe mentre è in corso un controllo o una sincronizzazione, se un servizio chiede di rallentare o se la tua Machine ha poco spazio. I nuovi messaggi hanno sempre la precedenza.

Una volta importato lo storico di una casella di posta, la tua Machine rilegge le email che conserva per trovare dettagli di prenotazioni e biglietti, così anche le prenotazioni meno recenti compaiono in [viaggi ed eventi](calendar.md#trips-and-events). La lettura procede altrettanto lentamente e si interrompe per gli stessi motivi.

Usa gli accessi già disponibili per ogni connessione. Non devi approvare niente di nuovo.

## Dopo un periodo di inattività

Se non è stato possibile leggere una connessione per più di una settimana, per esempio perché un computer è rimasto spento durante le vacanze, i messaggi dell’ultima settimana vengono importati per primi. Poi la tua Machine torna indietro fino al punto in cui si era fermata, al massimo 90 giorni, poco alla volta. I messaggi più recenti di un mese possono ancora diventare attività; quelli più vecchi vengono conservati come storico.

## Note dai messaggi che hai scritto

Quando lo storico e i nuovi messaggi di una casella Gmail sono stati importati, la tua Machine legge una volta le email che hai scritto tu e conserva informazioni sul tuo modo di lavorare: tariffe e condizioni, come preferisci che vengano fatte le cose e di cosa ti occupi.

È in fase di sperimentazione la lettura anche di Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X e altre email, oltre a ciò che scrivi man mano, circa una volta al giorno. Per attivarla, usa `history_notes_channels` nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Le note compaiono in **Apprendimento**, **Cosa ho imparato**, con l’indicazione di dove e quando le hai scritte e le tue parole esatte. Con **Modifica** o **Rimuovi** puoi cambiare o togliere qualsiasi nota. Una nota rimossa non ricompare, nemmeno se ripeti la stessa cosa.

- Conta solo ciò che hai scritto tu. Le richieste di altre persone non descrivono il tuo modo di lavorare, e lo stesso vale per le reazioni, le citazioni e i messaggi inoltrati.
- Vengono conservate solo le informazioni durature: «Non faccio mai telefonate prima delle 10» viene conservato, «mandalo domani» no.
- Ciò che hai detto a un cliente resta associato a quel cliente. Vale per tutti solo ciò che hai detto ai tuoi colleghi, e a nessun altro.
- Ciò che dici di te, del tuo prodotto o della tua casa viene conservato come informazione su di te, in «Cosa ho imparato», mai nella pagina della persona a cui l’hai detto. La sua pagina elenca solo le informazioni che la riguardano, per esempio il suo prezzo o il suo ordine, se ne hai parlato usando il suo nome.
- Legge solo ciò che la tua Machine ha già. Non chiede nulla a Slack, WhatsApp o ad altri servizi.
- Ciò che hai detto a un cliente resta associato a lui, nella sua pagina Graph. Vale per tutti solo se lo hai detto soltanto ai tuoi colleghi, per email o in un messaggio diretto. Le chat di gruppo e i canali Slack non creano mai una regola valida per tutti. Più persone della stessa azienda sono comunque un solo cliente. Un accordo per un cliente resta associato a lui anche se ne hai parlato con un collega. Nelle altre chat di gruppo viene conservato solo ciò che riguarda una persona specifica, per esempio chi svolge un’attività.
- Se un tuo messaggio più recente modifica un’informazione, prevale quello nuovo e l’informazione sostituita viene rimossa da «Cosa ho imparato». Puoi usare **Annulla** in **Modifiche**. Un messaggio più vecchio che arriva in ritardo non sostituisce mai un’informazione più recente.
- Ogni connessione viene analizzata separatamente, in qualsiasi lingua tu scriva.
- La stessa regola, scritta due volte con parole diverse o da due punti di vista, oppure in più parti (un obiettivo e il suo traguardo), viene conservata una sola volta.
- Una nota che direbbe solo «lui» o «lei» specifica di chi si tratta in base al tuo messaggio, oppure viene omessa.
- Le note vengono classificate come Lavoro o Personale in base al motivo: una serata che tieni libera per il tuo coro è Personale, anche se ne hai parlato con un cliente. Le note Personali restano fuori dal lavoro.
- Le informazioni private non vengono mai conservate: salute, vita sentimentale, fede, politica, retribuzione, risparmi o debiti, password e codici, o ciò che è stato detto in confidenza. Se una di queste informazioni era già stata conservata, viene rimossa una volta. **Modifiche** indica quante, con **Annulla** per ripristinarle.
- Non crea mai un’attività, una promessa o una risposta. Ciò che è finito resta finito.

Viene eseguita in background dopo la prima occhiata e si ferma mentre è in corso un controllo o si prepara un’attività. Rispetta i limiti del tuo piano, come gli altri processi in background, e usa al massimo 9 brevi passaggi per ogni ciclo. `history_notes: false` nel file delle impostazioni la disattiva.

## Quanto indietro

Circa un anno. Per modificare il periodo di una connessione, apri la relativa scheda in **Connessioni**, poi **Dettagli**, quindi scegli **Storico**: **Disattivata**, **1 anno**, **2 anni** o **Tutti**. Se scegli un periodo più lungo, l’importazione riprende da dove si era fermata; se ne scegli uno più breve, i dati già importati restano. Sul tuo computer, `history_days` nel file delle impostazioni definisce il periodo per tutte le connessioni (0 lo disattiva, oppure `"all"`). Telegram e le altre fonti non importano lo storico più vecchio.

**Tutti** importa tutti i dati disponibili nella fonte, allo stesso ritmo lento, dopo i nuovi messaggi e dopo il primo anno o i primi due anni di ogni altra connessione. Una casella con 100.000 email richiede circa un giorno e mezzo e occupa da 0,3 a 1,5 GB su disco.

I messaggi LinkedIn e X risalgono a 90 giorni prima e vengono letti molto lentamente: poche letture brevi all’ora, solo di giorno, e nessuna per un giorno se il sito oppone resistenza, così il tuo account resta al sicuro (`social_history_days`, 0 disattiva questa funzione).
