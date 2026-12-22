---
title: Storico
area: connections
summary: Per impostazione predefinita, un anno di email, riunioni, chat e pagine Notion meno recenti, oppure tutto lo storico. Puoi cercarlo, leggerlo e conoscere meglio le persone. Non crea mai attività.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 0c5e663896b16554
---
## Cosa conserva

La tua Machine importa circa un anno di email, riunioni, pagine [Notion](notion.md) e messaggi di WhatsApp, Slack e Teams, o anche di più se lo scegli (vedi «Quanto indietro», più sotto). Puoi trovarli con la ricerca, anche per significato; le conversazioni li mostrano e il [Calendario](calendar.md) mostra le riunioni passate.

In **Connessioni** puoi vedere fin dove arriva ogni connessione, per esempio **Storico: fino a** novembre 2025.

## Cosa aggiunge al tuo Graph

Il tuo [Graph](graph.md) ne tiene conto: quanto sei in confidenza con le persone, quando hai parlato con loro l’ultima volta, chi conosce chi e le persone e organizzazioni stesse. Anche la cronologia di una persona o di un’organizzazione lo mostra, così l’ultimo contatto è sempre visibile. Le risposte di Fleet di lavoro alla domanda «chi conosce qualcuno?» usano i dati degli account di lavoro, con le stesse [regole di condivisione](sharing-rules.md) delle nuove email.

Tiene conto di circa gli ultimi 13 mesi. Lo storico più datato resta disponibile per la ricerca e la lettura.

## Cosa non fa mai

Lo storico, da solo, non crea mai un’attività o una promessa, non viene mai considerato nuovo, non avvia mai un controllo e non aggiunge elementi a un progetto. Lo storico personale resta personale, come le email personali.

Anche un messaggio più vecchio di un mese che compare solo ora viene considerato parte dello storico, per esempio una vecchia email che archivi o sposti in un’altra cartella. Le attività create in precedenza da email di questo tipo, se non le hai mai modificate, vengono chiuse una volta come «Non serve», con la possibilità di **Annulla** per un giorno.

Oltre alla ricerca per significato, il tuo modello di IA legge questi contenuti nei seguenti casi:

