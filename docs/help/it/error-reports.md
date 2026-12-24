---
title: Segnalazioni di errore
area: security
summary: Quando qualcosa non funziona, la tua Machine comunica al team di The Machine cosa non ha funzionato e dove nel codice. Mai i tuoi messaggi, nomi o indirizzi.
covers: error-reports
code: error_feed.py, error_words.py, machine/upkeep/pacing.py, dashboard.html, sw.js
order: 4
translated: 7a625ebd267ef0ac
---
## Che cos’è

Quando qualcosa in The Machine non funziona, la tua Machine invia al nostro team una breve segnalazione anonima sull’errore, così possiamo risolverlo prima che qualcuno lo segnali. La funzione è attiva per impostazione predefinita e richiede [The Machine Network](/network).

## Cosa viene inviato

Solo questi dati, per ogni tipo di errore:

- il tipo di errore, come `KeyError`, e, se l’errore riguarda il servizio di The Machine, il passaggio in cui si è verificato;
- per una sincronizzazione o una pagina dell’app, il messaggio dell’errore dopo aver rimosso ogni dettaglio specifico: numeri, ID, testo tra virgolette, indirizzi email, link, percorsi dei file, chiavi e qualsiasi parola che potrebbe essere un nome. Se l’errore si verifica nel servizio stesso, non viene inviato alcun messaggio;
- il punto del codice di The Machine in cui si è verificato, mai una cartella del tuo computer;
- la versione dell’app, quante volte si è verificato e quando è successo la prima e l’ultima volta.

Per esempio: `IndexError.fault_event`, in `machine/faults.py:fault_event:246`, versione `05b17ee6ac79`, 1 volta.

## Cosa non viene mai inviato

Il contenuto dei tuoi messaggi, attività, bozze o chat. Nomi, indirizzi email, numeri di telefono, link o password. L’account o la persona a cui si riferiva.

## Da dove arrivano gli errori

- attività in background: controlli dei nuovi messaggi, preparazione delle attività, chat, connessioni e sincronizzazioni;
- la dashboard, nel browser o nell’app, compresi gli errori che ti ha mostrato;
- richieste dalla dashboard non riuscite o scadute: quale richiesta, mai cosa ha inviato;
- attività non riuscite degli agenti di programmazione: solo lo strumento e il tipo di errore, come sessione scaduta o limite di utilizzo raggiunto, descritti con parole nostre;
- il breve test della tua IA quando non riesce: l’errore dell’IA, dopo aver rimosso ogni dettaglio specifico;
- l’aggiornamento notturno sul tuo computer, se non riesce o resta indietro: solo il passaggio o il motivo.

Un controllo interrotto perché hai raggiunto il limite del tuo piano IA non è un errore e non viene inviato: resta in attesa fino al ripristino del limite. Non viene inviato nemmeno un controllo non riuscito perché la tua IA ha chiuso la sessione: **Serve il tuo intervento** ti chiede di accedere di nuovo. Lo stesso vale se il provider rifiuta la tua chiave API o il tuo account ha esaurito i crediti: **Serve il tuo intervento** ti indica cosa correggere.

Se Signal, WhatsApp o Telegram smette di funzionare finché non lo colleghi di nuovo, viene conteggiato una sola volta, quando si interrompe, non a ogni sincronizzazione. La relativa scheda in **Connessioni** ti chiede di collegarlo di nuovo.

Un connettore che hai aggiunto tu (un tuo file in `connectors/`) invia solo il nome del servizio e l’etichetta dell’errore, come `notes` e `notes_http: HTTP unauthorized`, così possiamo aiutarti a risolverlo. Non invia altro dal suo codice. La scheda della connessione mostra l’errore completo.

Gli errori ripetuti vengono conteggiati, non inviati di nuovo. Viene inviato al massimo un gruppo di segnalazioni ogni 10 minuti. Le conserviamo per 30 giorni.

## Limiti di frequenza

Le attività in background vengono messe in pausa quando i limiti del tuo piano IA si stanno esaurendo, per lasciare spazio alle tue chat (vedi [Il tuo modello IA](model.md)).

Se le segnalazioni di errore sono attive, la tua Machine ci comunica anche una volta al giorno quanto spesso succede: per ogni pausa, l’ora, il limite raggiunto, la durata e quanti processi sono rimasti in attesa. Non comunica cosa facevano quei processi.

## Disattivare le segnalazioni

In **Impostazioni**, **Sicurezza**, disattiva **Invia segnalazioni di errore**. Da quel momento non viene registrato né inviato altro e le segnalazioni in attesa vengono eliminate. Gli errori continuano a essere visibili sulla tua Machine, che può proporti una soluzione.

Vedi [Sicurezza e privacy](security-and-privacy.md).
