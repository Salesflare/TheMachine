---
title: LinkedIn
area: connections
summary: Leggi i tuoi messaggi LinkedIn nel browser della tua Machine, con la sessione già attiva. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 13113164f80d026a
---
## Cosa legge

I tuoi messaggi LinkedIn. La tua Machine li legge nel proprio browser, con la sessione aperta a tuo nome, di tanto in tanto durante le ore di veglia. Non segna nulla come letto. Riceve anche le risposte nelle conversazioni che hai archiviato e le richieste di messaggi; lo spam è escluso.

Nella [Posta in arrivo](inbox.md), **Visualizzato** indica l’ultimo messaggio che LinkedIn segnala come letto. La Machine usa solo le conferme di lettura che LinkedIn le fornisce durante la normale sincronizzazione. Se LinkedIn non condivide una conferma, non compare l’indicatore **Visualizzato**.

## Ruoli e aziende

La tua Machine tiene aggiornati anche i ruoli e le aziende delle tue connessioni LinkedIn già presenti nel tuo Graph, usando la lista Connessioni. Non apre i loro profili né aggiunge nuove persone. Quando cambia il ruolo o l’azienda di una persona, la sua cronologia lo segnala, per esempio: «Ora responsabile vendite di Acme, prima responsabile vendite di Acme».

Il ruolo viene ricavato dal titolo del profilo, per esempio «Responsabile vendite di Acme» o «Vicepresidente vendite e strategia», mai da uno slogan. La persona viene identificata tramite il link al suo profilo oppure con il nome e l’azienda. Se non c’è un’azienda con cui confrontare i dati, basta che una sola persona nel tuo Graph abbia quel nome completo. La sua pagina mostra anche da quando siete in contatto.

La lettura è molto lenta: una pagina alla volta, a distanza di alcuni minuti, poche decine di pagine al giorno e solo di giorno. Per circa 3.000 connessioni servono più o meno quattro giorni. Se LinkedIn oppone resistenza, la lettura si interrompe fino al giorno successivo.

## Cosa può inviare

Una risposta nella [Posta in arrivo](inbox.md) quando premi **Invia**, oppure un messaggio che approvi in un’attività. Le risposte dalla Posta in arrivo vengono inviate in ordine usando il browser della tua Machine con la sessione attiva. Le risposte possono riutilizzare una scheda in background mentre la tua Machine legge i messaggi meno recenti. Se LinkedIn non conferma l’invio, la tua Machine verifica che il messaggio sia stato inviato senza inviarlo di nuovo.

Quando una bozza è indirizzata a un profilo, l’anteprima dell’invio contiene un link al nome utente pubblico del destinatario oppure mostra **Profilo LinkedIn** se il nome utente non è noto.

La sequenza di benvenuto su LinkedIn descritta qui sotto segue una propria programmazione, dopo che ne approvi i testi.

LinkedIn non offre un modo ufficiale per farlo. Leggere i messaggi e inviarne occasionalmente uno che hai approvato difficilmente causerà problemi. Gli invii di massa o automatizzati possono invece portare al blocco dell’account.

Le reazioni vengono mostrate sul messaggio a cui si riferiscono. Per reagire a un messaggio, usa LinkedIn. Questa connessione non può inviare reazioni.

## Messaggio di benvenuto su LinkedIn

Non è ancora disponibile su tutte le Machine. Dà il benvenuto alle persone aggiunte da una tua connessione, come una procedura di iscrizione su Zapier: prima una richiesta di connessione con una nota, poi un messaggio 2 ore dopo l’accettazione e un altro 3 giorni dopo.

1. Nella scheda LinkedIn in **Connessioni**, premi **Configura**.
2. Scrivi la nota e i due messaggi. Inserisci `first_name` tra parentesi graffe in una qualsiasi delle tre caselle per aggiungere il nome della persona. Il contatore della nota ne stima la lunghezza considerando un nome lungo.
3. Imposta il limite giornaliero di inviti. In **Aggiunge persone**, seleziona la chiave che aggiunge persone. Se non hai una chiave di lettura e modifica, segui **Aggiungi una chiave** in **Impostazioni**, **App**.
4. Premi **Approva e attiva**.

Da quel momento, i messaggi vengono inviati automaticamente durante il tuo orario di lavoro. La tua Machine salta le persone con cui sei già in contatto o a cui hai già inviato un invito. Interrompe l’invio a una persona se ti scrive o se nel suo profilo compare un altro nome. Ogni invito e messaggio appare in Attività.

Se modifichi un testo, l’invio viene messo in pausa finché non lo approvi di nuovo. Anche la modalità prudente lo mette in pausa, così come la disconnessione della tua Machine da LinkedIn o una richiesta di verifica di sicurezza. La scheda indica il motivo. Nella scheda trovi **Metti in pausa** e **Ferma**.

La chiave avvia la procedura per una persona usando lo strumento `start_linkedin_welcome`, fornendo `name` e `linkedin_url`.

## Connetti LinkedIn

1. Nella dashboard, apri **Connessioni**, poi **Chat** e seleziona LinkedIn.
2. Scegli **Lavoro** (con la relativa azienda) o **Personale**, poi premi **Collega**.
3. Premi **Accedi a LinkedIn** e accedi nel browser della tua Machine. La connessione viene stabilita automaticamente dopo l’accesso.

Anche su una Machine ospitata puoi usare la pagina di configurazione all’indirizzo app.themachine.computer/setup: vai su **Altre fonti**, apri LinkedIn, accedi quando richiesto e premi **Collega**. Sul tuo computer, `assistant connect linkedin` esegue la stessa operazione da terminale.

Se aggiungi un secondo account LinkedIn, avrà un browser dedicato. Se LinkedIn disconnette la tua Machine, consulta [Disconnessione da un sito](signed-out.md).

## Se LinkedIn chiede un codice

La prima volta che la tua Machine accede, spesso LinkedIn invia un codice via email. Inseriscilo nella finestra di accesso, sotto **Codice**, poi premi **Accedi**. La pagina resta aperta mentre digiti.

Se LinkedIn torna all’inizio o non succede nulla per due minuti, aspetta un minuto e premi **Riprova**. Se LinkedIn mostra una verifica antirobot, completala nel browser della tua Machine.

## Rimuovi LinkedIn

- Nella dashboard: apri **Connessioni**, seleziona LinkedIn, poi **Dettagli** e **Disconnetti**. La lettura si interrompe. I dati già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a LinkedIn nella pagina di configurazione.

## Disconnetti la tua Machine da LinkedIn

In LinkedIn, apri Impostazioni, Accesso e sicurezza, Dove hai effettuato l’accesso e disconnetti la sessione del browser della tua Machine.
