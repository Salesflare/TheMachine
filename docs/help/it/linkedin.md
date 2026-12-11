---
title: LinkedIn
area: connections
summary: I tuoi messaggi LinkedIn, letti nel browser della tua Machine con il tuo account. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: ada624dcd6942f0d
---
## Cosa legge

I tuoi messaggi LinkedIn. La tua Machine li legge nel proprio browser, con il tuo account, ogni tanto durante le ore di veglia. Non segna nulla come letto. Riceve anche le risposte nelle conversazioni che hai archiviato e le richieste di messaggi; lo spam è escluso.

In [Posta in arrivo](inbox.md), **Visualizzato** indica l’ultimo messaggio che LinkedIn segnala come letto. La Machine usa solo le conferme di lettura che LinkedIn le fornisce durante la normale sincronizzazione. Se LinkedIn non condivide una conferma, l’indicatore **Visualizzato** non compare.

## Ruoli e aziende

La tua Machine aggiorna anche i ruoli e le aziende dei tuoi contatti LinkedIn già presenti nel tuo Graph, usando l’elenco Connessioni. Non apre i loro profili né aggiunge nuove persone. Quando cambia il ruolo o l’azienda di una persona, lo trovi nella sua cronologia, per esempio: «Ora Head of Sales presso Acme, prima Sales Lead presso Acme».

Il ruolo viene ricavato dal titolo del profilo, per esempio «Head of Sales presso Acme» o «VP Sales and Strategy», mai da uno slogan. La persona viene individuata tramite il link al suo profilo oppure con nome e azienda. Se non c’è un’azienda con cui confrontare il dato, basta che una persona nel tuo Graph abbia quel nome completo. La pagina mostra anche da quanto tempo siete in contatto.

La lettura è molto lenta: una pagina alla volta, a distanza di alcuni minuti, alcune decine di pagine al giorno e solo di giorno. Per circa 3.000 contatti servono all’incirca quattro giorni. Se LinkedIn blocca l’attività, la tua Machine si ferma fino al giorno successivo.

## Cosa può inviare

Una risposta da [Posta in arrivo](inbox.md) quando premi **Invia**, oppure un messaggio che approvi per un’attività. Le risposte dalla Posta in arrivo vengono inviate in ordine usando il browser della tua Machine con il tuo account. Per rispondere, la tua Machine può riutilizzare una scheda in background mentre legge i messaggi più vecchi. Se LinkedIn non conferma l’invio, la tua Machine controlla che il messaggio sia stato inviato senza inviarlo di nuovo.

Il messaggio di benvenuto LinkedIn qui sotto segue la propria pianificazione dopo che ne approvi i testi.

LinkedIn non offre un modo ufficiale per farlo. Leggere i messaggi e inviarne occasionalmente uno che hai approvato difficilmente causerà problemi; l’invio massivo o automatizzato può portare al blocco dell’account.

## Messaggio di benvenuto LinkedIn

Non è ancora disponibile su tutte le Machine. Invia un messaggio di benvenuto alle persone aggiunte da un tuo contatto, come una procedura di iscrizione in Zapier: prima una richiesta di collegamento con una nota, poi un messaggio 2 ore dopo che l’hanno accettata e un altro 3 giorni dopo.

1. Nella scheda LinkedIn in **Connessioni**, premi **Configura**.
2. Scrivi la nota e i due messaggi. Inserisci `first_name` tra parentesi graffe in uno dei tre campi per aggiungere il nome della persona. Il contatore della nota ne stima la lunghezza usando un nome lungo.
3. Imposta il limite giornaliero di inviti. In **Aggiunge persone**, scegli la chiave che aggiunge persone. Se non hai una chiave di lettura e modifica, segui **Aggiungi una chiave** in **Impostazioni**, **App**.
4. Premi **Approva e attiva**.

Da quel momento, la tua Machine invia i messaggi in automatico durante il tuo orario di lavoro. Salta le persone con cui sei già in contatto o a cui hai già inviato un invito e si ferma se una persona ti scrive o cambia nome sul profilo. Ogni invito e messaggio compare in Attività.

Se modifichi un testo, l’invio viene messo in pausa finché non lo approvi di nuovo. Anche **Metti in pausa** lo ferma, così come quando LinkedIn disconnette la tua Machine o richiede un controllo di sicurezza. La scheda indica il motivo. Nella scheda trovi **Metti in pausa** e **Ferma**.

La chiave avvia la procedura per una persona con lo strumento `start_linkedin_welcome`, fornendole `name` e `linkedin_url`.

## Collega LinkedIn

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli LinkedIn.
2. Scegli **Lavoro** (con la relativa azienda) o **Personale**, poi premi **Collega**.
3. Premi **Accedi a LinkedIn** e accedi dal browser della tua Machine. La connessione viene stabilita automaticamente dopo l’accesso.

Se usi una Machine ospitata, puoi anche andare alla pagina di configurazione su app.themachine.computer/setup: apri **Altre fonti**, scegli LinkedIn, accedi quando richiesto e premi **Collega**. Sul tuo computer, `assistant connect linkedin` esegue la stessa procedura da terminale.

Un secondo account LinkedIn usa un browser separato. Se LinkedIn disconnette la tua Machine, consulta [Disconnessione da un sito](signed-out.md).

## Se LinkedIn chiede un codice

La prima volta che la tua Machine accede, spesso LinkedIn invia un codice via email. Inseriscilo nella finestra di accesso, sotto **Codice**, poi premi **Accedi**. La pagina resta aperta mentre digiti.

Se LinkedIn torna alla schermata iniziale o non succede nulla per due minuti, aspetta un minuto e premi **Riprova**. Se LinkedIn mostra un controllo antirobot, completalo nel browser della tua Machine.

## Rimuovi LinkedIn

- Nella dashboard: apri **Connessioni**, seleziona LinkedIn, poi **Dettagli** e **Disconnetti**. La tua Machine smette di leggere i messaggi. I dati già importati restano.
- Se usi una Machine ospitata, puoi anche premere **Rimuovi** accanto a LinkedIn nella pagina di configurazione.

## Disconnetti la tua sessione da LinkedIn

In LinkedIn, apri Settings, Sign in and security, Where you're signed in e disconnetti la sessione del browser della tua Machine.
