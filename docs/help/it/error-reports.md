---
title: Segnalazioni di errore
area: security
summary: Quando qualcosa non funziona, la tua Machine comunica al team di The Machine cosa non ha funzionato e dove nel codice. Mai i tuoi messaggi, nomi o indirizzi.
covers: error-reports
code: machine/error_feed.py, error_words.py, machine/upkeep/pacing.py, dashboard.html, sw.js
order: 4
translated: 8b0d806689c08c28
---
## Cos’è

Quando qualcosa in The Machine non funziona, la tua Machine invia al nostro team una breve nota anonima sull’errore, così possiamo risolverlo prima che qualcuno lo segnali. L’opzione è attiva per impostazione predefinita e richiede [The Machine Network](/network).

## Cosa viene inviato

Solo queste informazioni, per ogni tipo di errore:

- il tipo di errore, per esempio `KeyError`, e, per un errore nel servizio di The Machine, il passaggio in cui si è verificato;
- per una sincronizzazione o la pagina dell’app, il messaggio senza dettagli specifici: numeri, ID, testo tra virgolette, indirizzi email, link, percorsi dei file, chiavi e parole che potrebbero essere nomi. Per un errore nel servizio non viene inviato alcun messaggio;
- il punto del codice di The Machine in cui si è verificato, mai una cartella sul tuo computer;
- la versione dell’app, quante volte è successo e quando si è verificato la prima e l’ultima volta.

Per esempio: `IndexError.fault_event`, in `machine/faults.py:fault_event:246`, versione `05b17ee6ac79`, 1 volta.

## Cosa non viene mai inviato

Il contenuto dei tuoi messaggi, delle tue attività, delle tue bozze o delle tue chat. Nomi, indirizzi email, numeri di telefono, link o password. L’account o la persona a cui si riferiva.

## Da dove arrivano gli errori

- lavoro in background: controlli di nuovi messaggi, preparazione di attività, chat, connessioni e sincronizzazioni;
- la dashboard, nel browser o nell’app, inclusi gli errori mostrati;
- richieste della dashboard non riuscite o scadute: quale richiesta, mai i dati inviati;
- attività degli agenti di programmazione non riuscite: solo lo strumento e il tipo di errore, per esempio sessione disconnessa o limite di utilizzo, descritti con parole nostre;
- il breve test della tua IA quando non riesce: l’errore dell’IA, senza dettagli specifici;
- l’aggiornamento notturno sul tuo computer quando non riesce o resta indietro: solo il passaggio o il motivo.

Un controllo che si è fermato perché ha raggiunto il limite di utilizzo del tuo piano IA non è un errore e non viene inviato: resta in attesa del ripristino del limite. Lo stesso vale per un controllo non riuscito perché la tua IA è disconnessa: **Serve il tuo intervento** ti chiede di accedere di nuovo. E lo stesso vale se il tuo provider ha rifiutato la tua chiave API o il tuo account ha esaurito i crediti: **Serve il tuo intervento** indica cosa correggere.

Quando Signal, WhatsApp o Telegram si interrompe finché non lo colleghi di nuovo, viene conteggiato una sola volta, al momento dell’interruzione, non a ogni sincronizzazione. La relativa scheda in **Connessioni** ti chiede di collegarlo di nuovo.

Un connettore che hai aggiunto tu (il tuo file in `connectors/`) invia solo il nome del servizio e l’etichetta dell’errore, per esempio `notes` e `notes_http: HTTP unauthorized`, così possiamo aiutarti a risolverlo. Non invia nient’altro dal suo codice. La scheda della connessione mostra l’errore completo.

Gli errori ripetuti vengono conteggiati, non inviati di nuovo. Viene inviata al massimo un gruppo ogni 10 minuti. Li conserviamo per 30 giorni.

## Frequenza

Il lavoro in background aspetta quando i limiti del tuo piano IA si avvicinano, per lasciare spazio alle tue chat (vedi [Il modello della tua IA](model.md)).

Quando vengono inviate segnalazioni di errore, la tua Machine ci comunica anche una volta al giorno con quale frequenza è successo: per ogni pausa, l’ora, il limite raggiunto, la durata e quanti processi sono rimasti in attesa. Non ci dice nulla sui processi.

## Disattivare

In **Impostazioni**, vai su **Sicurezza** e disattiva **Aiuta a migliorare The Machine**. In questo modo si interrompono anche l’invio di [apprendimenti e voti](share-learnings.md) e degli argomenti dell’aiuto. Non vengono registrati né inviati altri dati e le segnalazioni in attesa vengono eliminate. Gli errori continuano a essere visibili sulla tua Machine, che può suggerire una soluzione.

Vedi [Sicurezza e privacy](security-and-privacy.md).
