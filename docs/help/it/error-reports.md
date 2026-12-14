---
title: Segnalazioni di errore
area: security
summary: Quando qualcosa si blocca, la tua Machine comunica al team di The Machine che cosa non ha funzionato e in quale punto del codice. Mai i tuoi messaggi, nomi o indirizzi.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: da0ef0291f378c40
---
## Che cosa sono

Quando qualcosa in The Machine si blocca, la tua Machine invia al nostro team una breve nota anonima sull’errore, così possiamo correggerlo prima che qualcuno lo segnali. Le segnalazioni sono attive per impostazione predefinita e richiedono [The Machine Network](/network).

## Che cosa viene inviato

Solo questi dati, per ogni tipo di errore:

- il tipo di errore, per esempio `KeyError`, e, per un errore nel servizio di The Machine, la fase in cui si è verificato;
- per una sincronizzazione o la pagina dell’app, il relativo messaggio senza i dati specifici: numeri, ID, testo tra virgolette, indirizzi email, link, percorsi di file, chiavi e qualsiasi parola che potrebbe essere un nome. Per un errore nel servizio stesso non viene inviato alcun messaggio;
- il punto in cui si è verificato nel codice di The Machine, mai una cartella sul tuo computer;
- la versione dell’app, quante volte è successo e la prima e l’ultima volta.

Per esempio: `IndexError.fault_event`, in `machine/faults.py:fault_event:246`, versione `05b17ee6ac79`, 1 volta.

## Che cosa non viene mai inviato

Il contenuto dei tuoi messaggi, delle tue attività, bozze o chat. Nomi, indirizzi email, numeri di telefono, link o password. L’account o la persona a cui si riferiva.

## Da dove arrivano gli errori

- attività in background: controlli di nuovi messaggi, preparazione di attività, chat, connessioni e sincronizzazioni;
- la dashboard, nel browser o nell’app, compresi gli errori che ti mostra;
- richieste della dashboard non riuscite o scadute: quale richiesta, mai i dati inviati;
- attività di agenti di programmazione non riuscite: solo lo strumento e il tipo di errore, per esempio sessione disconnessa o limite di utilizzo, descritti con parole nostre;
- il breve test della tua IA quando non riesce: l’errore dell’IA senza i dati specifici;
- l’aggiornamento notturno sul tuo computer quando non riesce o resta indietro: solo la fase o il motivo.

Un controllo interrotto perché hai raggiunto il limite di utilizzo del tuo piano IA non è un errore e non viene inviato: aspetta il ripristino del limite. Lo stesso vale per un controllo non riuscito perché la sessione della tua IA è disconnessa: **Serve il tuo intervento** ti chiede di accedere di nuovo.

Quando Signal, WhatsApp o Telegram si interrompe finché non lo colleghi di nuovo, l’interruzione viene conteggiata una volta sola, non a ogni sincronizzazione. La relativa scheda in **Connessioni** ti chiede di collegarlo di nuovo.

Un connettore che hai aggiunto tu (un tuo file in `connectors/`) invia solo il nome del servizio e l’etichetta dell’errore, per esempio `notes` e `notes_http: HTTP unauthorized`, così possiamo aiutarti a risolverlo. Nient’altro del suo codice. La scheda della connessione mostra l’errore completo.

Gli errori ripetuti vengono conteggiati, ma non inviati di nuovo. Viene inviata al massimo una serie di segnalazioni ogni 10 minuti. Le conserviamo per 30 giorni.

## Ritmi

Le attività in background vengono sospese quando i limiti del tuo piano IA stanno per esaurirsi, per lasciare spazio alle tue chat ([Il tuo modello IA](model.md)).

Con le segnalazioni di errore attive, la tua Machine ci comunica anche una volta al giorno quanto spesso è successo: per ogni pausa, l’ora, il limite raggiunto, la durata e quante attività sono rimaste in attesa. Nessuna informazione sul contenuto delle attività.

## Disattivare le segnalazioni

In **Impostazioni**, vai su **Sicurezza** e disattiva **Invia segnalazioni di errore**. Non vengono registrati né inviati altri dati e quelli in attesa vengono eliminati. Gli errori continuano a essere visibili sulla tua Machine, che può proporti una soluzione.

Vedi [Sicurezza e privacy](security-and-privacy.md).