- quando vengono trovati dalla ricerca, per esempio per rispondere a una tua domanda o mentre lavora a un’attività
- nelle email con dettagli di prenotazioni, per [viaggi ed eventi](calendar.md#trips-and-events)
- per preparare un [riepilogo della riunione](calendar.md#ready-for-your-meetings): appunti di riunioni precedenti e alcuni messaggi meno recenti con le persone che incontrerai
- nei messaggi che hai scritto tu, per imparare come lavori, comprese le decisioni che durano nel tempo, le motivazioni, le alternative e le ipotesi che hai indicato
- se aggiungi **Cos’è cambiato?** nelle [Routine](routines.md), nelle email e nei messaggi in chat meno recenti che corrispondono a quelli nuovi sullo stesso lato, Lavoro o Personale

## Quando viene eseguito

Inizia dopo la prima scansione dei messaggi e, per ogni connessione, solo dopo averne importato la prima settimana. Vale anche per le connessioni aggiunte in seguito. Viene eseguito lentamente in background e si mette in pausa mentre è in corso un controllo o una sincronizzazione, quando un servizio chiede di rallentare o quando la tua Machine ha poco spazio. I nuovi messaggi hanno sempre la precedenza.

Una volta importato lo storico di una casella di posta, la tua Machine legge di nuovo le email che conserva per cercare dettagli di prenotazioni e biglietti. Così anche le prenotazioni meno recenti compaiono in [viaggi ed eventi](calendar.md#trips-and-events). La lettura procede altrettanto lentamente e si mette in pausa per gli stessi motivi.

Usa gli accessi già concessi a ogni connessione. Non devi approvare altro.

## Dopo un periodo di inattività

Se non è stato possibile leggere una connessione per più di una settimana, per esempio perché un computer è rimasto spento durante le vacanze, viene importata prima l’ultima settimana. Poi la tua Machine riprende da dove si era fermata e legge i messaggi precedenti, fino a 90 giorni, un po’ alla volta. I messaggi che risalgono a meno di un mese possono ancora diventare attività; quelli più datati vengono conservati nello storico.

## Appunti dai messaggi che hai scritto

Quando sono stati importati lo storico e i nuovi messaggi di una casella Gmail, la tua Machine legge una volta le email che hai scritto tu e conserva il tuo modo di lavorare: tariffe e condizioni, come preferisci che vengano fatte le cose e di cosa ti occupi.

La lettura di Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X e altre email, oltre a ciò che scrivi man mano, circa una volta al giorno, è in fase di sperimentazione: `history_notes_channels` nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) la attiva.

Questi appunti compaiono in **Apprendimento**, alla voce **Cosa ho imparato**. Ognuno indica dove e quando hai scritto quelle parole e le riporta esattamente. Puoi **Modifica**re o **Rimuovi**re qualsiasi appunto. Quelli rimossi non ricompaiono, nemmeno se ripeti la stessa cosa.

- Conta solo ciò che scrivi tu. Le richieste di altre persone non descrivono il tuo modo di lavorare, e lo stesso vale per una reazione, una citazione o un inoltro.
- Vengono conservate solo le cose che durano nel tempo: «Non faccio mai telefonate prima delle 10» viene conservato, «Mandalo domani» no.
- Quello che hai detto a un cliente resta associato a quel cliente. Vale per tutti solo ciò che hai detto ai tuoi colleghi e a nessun altro.
- Quello che dici di te, del tuo prodotto o della tua casa viene conservato come informazione su di te, in «Cosa ho imparato», mai sotto il nome della persona a cui l’hai detto. La pagina dell’altra persona elenca solo le informazioni che la riguardano, come il suo prezzo o il suo ordine, quando ne hai parlato facendo il suo nome.
- La tua Machine legge ciò che ha già a disposizione. Non recupera informazioni da Slack, WhatsApp o altri servizi.
- Ciò che hai detto a un cliente resta associato a quel cliente, nella sua pagina Graph. Vale per tutti solo ciò che hai detto ai tuoi colleghi e a nessun altro, per email o in un messaggio diretto. Le chat di gruppo e i canali Slack non stabiliscono mai una regola valida per tutti. Più persone della stessa azienda sono comunque un solo cliente. Un accordo per un cliente resta associato a lui anche se ne hai parlato con un collega. Nelle altre chat di gruppo viene conservato solo ciò che riguarda una persona specifica, per esempio chi svolge un’attività.
- Se un tuo messaggio più recente cambia qualcosa, fa fede quello più recente e l’informazione sostituita viene rimossa da «Cosa ho imparato». Puoi usare **Annulla** in **Modifiche**. Un messaggio meno recente che arriva in ritardo non sostituisce mai un’informazione più recente.
- Ogni connessione viene esaminata separatamente, in tutte le lingue in cui scrivi.
- Una stessa regola ripetuta due volte con parole diverse o da due punti di vista, oppure in parti separate (un obiettivo e il suo traguardo), viene conservata una sola volta.
- Se un appunto direbbe solo «lui» o «lei», viene indicato chi è in base al tuo messaggio oppure l’appunto viene escluso.
- La categoria Lavoro o Personale dipende dal motivo: una serata che tieni libera per il coro è Personale, anche se ne hai parlato con un cliente. Gli appunti personali non vengono mostrati nel lavoro.
- Non crea mai un’attività, una promessa o una risposta. Ciò che è finito resta finito.

Viene eseguito in background dopo la prima scansione, si mette in pausa mentre è in corso un controllo o si prepara un’attività, rispetta i limiti del tuo piano come gli altri processi in background e usa al massimo 8 piccoli cicli per passaggio. `history_notes: false` nel file delle impostazioni lo disattiva.

## Quanto indietro

Circa un anno. Per modificare l’intervallo di una connessione, apri la relativa scheda in **Connessioni**, poi **Dettagli**, e scegli **Storico**: **Disattivata**, **1 anno**, **2 anni** o **Tutti**. Se scegli un intervallo più lungo, la lettura riprende da dove si era fermata; se ne scegli uno più breve, i dati già importati restano. Sul tuo computer, `history_days` nel file delle impostazioni imposta l’intervallo per tutte le connessioni (0 lo disattiva, oppure `"all"`). Telegram e le altre fonti non importano lo storico più datato.

**Tutti** arriva fino ai dati disponibili nella fonte, allo stesso ritmo lento, dopo i nuovi messaggi e dopo il primo anno o i primi due anni di ogni altra connessione. Una casella con 100,000 email richiede circa un giorno e mezzo e occupa da 0.3 a 1.5 GB su disco.

I messaggi di LinkedIn e X risalgono a 90 giorni prima e vengono letti molto lentamente: poche letture brevi all’ora, solo di giorno. Se il sito oppone resistenza, la lettura si interrompe per un giorno, così il tuo account resta al sicuro (`social_history_days`, 0 la disattiva).
