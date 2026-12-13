---
title: Storico
area: connections
summary: Per impostazione predefinita, un anno di email, riunioni, chat e pagine Notion meno recenti, oppure tutto lo storico, per cercare, leggere e conoscere le persone. Mai un’attività.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: cfea7be482398132
---
## Cosa conserva

La tua Machine importa circa un anno di email, riunioni, pagine [Notion](notion.md) e messaggi di WhatsApp, Slack e Teams, o anche di più se scegli questa opzione (vedi Quanto indietro, qui sotto). Puoi trovarli con la Ricerca, anche per significato. Sono visibili nelle conversazioni e il [Calendario](calendar.md) mostra le riunioni passate.

In **Connessioni** trovi fino a che data risale lo storico di ogni connessione, per esempio **Cronologia: fino a** novembre 2025.

## Cosa aggiunge al tuo Graph

Il tuo [Graph](graph.md) ne tiene conto: quanto sei in contatto con le persone, quando hai parlato con loro l’ultima volta, chi conosce chi e le persone e le organizzazioni stesse. Anche la Cronologia di una persona o di un’organizzazione ne tiene conto, così l’ultimo contatto è sempre visibile. Le risposte di Fleet alla domanda «chi conosce qualcuno» usano lo storico degli account di lavoro, con le stesse [regole di condivisione](sharing-rules.md) delle nuove email.

Tiene conto di circa gli ultimi 13 mesi. Lo storico più vecchio è disponibile per la ricerca e la lettura.

## Cosa non fa mai

Non crea mai un’attività né una promessa, non la considera mai una novità, non avvia mai un controllo e non la aggiunge mai a un progetto. Lo storico personale resta personale, come le email personali.

A parte la Ricerca per significato, il tuo modello IA lo legge solo in quattro casi:

- quando una ricerca trova qualcosa, per esempio in risposta a una tua domanda o mentre è in corso un’attività
- nelle email con i dettagli di una prenotazione, per [viaggi ed eventi](calendar.md#trips-and-events)
- in un [briefing per una riunione](calendar.md#ready-for-your-meetings): note di riunioni precedenti e alcuni messaggi meno recenti delle persone che incontrerai
- nei messaggi che hai scritto tu, via email o in chat, per capire come lavori (vedi Note dai tuoi messaggi, qui sotto)

## Quando viene eseguito

Inizia dopo la prima lettura dei tuoi messaggi. Per ogni connessione, inizia solo dopo aver importato la prima settimana, anche se la aggiungi in seguito. Procede lentamente in background e si mette in pausa mentre è in corso un controllo o una sincronizzazione, quando un servizio chiede di rallentare o quando la tua Machine ha poco spazio. I nuovi messaggi hanno sempre la precedenza.

Dopo aver importato lo storico di una casella di posta, la tua Machine rilegge una volta le email conservate per cercare i dettagli di prenotazioni e biglietti, così anche le prenotazioni meno recenti compaiono in [viaggi ed eventi](calendar.md#trips-and-events). Procede altrettanto lentamente e si mette in pausa per gli stessi motivi.

Usa gli accessi già concessi a ogni connessione. Non devi approvare altro.

## Note dai tuoi messaggi

Dopo aver importato lo storico e i nuovi messaggi di una casella Gmail, la tua Machine legge una volta le email che hai scritto tu e conserva informazioni su come lavori: tariffe e condizioni, come preferisci che vengano fatte le cose e di cosa ti occupi.

Stiamo sperimentando la lettura anche di Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X e altre email, oltre a quella dei messaggi che scrivi man mano, circa una volta al giorno: `history_notes_channels` nella [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) attiva questa funzione.

Le informazioni compaiono in **Apprendimento**, sotto **Cosa ho imparato**, ciascuna con il luogo e la data in cui l’hai scritta e le tue parole. Puoi **Modifica** o **Rimuovi** qualsiasi informazione. Quelle rimosse non tornano, anche se le ripeti.

- Conta solo ciò che scrivi tu. Le richieste di altre persone non descrivono il tuo modo di lavorare, e lo stesso vale per reazioni, citazioni e messaggi inoltrati.
- Solo ciò che vale nel tempo: «Non faccio mai chiamate prima delle 10» viene conservato, «mandalo domani» no.
- Ciò che hai detto a un cliente resta associato a quel cliente. Vale per tutti solo ciò che hai detto ai tuoi colleghi e a nessun altro.
- La tua Machine legge ciò che ha già. Non chiede nulla a Slack, WhatsApp o ad altri servizi.
- Ciò che hai detto a un cliente resta nella sua pagina Graph. Vale per tutti solo se l’hai detto soltanto ai tuoi colleghi, via email o in un messaggio diretto. Le chat di gruppo e i canali Slack non diventano mai una regola per tutti. Più persone della stessa azienda sono comunque un solo cliente. Un accordo per un cliente resta associato a quel cliente anche se ne hai parlato con un collega. Dalle altre chat di gruppo conserva solo le informazioni che riguardano una persona, per esempio chi svolge un’attività.
- Se un tuo messaggio più recente modifica un’informazione, prevale quello nuovo e l’informazione sostituita viene rimossa da Cosa ho imparato. Puoi **Annulla** l’operazione sotto **Modifiche**. Un messaggio meno recente che arriva in ritardo non sostituisce mai un’informazione più nuova.
- La lettura avviene separatamente per ogni connessione e in tutte le lingue che usi.
- Una stessa regola ripetuta due volte con parole diverse, da due prospettive o in parti (un obiettivo e il suo traguardo) viene conservata una sola volta.
- Se una nota direbbe solo «lui» o «lei», viene indicato a chi si riferisce usando il tuo messaggio, oppure la nota viene esclusa.
- L’etichetta Lavoro o Personale dipende dal motivo: una serata tenuta libera per il tuo coro è Personale, anche se ne hai parlato con un cliente. Le note Personali non vengono incluse nel lavoro.
- Mai un’attività, una promessa o una risposta. Ciò che è finito resta finito.

La funzione viene eseguita in background dopo la prima lettura e attende mentre è in corso un controllo o si prepara un’attività. Rispetta i limiti del tuo piano, come gli altri processi in background, e usa al massimo 8 passaggi brevi per ciclo. `history_notes: false` nel file delle impostazioni la disattiva.

## Quanto indietro

Circa un anno. Per modificare l’intervallo di una connessione, apri la relativa scheda in **Connessioni**, poi **Dettagli** e scegli **Storico**: **Disattivata**, **1 anno**, **2 anni** o **Tutti**. Se scegli un intervallo più ampio, l’importazione riprende da dove si era fermata. Se ne scegli uno più breve, i dati già importati restano. Sul tuo computer, `history_days` nel file delle impostazioni imposta l’intervallo per tutte le connessioni (0 lo disattiva oppure puoi usare `"all"`). Telegram e le altre fonti non importano lo storico meno recente.

**Tutti** importa tutto ciò che è disponibile nella fonte, con lo stesso ritmo lento, dopo i nuovi messaggi e dopo aver importato il primo anno o i primi due anni di ogni altra connessione. Una casella con 100,000 email richiede circa un giorno e mezzo e da 0.3 a 1.5 GB di spazio su disco.

I messaggi di LinkedIn e X risalgono a 90 giorni fa e vengono letti molto lentamente: poche letture brevi all’ora, solo di giorno, e nessuna per un giorno se il sito oppone resistenza, così il tuo account resta al sicuro (`social_history_days`, 0 disattiva questa funzione).
