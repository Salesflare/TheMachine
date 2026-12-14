---
title: LinkedIn
area: connections
summary: I tuoi messaggi LinkedIn, letti nel browser della tua Machine con la tua sessione. Le risposte partono solo dopo la tua approvazione.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: da88eff9942fa35b
---
## Cosa legge

Legge i tuoi messaggi LinkedIn nel browser della tua Machine, con la tua sessione, di tanto in tanto durante le ore di veglia. Non contrassegna nulla come letto. Legge anche le conversazioni archiviate e le richieste di messaggi; lo spam resta escluso.

Nella [Posta in arrivo](inbox.md), **Visualizzato** indica l’ultimo messaggio che LinkedIn segnala come letto. La Machine usa solo le conferme che LinkedIn le fornisce durante la normale sincronizzazione. Se LinkedIn non fornisce una conferma, l’indicatore **Visualizzato** non appare.

## Ruoli e aziende

Aggiorna anche i ruoli e le aziende dei tuoi contatti LinkedIn già presenti nel tuo Graph, usando la tua lista di Connessioni. Non apre i loro profili e non aggiunge nuove persone. Quando cambia il ruolo o l’azienda di una persona, la timeline lo segnala, per esempio: "Ora Head of Sales presso Acme, prima Sales Lead presso Acme".

Il ruolo viene ricavato dal titolo del profilo, per esempio "Head of Sales presso Acme" o "VP Sales and Strategy", mai da uno slogan. La persona viene individuata tramite il link al profilo oppure tramite nome e azienda. Se non c’è un’azienda da confrontare, basta un nome completo presente per una sola persona nel tuo Graph. La pagina mostra anche da quando siete in contatto.

La lettura è molto lenta: una pagina alla volta, a distanza di alcuni minuti, poche decine di pagine al giorno, solo durante il giorno. Per circa 3.000 contatti servono all’incirca quattro giorni. Se LinkedIn blocca la lettura, si ferma fino al giorno successivo.

## Cosa può inviare

Una risposta nella [Posta in arrivo](inbox.md) oppure un messaggio che approvi in un’attività. La risposta parte quando premi **Invia**, sia dalla Posta in arrivo sia da un’attività. Le risposte vengono inviate in ordine usando il browser della tua Machine con la tua sessione. Mentre la tua Machine legge i messaggi meno recenti, le risposte possono riutilizzare una scheda in background. Se LinkedIn non conferma una risposta, la tua Machine ne verifica l’invio senza inviarla di nuovo.

Quando una bozza è indirizzata a un profilo, l’anteprima di invio include un link al nome utente pubblico del destinatario oppure mostra **Profilo LinkedIn** se il nome utente non è noto.

Il messaggio di benvenuto di LinkedIn qui sotto segue una programmazione specifica dopo che ne hai approvato i testi.

LinkedIn non offre un modo ufficiale per farlo. La lettura e l’invio occasionale di un messaggio approvato difficilmente causano problemi; l’invio massivo o automatizzato può portare al blocco dell’account.

Le reazioni vengono mostrate sul messaggio a cui si riferiscono. Per reagire a un messaggio, usa LinkedIn. Questa connessione non può inviare reazioni.

## Messaggio di benvenuto LinkedIn

Non è ancora disponibile su tutte le Machine. Invita le persone aggiunte da un tuo contatto, come un passaggio di registrazione in Zapier: prima invia una richiesta di collegamento con una nota, poi un messaggio 2 ore dopo che la richiesta viene accettata e un altro 3 giorni dopo.

1. Nella scheda LinkedIn in **Connessioni**, premi **Configura**.
2. Scrivi la nota e i due messaggi. Inserisci `first_name` tra parentesi graffe in uno qualsiasi dei tre campi per aggiungere il nome della persona. Il contatore della nota ne stima la lunghezza usando un nome lungo.
3. Imposta il limite giornaliero di inviti. In **Aggiunge persone**, seleziona la chiave che aggiunge persone. Se non hai una chiave di lettura e modifica, segui **Aggiungi una chiave** in **Impostazioni**, **App**.
4. Premi **Approva e attiva**.

Da quel momento, invia questi messaggi in automatico durante il tuo orario di lavoro. Salta le persone con cui sei già in contatto o a cui hai già inviato un invito, e si ferma se una persona ti scrive o se il suo profilo mostra un altro nome. Ogni invito e messaggio compare in Attività.

Se modifichi un testo, la sequenza viene messa in pausa finché non la approvi di nuovo. Anche la modalità prudente la mette in pausa, così come quando LinkedIn disconnette la tua Machine o richiede un controllo di sicurezza: la scheda spiega il motivo. Nella scheda trovi **Metti in pausa** e **Ferma**.

La chiave avvia la sequenza per chi dispone dello strumento `start_linkedin_welcome`, fornendo `name` e `linkedin_url`.

## Sequenze LinkedIn

Non è ancora disponibile su tutte le Machine. Dove è attiva, il messaggio di benvenuto LinkedIn qui sopra diventa una delle tue sequenze, con gli stessi testi, le stesse persone e la stessa approvazione. Una sequenza invia automaticamente a ogni persona che aggiungi i passaggi che hai approvato, rispettando i suoi limiti.

Nella scheda LinkedIn in **Connessioni**, sotto **Sequenze LinkedIn**, premi **Nuova sequenza**. Scegli uno dei tre modelli:

