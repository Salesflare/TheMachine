---
title: Segnalazioni di errore
area: security
summary: Quando si verifica un problema, la tua Machine comunica al team di The Machine cosa non ha funzionato e in quale punto del codice. Mai i tuoi messaggi, nomi o indirizzi.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: 43c733744b51931a
---
## Cosa viene inviato

Quando si verifica un problema in The Machine, la tua Machine invia al nostro team una breve segnalazione anonima, così possiamo risolverlo prima che qualcuno lo segnali. L’invio è attivo per impostazione predefinita e richiede [The Machine Network](/network).

## Quali dati vengono inviati

Solo queste informazioni, per ogni tipo di errore:

- il tipo di errore, come `KeyError`, e, se si verifica nel servizio di The Machine, il passaggio in cui si è verificato;
- per un errore di sincronizzazione o della pagina dell’app, il relativo messaggio dopo aver rimosso ogni dato specifico: numeri, ID, testo tra virgolette, indirizzi email, link, percorsi dei file, chiavi e qualsiasi parola che potrebbe essere un nome. Se l’errore si verifica nel servizio stesso, non viene inviato alcun messaggio;
- il punto in cui si è verificato nel codice di The Machine, mai in una cartella del tuo computer;
- la versione dell’app, quante volte si è verificato e quando si è verificato la prima e l’ultima volta.

Per esempio: `IndexError.fault_event`, in `machine/faults.py:fault_event:246`, versione `05b17ee6ac79`, 1 volta.

## Cosa non viene mai inviato

Il contenuto dei tuoi messaggi, delle tue attività, bozze o chat. Nomi, indirizzi email, numeri di telefono, link o password. L’account o la persona a cui si riferiva.

## Da dove vengono gli errori

- attività in background: controllo di nuovi messaggi, preparazione di attività, chat, Connessioni e sincronizzazioni;
- la dashboard, nel browser o nell’app, compresi gli errori mostrati;
- richieste della dashboard non riuscite o scadute: quale richiesta, mai i dati inviati;
- attività non riuscite dell’agente di programmazione: solo lo strumento e il tipo di errore;
- il breve test della tua IA quando non funziona: l’errore dell’IA, dopo aver rimosso ogni dato specifico.

Una verifica interrotta perché hai raggiunto il limite di utilizzo del tuo piano IA non è un errore e non viene inviata: resta in attesa fino al ripristino del limite. Lo stesso vale per una verifica non riuscita perché la tua IA non è connessa: **Serve il tuo intervento** ti chiede di accedere di nuovo.

Un connettore che hai aggiunto tu (il tuo file in `connectors/`) invia solo il nome del servizio e l’etichetta dell’errore, come `notes` e `notes_http: HTTP unauthorized`, così possiamo aiutarti a risolverlo. Non invia altro codice. La scheda della connessione mostra l’errore completo.

Gli errori ripetuti vengono conteggiati, non inviati di nuovo. Viene inviato al massimo un gruppo di segnalazioni ogni 10 minuti. Le conserviamo per 30 giorni.

## Gestione del ritmo

Le attività in background vengono messe in attesa quando i limiti del tuo piano IA stanno per esaurirsi, così restano risorse per le tue chat (vedi [Il tuo modello IA](model.md)).

Se le segnalazioni di errore sono attive, la tua Machine ci comunica anche una volta al giorno con quale frequenza è successo: per ogni pausa, l’ora, il limite raggiunto, la durata e quante attività sono rimaste in attesa. Non include informazioni sulle attività.

## Disattivare

In **Impostazioni**, **Sicurezza**, disattiva **Invia segnalazioni di errore**. Non verrà registrato né inviato altro e i dati in attesa verranno eliminati. Gli errori continuano a essere mostrati sulla tua Machine, che può proporti una soluzione.

Vedi [Sicurezza e privacy](security-and-privacy.md).
