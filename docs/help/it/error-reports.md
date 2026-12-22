---
title: Segnalazioni di errore
area: security
summary: Quando qualcosa non funziona, la tua Machine comunica al team di The Machine quale errore si è verificato e in quale punto del codice. Mai i tuoi messaggi, nomi o indirizzi.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: e0deabf5ef852e6f
---
## Cosa viene inviato

Quando qualcosa nella tua Machine non funziona, la tua Machine invia al nostro team una breve segnalazione anonima sull’errore, così possiamo risolverlo prima che qualcuno lo segnali. L’invio è attivo per impostazione predefinita e richiede [The Machine Network](/network).

## Cosa viene inviato

Solo questi dati, per ogni tipo di errore:

- il tipo di errore, ad esempio `KeyError`, e, per un errore nel servizio di The Machine, il passaggio in cui si è verificato;
- per una sincronizzazione o la pagina dell’app, il messaggio dell’errore senza dettagli specifici: numeri, ID, testo tra virgolette, indirizzi email, link, percorsi dei file, chiavi e qualsiasi parola che potrebbe essere un nome. Gli errori del servizio stesso non inviano alcun messaggio;
- il punto del codice di The Machine in cui si è verificato, mai una cartella del tuo computer;
- la versione dell’app, quante volte si è verificato e quando è successo la prima e l’ultima volta.

Ad esempio: `IndexError.fault_event`, in `machine/faults.py:fault_event:246`, versione `05b17ee6ac79`, 1 volta.

## Cosa non viene mai inviato

Il contenuto dei tuoi messaggi, delle tue attività, bozze o chat. Nomi, indirizzi email, numeri di telefono, link o password. L’account o la persona a cui si riferiva.

## Da dove arrivano gli errori

- attività in background: controlli di nuovi messaggi, preparazione di attività, chat, connessioni e sincronizzazioni;
- la dashboard, nel browser o nell’app, inclusi gli errori che ti ha mostrato;
- richieste della dashboard non riuscite o scadute: quale richiesta, mai cosa conteneva;
- attività non riuscite degli agenti di programmazione: solo lo strumento e il tipo di errore, ad esempio sessione scaduta o limite di utilizzo raggiunto, descritti con parole nostre;
- il breve test della tua IA quando non riesce: l’errore dell’IA, senza dettagli specifici;
- l’aggiornamento notturno sul tuo computer quando non riesce o resta indietro: solo il passaggio o il motivo.

Un controllo che si è fermato perché hai raggiunto il limite di utilizzo del tuo piano IA non è un errore e non viene inviato: aspetta il ripristino del limite. Non viene inviato nemmeno un controllo non riuscito perché la sessione della tua IA è scaduta: **Serve il tuo intervento** ti chiede di accedere di nuovo. Lo stesso vale se il provider rifiuta la tua chiave API o se l’account non ha più crediti: **Serve il tuo intervento** ti indica cosa correggere.

Quando Signal, WhatsApp o Telegram smette di funzionare finché non lo colleghi di nuovo, l’errore viene conteggiato una volta sola, al momento dell’interruzione, non a ogni sincronizzazione. La relativa scheda in **Connessioni** ti chiede di collegarlo di nuovo.

Un connettore che hai aggiunto tu (il tuo file in `connectors/`) invia solo il nome del servizio e l’etichetta dell’errore, ad esempio `notes` e `notes_http: HTTP unauthorized`, così possiamo aiutarti a risolverlo. Non invia nient’altro dal suo codice. La scheda della connessione mostra l’errore completo.

Gli errori ripetuti vengono conteggiati, ma non inviati di nuovo. Viene inviata al massimo una segnalazione ogni 10 minuti. Le conserviamo per 30 giorni.

## Frequenza

Le attività in background vengono sospese quando i limiti del tuo piano IA stanno per esaurirsi, così resta spazio per le tue chat (vedi [Il tuo modello IA](model.md)).

Se le segnalazioni di errore sono attive, la tua Machine ci comunica anche una volta al giorno quanto spesso è successo: per ogni pausa, l’ora, il limite raggiunto, la durata e il numero di attività in attesa. Non ci comunica cosa stavano facendo.

## Disattivare

In **Impostazioni**, **Sicurezza**, disattiva **Invia segnalazioni di errore**. Non verrà registrato né inviato altro e i dati in attesa verranno eliminati. Gli errori continueranno a essere visibili sulla tua Machine, che può proporti una soluzione.

Vedi [Sicurezza e privacy](security-and-privacy.md).