- **Invia messaggi ai contatti esistenti (2 messaggi)**: invia un messaggio e poi un secondo più tardi.
- **Invia un messaggio o una richiesta di collegamento, poi ringrazia dopo l’accettazione**: invia un messaggio se siete già in contatto; altrimenti invia una richiesta di collegamento con una nota e un ringraziamento entro un’ora dall’accettazione.
- **Dai il benvenuto ai nuovi iscritti**: usa il messaggio di benvenuto LinkedIn.

Ogni passaggio può essere un invito, una richiesta di collegamento con una nota facoltativa oppure un messaggio. Può essere inviato a chiunque, solo a chi è già in contatto o solo a chi non è ancora in contatto. Può partire subito, dopo alcuni minuti, ore o giorni dal passaggio precedente oppure dopo l’accettazione. Puoi aggiungere, rimuovere e riordinare i passaggi. Inserisci `first_name`, `name` o `company` tra parentesi graffe per compilare i campi. Se non si conosce il valore di uno di questi campi per una persona, la persona viene saltata e il motivo compare nell’elenco.

Premi **Approva e attiva**. Se modifichi un testo o un passaggio, la sequenza viene messa in pausa finché non la approvi di nuovo.

In **Persone**, premi **Aggiungi persone** e incolla i link ai profili LinkedIn, uno per riga, oppure **Carica un CSV** con un link, un nome e un’azienda per riga. L’elenco mostra il passaggio e lo stato di ogni persona. **Ferma** interrompe la sequenza di una persona; **Rimuovi** la toglie dall’elenco.

La sequenza di una persona si interrompe se ti scrive, se ha già ricevuto un invito, se il profilo non viene trovato o se premi **Ferma**.

### Limiti e orari di invio

I **Limiti** nell’elenco Sequenze valgono per tutto il tuo account LinkedIn, in tutte le sequenze. Anche le risposte dalla Posta in arrivo vengono conteggiate:

- Richieste di collegamento: 20 al giorno, 5 all’ora
- Messaggi: 50 al giorno, 10 all’ora

Ogni sequenza ha anche un limite giornaliero e orario per le nuove persone, che non può superare i limiti dell’account.

Una sequenza invia i messaggi negli orari di invio, durante il tuo orario di lavoro a meno che tu non ne scelga un altro, distribuendoli in modo uniforme per evitare invii ravvicinati. Anche un passaggio impostato per partire subito aspetta l’orario di invio: fuori da quell’orario, per una persona compare "Invio alle 09:00". Se viene superato un limite, compare "In attesa del limite orario" oppure "In attesa del limite di domani". Non viene saltato nulla. Ogni sequenza mostra il prossimo invio programmato.

### Aggiungere persone con la tua chiave API

Zapier, Make o uno script personalizzato possono aggiungere persone usando una chiave di lettura e modifica. Creane una in **Impostazioni**, **App**, selezionala in **Aggiungi persone con la tua chiave API** nella sequenza e approva di nuovo. Poi invia una richiesta per ogni persona:

- `POST` all’indirizzo `/mcp` della tua Machine, con l’intestazione `Authorization: Bearer` e la tua chiave, e `Content-Type: application/json`.
- Il corpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company"}}}`
- `name` e `company` sono facoltativi. Aggiungere due volte la stessa persona non cambia nulla.

`list_linkedin_sequences` restituisce i nomi delle tue sequenze. Anche un’IA connessa in Ask può usare gli stessi due strumenti.

## Collegare LinkedIn

1. Nella dashboard, apri **Connessioni**, poi **Chat**, e seleziona LinkedIn.
2. Seleziona **Lavoro** (con la relativa azienda) o **Personale**, poi premi **Collega**.
3. Premi **Accedi a LinkedIn** e accedi dal browser della tua Machine. La connessione viene stabilita automaticamente.

Se usi una Machine ospitata, puoi anche visitare la pagina di configurazione app.themachine.computer/setup: vai su **Altre fonti**, apri LinkedIn e accedi quando richiesto, poi premi **Collega**. Sul tuo computer, `assistant connect linkedin` esegue la stessa operazione da terminale.

Un secondo account LinkedIn usa un browser separato. Se LinkedIn disconnette la tua Machine, consulta [Disconnessione da un sito](signed-out.md).

## Se LinkedIn chiede un codice

La prima volta che la tua Machine accede, spesso LinkedIn invia un codice via email. Inseriscilo nella finestra di accesso, sotto **Codice**, poi premi **Accedi**. La pagina resta aperta mentre inserisci il codice.

Se LinkedIn torna alla schermata iniziale o non succede nulla per due minuti, aspetta un minuto e premi **Riprova**. Se LinkedIn mostra un controllo antirobot, completalo nel browser della tua Machine.

## Rimuovere LinkedIn

- Nella dashboard: apri **Connessioni**, seleziona LinkedIn, premi **Dettagli** e poi **Disconnetti**. La lettura si interrompe. I dati già importati restano.
- Se usi una Machine ospitata, puoi anche premere **Rimuovi** accanto a LinkedIn nella pagina di configurazione.

## Disconnettere la sessione da LinkedIn

In LinkedIn, apri Impostazioni, Accesso e sicurezza, Dove hai effettuato l’accesso, quindi disconnetti la sessione del browser della tua Machine.
