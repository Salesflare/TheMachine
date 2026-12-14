---
title: LinkedIn
area: connections
summary: I tuoi messaggi LinkedIn, letti nel browser della tua Machine con la tua sessione. Risposte solo dopo la tua approvazione.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py
site: Connect, More sources, Remove
translated: 4b79ce58bc211945
---
## Cosa legge

I tuoi messaggi LinkedIn. La tua Machine li legge nel suo browser, con la tua sessione, di tanto in tanto durante le ore di veglia. Non segna nulla come letto. Legge anche le conversazioni archiviate e le richieste di messaggi, ma esclude lo spam.

In [Posta in arrivo](inbox.md), **Visualizzato** indica l’ultimo messaggio che LinkedIn segnala come letto. La Machine usa solo le conferme di lettura che LinkedIn fornisce durante la normale sincronizzazione. Se LinkedIn non fornisce una conferma, non compare l’indicatore **Visualizzato**.

## Ruoli e aziende

La tua Machine aggiorna anche i ruoli e le aziende delle tue connessioni LinkedIn già presenti nel tuo Graph, usando la tua lista di Connessioni. Non apre i loro profili né aggiunge nuove persone. Quando cambia il ruolo o l’azienda di una persona, lo segnala nella sua cronologia, per esempio: «Ora Head of Sales presso Acme, prima Sales Lead presso Acme».

Il ruolo viene ricavato dal titolo del profilo, per esempio «Head of Sales presso Acme» o «VP Sales and Strategy», mai da uno slogan. La persona viene identificata tramite il link al suo profilo oppure tramite nome e azienda. Se non c’è un’azienda con cui confrontare i dati, basta che il nome completo sia associato a una sola persona nel tuo Graph. La pagina mostra anche da quanto tempo siete collegati.

La lettura è molto lenta: una pagina alla volta, a distanza di alcuni minuti, qualche decina di pagine al giorno e solo di giorno. Per circa 3.000 connessioni servono più o meno quattro giorni. Se LinkedIn oppone resistenza, la lettura si interrompe fino al giorno successivo.

## Cosa può inviare

Una risposta in [Posta in arrivo](inbox.md) o un messaggio che approvi in un’attività. Per inviare una risposta, premi **Invia**, da Posta in arrivo o da un’attività. Le risposte vengono inviate in ordine dal browser della tua Machine con la tua sessione. Le risposte possono riutilizzare una scheda in background mentre la tua Machine legge i messaggi più vecchi. Se LinkedIn non conferma l’invio, la tua Machine verifica che il messaggio sia stato inviato senza inviarlo di nuovo.

Quando una bozza è indirizzata a un profilo, l’anteprima di invio include un link al nome utente pubblico del destinatario oppure mostra **Profilo LinkedIn** se il nome utente non è noto.

Il messaggio di benvenuto LinkedIn descritto sotto segue una programmazione specifica dopo che ne approvi i testi.

LinkedIn non offre un modo ufficiale per farlo. Leggere e inviare ogni tanto un messaggio che hai approvato difficilmente causerà problemi. L’invio in massa o automatizzato può causare il blocco di un account.

Le reazioni vengono mostrate sul messaggio a cui si riferiscono. Per reagire a un messaggio, usa LinkedIn. Questa connessione non può inviare reazioni.

## Messaggio di benvenuto LinkedIn

Non è ancora disponibile su tutte le Machine. Dà il benvenuto alle persone aggiunte da una tua connessione, come una procedura di registrazione su Zapier: prima una richiesta di collegamento con una nota, poi un messaggio 2 ore dopo che viene accettata e un altro 3 giorni più tardi.

1. Nella scheda LinkedIn in **Connessioni**, premi **Configura**.
2. Scrivi la nota e i due messaggi. Inserisci `first_name` tra parentesi graffe in uno qualsiasi dei tre campi per aggiungere il nome della persona. Il contatore della nota ne stima la lunghezza usando un nome lungo.
3. Imposta il limite giornaliero di inviti. In **Aggiunge persone**, seleziona la chiave che aggiunge le persone. Se non hai una chiave di lettura e modifica, segui le istruzioni per **Aggiungi una chiave** in **Impostazioni**, **App**.
4. Premi **Approva e attiva**.

Da quel momento, la tua Machine invia i messaggi automaticamente durante il tuo orario di lavoro. Salta le persone con cui sei già collegato o a cui hai già inviato un invito e si ferma se una persona ti scrive o se il nome sul suo profilo cambia. Ogni invito e messaggio compare in Attività.

Se modifichi un testo, la procedura si mette in pausa finché non lo approvi di nuovo. Anche la modalità prudente la mette in pausa. Succede lo stesso se LinkedIn disconnette la tua Machine o chiede una verifica di sicurezza: la scheda spiega il motivo. Nella scheda trovi **Metti in pausa** e **Ferma**.

La chiave avvia la procedura per chi usa lo strumento `start_linkedin_welcome`, fornendo `name` e `linkedin_url`.

## Collega LinkedIn

1. Nella dashboard, apri **Connessioni**, poi **Chat** e seleziona LinkedIn.
2. Seleziona **Lavoro** (con la relativa azienda) o **Personale**, poi premi **Collega**.
3. Premi **Accedi a LinkedIn** e accedi dal browser della tua Machine. La connessione si attiva automaticamente dopo l’accesso.

Puoi anche usare la pagina di configurazione della tua Machine ospitata, all’indirizzo app.themachine.computer/setup: vai a **Altre fonti**, apri LinkedIn, accedi quando richiesto e premi **Collega**. Sul tuo computer, `assistant connect linkedin` esegue la stessa operazione dal terminale.

Un secondo account LinkedIn usa un browser dedicato. Se LinkedIn disconnette la tua Machine, consulta [Disconnessione da un sito](signed-out.md).

## Se LinkedIn chiede un codice

La prima volta che la tua Machine accede, spesso LinkedIn invia un codice via email. Inseriscilo nella finestra di accesso, sotto **Codice**, e premi **Accedi**. La pagina resta aperta mentre digiti.

Se LinkedIn torna alla schermata iniziale o non succede nulla per due minuti, aspetta un minuto e premi **Riprova**. Se LinkedIn mostra una verifica robot, completala nel browser della tua Machine.

## Rimuovi LinkedIn

- Nella dashboard: apri **Connessioni**, seleziona LinkedIn, poi **Dettagli** e **Disconnetti**. La tua Machine smette di leggere i messaggi. Quelli già importati restano.
- Se usi una Machine ospitata, puoi anche premere **Rimuovi** accanto a LinkedIn nella pagina di configurazione.

## Disconnetti la Machine da LinkedIn

Su LinkedIn, apri Impostazioni, Accesso e sicurezza, Dove hai effettuato l’accesso, quindi disconnetti la sessione del browser della tua Machine.
