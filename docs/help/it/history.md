---
title: Storico
area: connections
summary: Per impostazione predefinita, conserva un anno di email, riunioni e messaggi di WhatsApp, Slack e Teams, oppure tutto lo storico. Puoi cercare e leggere i messaggi e conoscere meglio le persone. Non crea mai attività.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 5629d9da33b3629c
---
## Cosa conserva

La tua Machine importa circa un anno di email, riunioni e messaggi di WhatsApp, Slack e Teams, oppure un periodo più lungo se lo scegli (vedi Come scegliere il periodo, più avanti). Puoi trovarli con la ricerca, anche per significato; le conversazioni li mostrano e il [Calendario](calendar.md) mostra le riunioni passate.

Ogni connessione in **Connessioni** indica fino a che data risale, ad esempio **Storico: fino a** novembre 2025.

## Cosa aggiunge al tuo Graph

Il tuo [Graph](graph.md) ne tiene conto: quanto sei in contatto con le persone, quando hai parlato con loro l’ultima volta, chi conosce chi, oltre alle persone e alle organizzazioni stesse. Lo storico compare anche nella cronologia di una persona o di un’organizzazione, così l’ultimo contatto è sempre visibile. Le risposte di Fleet di lavoro a domande come «chi conosce qualcuno» lo usano per gli account di lavoro, con le stesse [regole di condivisione](sharing-rules.md) delle nuove email.

Tiene conto degli ultimi 13 mesi circa. Lo storico più vecchio resta disponibile per la ricerca e la lettura.

## Cosa non fa mai

Non crea mai attività né promesse, non considera mai i messaggi come nuovi, non avvia mai un controllo e non aggiunge mai informazioni a un progetto. Lo storico personale resta personale, come le email personali.

A parte la ricerca per significato, il tuo modello IA legge lo storico solo in questi quattro casi:

- nei risultati di una ricerca, ad esempio per rispondere a una domanda o per lavorare a un’attività
- nelle email con dettagli di prenotazioni, per [viaggi ed eventi](calendar.md#trips-and-events)
- in un [briefing per le riunioni](calendar.md#ready-for-your-meetings): appunti di riunioni precedenti e alcuni messaggi meno recenti con le persone che incontrerai
- una volta per casella di posta, nelle email che hai scritto tu, per imparare come lavori (vedi Appunti dalle tue vecchie email, più avanti)

## Quando viene eseguito

Inizia dopo la prima analisi dei messaggi e, per ogni connessione, solo una volta completata la prima settimana. Vale anche per le connessioni che aggiungi in seguito. Lavora lentamente in background e si mette in pausa mentre è in corso un controllo o una sincronizzazione, quando un servizio gli chiede di rallentare o quando la tua Machine ha poco spazio. Le nuove email hanno sempre la precedenza.

Una volta importato lo storico di una casella di posta, la tua Machine rilegge le email conservate per trovare dettagli di prenotazioni e biglietti, così anche quelli meno recenti compaiono in [viaggi ed eventi](calendar.md#trips-and-events). Procede altrettanto lentamente e si mette in pausa per gli stessi motivi.

Usa gli accessi già concessi a ogni connessione. Non devi approvare altro.

## Appunti dalle tue vecchie email

Dopo aver importato lo storico e le nuove email di una casella di posta, la tua Machine legge una volta le email che hai scritto tu e conserva informazioni sul tuo modo di lavorare: tariffe e condizioni, come preferisci svolgere le attività e di cosa ti occupi. Le trovi in **Apprendimento**, sotto **Cosa ho imparato**, insieme alla data in cui le hai scritte e alle tue parole. Puoi **Modifica** o **Rimuovi** qualsiasi informazione. Quelle rimosse non ricompaiono.

- Conta solo quello che hai scritto tu. Le richieste di altre persone non descrivono il tuo modo di lavorare.
- Ciò che hai detto a un cliente resta associato a lui, nella sua pagina Graph, a meno che quello che hai scritto non descriva il tuo modo di lavorare con tutti o tu l’abbia detto solo ai tuoi colleghi. Più persone della stessa azienda contano comunque come un solo cliente. Anche un accordo per un cliente resta associato a lui se ne hai parlato con un collega.
- Se una tua email più recente modifica qualcosa, prevale quella più recente.
- Ogni casella di posta viene analizzata separatamente, in qualsiasi lingua tu scriva.
- Se una regola è stata scritta due volte con parole diverse, da due prospettive o in più parti (un obiettivo e il suo traguardo, per esempio), viene conservata una sola volta.
- Se un appunto direbbe soltanto «lui» o «lei», specifica di chi si tratta in base al messaggio oppure viene omesso.
- La distinzione tra lavoro e personale dipende dal motivo: una serata lasciata libera per il coro è personale, anche se ne hai parlato con un cliente. Gli appunti personali non vengono usati per il lavoro.
- Non crea mai attività, promesse o risposte. Ciò che è finito resta finito.

L’elaborazione avviene in background dopo la prima analisi e rispetta i limiti del tuo piano, come gli altri processi in background. Usa al massimo 8 piccoli passaggi per casella di posta. Puoi disattivarla con `history_notes: false` nel file delle impostazioni.

## Come scegliere il periodo

Circa un anno. Per modificare il periodo di una connessione, apri la sua scheda in **Connessioni**, poi **Dettagli** e scegli **Storico**: **Disattivata**, **1 anno**, **2 anni** o **Tutti**. Se scegli un periodo più lungo, l’importazione riprende da dove si era fermata; se ne scegli uno più breve, conserva ciò che è già stato importato. Sul tuo computer, `history_days` nel file delle impostazioni imposta il periodo per tutte le connessioni (0 lo disattiva, oppure `"all"`). Telegram e le altre fonti non importano lo storico precedente.

**Tutti** importa tutti i dati disponibili nella fonte, allo stesso ritmo lento, dopo le nuove email e dopo il primo anno o i primi due anni di ogni altra connessione. Una casella con 100.000 email richiede circa un giorno e mezzo e occupa da 0.3 a 1.5 GB su disco.

I messaggi di LinkedIn e X risalgono a 90 giorni prima e vengono letti molto lentamente: qualche piccola lettura all’ora, solo di giorno, e nessuna lettura per un giorno se il sito oppone resistenza, così il tuo account resta al sicuro (`social_history_days`, 0 lo disattiva).
