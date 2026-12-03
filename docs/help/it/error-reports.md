---
title: Segnalazioni di errore
area: security
summary: Quando qualcosa si blocca, la tua Machine comunica al team di The Machine cosa non ha funzionato e in quale punto del codice. Mai i tuoi messaggi, nomi o indirizzi.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: 14aa05877f25473b
---
## Che cosa sono

Quando qualcosa nella tua Machine si blocca, la tua Machine invia al nostro team una breve nota anonima sull’errore, così possiamo risolverlo prima che qualcuno lo segnali. L’invio è attivo per impostazione predefinita e richiede [The Machine Network](/network).

## Che cosa viene inviato

Solo queste informazioni, per ogni tipo di errore:

- il tipo di errore, per esempio `KeyError`, e, se l’errore riguarda un servizio di The Machine, il passaggio in cui si è verificato;
- se riguarda una sincronizzazione o una pagina dell’app, il relativo messaggio senza i dettagli specifici: numeri, ID, testo citato, indirizzi email, link, percorsi dei file, chiavi e qualsiasi parola che potrebbe essere un nome. Per un errore del servizio stesso non viene inviato alcun messaggio;
- il punto del codice di The Machine in cui si è verificato, mai una cartella del tuo computer;
- la versione dell’app, quante volte si è verificato e quando si è verificato la prima e l’ultima volta.

Per esempio: `IndexError.fault_event`, in `machine/faults.py:fault_event:246`, versione `05b17ee6ac79`, 1 volta.

## Che cosa non viene mai inviato

Il contenuto dei tuoi messaggi, delle tue attività, bozze o chat. Nomi, indirizzi email, numeri di telefono, link o password. L’account o la persona a cui si riferiva.

## Da dove arrivano gli errori

- attività in background: controlli di nuovi messaggi, preparazione di attività, chat, connessioni e sincronizzazioni;
- la dashboard, nel browser o nell’app, inclusi gli errori mostrati;
- richieste della dashboard non riuscite o scadute: quale richiesta, mai cosa ha inviato;
- attività non riuscite degli agenti di programmazione: solo lo strumento e il tipo di errore;
- il breve test della tua IA quando non riesce: l’errore dell’IA, senza i dettagli specifici.

Un controllo interrotto perché hai raggiunto il limite di utilizzo del tuo piano IA non è un errore e non viene inviato: resta in attesa fino al ripristino del limite. Non viene inviato neanche un controllo non riuscito perché hai effettuato la disconnessione dalla tua IA: **Serve il tuo intervento** ti chiede di accedere di nuovo.

Se Signal, WhatsApp o Telegram smette di funzionare finché non lo colleghi di nuovo, l’evento viene conteggiato una sola volta, quando si interrompe, non a ogni sincronizzazione. La relativa scheda in **Connessioni** ti chiede di collegarlo di nuovo.

Per un connettore che hai aggiunto tu, cioè un tuo file in `connectors/`, vengono inviati solo il nome del servizio e l’etichetta dell’errore, per esempio `notes` e `notes_http: HTTP unauthorized`, così possiamo aiutarti a risolverlo. Non viene inviato altro dal codice. La scheda della connessione mostra l’errore completo.

Gli errori ripetuti dello stesso tipo vengono conteggiati, ma non inviati di nuovo. Viene inviata al massimo una serie di segnalazioni ogni 10 minuti. Le conserviamo per 30 giorni.

## Frequenza

Le attività in background vengono messe in attesa quando i limiti del tuo piano IA stanno per esaurirsi, così restano risorse disponibili per le tue chat (vedi [Il tuo modello IA](model.md)).

Se le segnalazioni di errore sono attive, la tua Machine ci comunica anche una volta al giorno con quale frequenza è successo: per ogni pausa, l’ora, il limite raggiunto, la durata e il numero di attività in attesa. Non comunica di quali attività si trattava.

## Disattivare l’invio

In **Impostazioni**, **Sicurezza**, disattiva **Invia segnalazioni di errore**. Non verrà registrato né inviato altro e le segnalazioni in attesa verranno eliminate. Gli errori continueranno a essere visibili sulla tua Machine, che può proporti una soluzione.

Vedi [Sicurezza e privacy](security-and-privacy.md).
