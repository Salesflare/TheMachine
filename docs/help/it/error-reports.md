---
title: Segnalazioni di errore
area: security
summary: Quando qualcosa si rompe, la tua Machine comunica al team di The Machine che cosa non ha funzionato e dove nel codice. Mai i tuoi messaggi, nomi o indirizzi.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: cb79f8a995350fdb
---
## Che cos’è

Quando qualcosa in The Machine si rompe, la tua Machine invia al nostro team una breve segnalazione anonima sull’errore, così possiamo risolverlo prima che qualcuno lo segnali. L’invio è attivo per impostazione predefinita e richiede [The Machine Network](/network).

## Cosa viene inviato

Solo queste informazioni, per ogni tipo di errore:

- il tipo di errore, ad esempio `KeyError`, e, per un errore nel servizio di The Machine, il passaggio in cui si è verificato;
- per una sincronizzazione o la pagina dell’app, il messaggio, dopo aver rimosso i dati specifici: numeri, ID, testo citato, indirizzi email, link, percorsi dei file, chiavi e qualsiasi parola che potrebbe essere un nome. Per un errore nel servizio stesso non viene inviato alcun messaggio;
- il punto del codice di The Machine in cui si è verificato, mai una cartella sul tuo computer;
- la versione dell’app, quante volte si è verificato e quando è successo la prima e l’ultima volta.

Per esempio: `IndexError.fault_event`, in `machine/faults.py:fault_event:246`, versione `05b17ee6ac79`, 1 volta.

## Cosa non viene mai inviato

Il contenuto dei tuoi messaggi, delle tue attività, delle bozze o delle chat. Nomi, indirizzi email, numeri di telefono, link o password. L’account o la persona a cui si riferiva.

## Da dove arrivano gli errori

- attività in background: controlli dei nuovi messaggi, preparazione delle attività, chat, connessioni e sincronizzazioni;
- la dashboard, nel browser o nell’app, compresi gli errori che ti mostra;
- richieste della dashboard non riuscite o scadute: quale richiesta, mai i dati che ha inviato;
- attività non riuscite degli agenti di programmazione: solo lo strumento e il tipo di errore, ad esempio sessione disconnessa o limite di utilizzo raggiunto, descritti con parole nostre;
- il breve test della tua IA quando non riesce: l’errore dell’IA, senza i dati specifici.

Un controllo che si è fermato al limite di utilizzo del tuo piano IA non è un errore e non viene inviato: **Serve il tuo intervento** ti chiede di accedere di nuovo.

Quando la connessione a Signal, WhatsApp o Telegram si interrompe e devi collegarla di nuovo, l’evento viene conteggiato una sola volta, al momento dell’interruzione, non a ogni sincronizzazione. La relativa scheda in **Connessioni** ti chiede di collegarla di nuovo.

Un connettore che hai aggiunto tu (un tuo file in `connectors/`) invia solo il nome del servizio e l’etichetta dell’errore, ad esempio `notes` e `notes_http: HTTP unauthorized`, così possiamo aiutarti a risolverlo. Nient’altro del suo codice. La scheda della connessione mostra l’errore completo.

Gli errori ripetuti vengono conteggiati, ma non inviati di nuovo. Viene inviato al massimo un gruppo di segnalazioni ogni 10 minuti. Le conserviamo per 30 giorni.

## Frequenza

Le attività in background si fermano quando i limiti del tuo piano IA stanno per esaurirsi, così resta spazio per le tue chat (vedi [Il tuo modello IA](model.md)).

Se le segnalazioni di errore sono attive, la tua Machine ci comunica anche una volta al giorno quante volte è successo: per ogni pausa, l’ora, il limite raggiunto, la durata e il numero di attività in attesa. Non comunica di quali attività si trattava.

## Disattivare le segnalazioni

In **Impostazioni**, **Sicurezza**, disattiva **Invia segnalazioni di errore**. Non verrà registrato né inviato altro e i dati in attesa verranno eliminati. Gli errori continueranno a essere visibili sulla tua Machine, che potrebbe proporti una soluzione.

Vedi [Sicurezza e privacy](security-and-privacy.md).
