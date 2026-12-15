---
title: LinkedIn
area: connections
summary: I tuoi messaggi LinkedIn, letti nel browser della tua Machine, con il tuo accesso. Le risposte partono solo dopo la tua approvazione.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 872f6de61a76c8b5
---
## Cosa legge

I tuoi messaggi LinkedIn. Li legge ogni tanto durante le ore diurne nel browser della tua Machine, dove hai effettuato l’accesso. Non segna nulla come letto. Riceve anche le risposte nelle conversazioni che hai archiviato e le richieste di messaggi. Lo spam viene escluso.

In [Posta in arrivo](inbox.md), **Visualizzato** indica l’ultimo messaggio che LinkedIn segnala come letto. La Machine usa solo le conferme che LinkedIn le fornisce durante la normale sincronizzazione. Se LinkedIn non condivide una conferma, l’indicatore **Visualizzato** non compare.

## Ruoli e aziende

Aggiorna anche i ruoli e le aziende delle tue connessioni LinkedIn già presenti nel tuo Graph, usando la tua lista Connessioni. Non apre i loro profili e non aggiunge nuove persone. Quando cambia il ruolo o l’azienda di una persona, la cronologia lo segnala, per esempio: «Ora responsabile vendite da Acme, prima responsabile commerciale da Acme».

Il ruolo viene ricavato dal titolo del profilo, per esempio «Responsabile vendite da Acme» o «Vicepresidente vendite e strategia», mai da uno slogan. Trova le persone tramite il link al profilo oppure il nome e l’azienda. Se non c’è un’azienda con cui confrontarlo, basta che una sola persona nel tuo Graph abbia quel nome completo. Nella pagina della persona vedi anche da quando siete in contatto.

La lettura è molto lenta: una pagina alla volta, a distanza di alcuni minuti, poche decine di pagine al giorno e solo di giorno. Per circa 3.000 connessioni servono quattro giorni. Se LinkedIn oppone resistenza, la Machine si ferma fino al giorno dopo.

## Cosa può inviare

Una risposta in [Posta in arrivo](inbox.md) oppure un messaggio che approvi in un’attività. La risposta parte quando premi **Invia**, sia da Posta in arrivo sia da un’attività, e viene inviata in ordine tramite il browser della tua Machine, dove hai effettuato l’accesso. Le risposte possono riutilizzare una scheda in background mentre la tua Machine legge i messaggi meno recenti. Se LinkedIn non conferma una risposta, la tua Machine ne verifica l’invio senza inviarla di nuovo.

Quando una bozza è indirizzata a un profilo, l’anteprima di invio include un link al nome pubblico del destinatario oppure mostra **Profilo LinkedIn** se il nome non è noto.

Dopo che approvi i testi, il messaggio di benvenuto LinkedIn qui sotto segue il suo programma.

LinkedIn non offre un modo ufficiale per farlo. Leggere e inviare ogni tanto un messaggio che hai approvato difficilmente causerà problemi. Gli invii massivi o automatici, invece, possono portare al blocco dell’account.

Le reazioni compaiono sul messaggio a cui si riferiscono. Per reagire a un messaggio, usa LinkedIn. Questa connessione non può inviare reazioni.

## Messaggio di benvenuto LinkedIn

Non è ancora disponibile su tutte le Machine. Dà il benvenuto alle persone che una tua connessione aggiunge, come una fase di iscrizione in Zapier: prima una richiesta di connessione con una nota, poi un messaggio 2 ore dopo che viene accettata e un altro 3 giorni dopo.

1. Nella scheda LinkedIn in **Connessioni**, apri **Benvenuto LinkedIn** e premi **Configura**.
2. Scrivi la nota e i due messaggi. Inserisci `first_name` tra parentesi graffe in uno dei tre campi per includere il nome della persona. Il contatore della nota ne stima la lunghezza usando un nome lungo.
3. Imposta il limite giornaliero di inviti. In **Aggiunge persone**, scegli la chiave che aggiunge le persone. Se non hai una chiave di lettura e modifica, segui **Aggiungi una chiave** in **Impostazioni**, **App**.
4. Premi **Approva e attiva**.

Da quel momento, invia i messaggi automaticamente durante il tuo orario di lavoro. Salta le persone con cui sei già in contatto o a cui hai già inviato un invito. Si ferma per una persona se ti scrive o se il suo profilo mostra un altro nome. Ogni invito e messaggio compare in Attività.

Se modifichi un testo, la sequenza viene messa in pausa finché non la approvi di nuovo. Anche un problema mette in pausa la sequenza, così come la disconnessione della tua Machine da LinkedIn o una richiesta di controllo di sicurezza. La scheda **Benvenuto LinkedIn** indica che serve il tuo intervento e ne spiega il motivo. Puoi anche **Metti in pausa** o **Ferma** la sequenza.

La chiave avvia la sequenza per una persona usando lo strumento `start_linkedin_welcome` e fornendo `name` e `linkedin_url`.

## Sequenze LinkedIn

Non è ancora disponibile su tutte le Machine. Dove è attiva, il messaggio di benvenuto LinkedIn qui sopra diventa una delle tue sequenze, con i testi, le persone e l’approvazione già impostati. Una sequenza invia automaticamente a ogni persona che aggiungi i passaggi approvati, rispettando i limiti.

Nella scheda LinkedIn in **Connessioni**, apri **Sequenze LinkedIn**. Quando è chiusa, indica quante sequenze sono attive o in pausa e quando è previsto il prossimo invio. Si apre automaticamente quando serve il tuo intervento. Altrimenti, resta nello stato in cui l’hai lasciata.

Premi **Nuova sequenza** e scegli una delle tre opzioni:

- **Invia messaggi alle connessioni esistenti (2 messaggi)**: un messaggio, seguito da un secondo più tardi.
- **Invia una richiesta di connessione o un messaggio, ringrazia quando accettano**: un passaggio **Messaggio o invito** e un messaggio di ringraziamento entro un’ora dall’accettazione.
- **Dai il benvenuto ai nuovi iscritti**: il messaggio di benvenuto LinkedIn.

Ogni passaggio è un invito, una richiesta di connessione con una nota facoltativa oppure un messaggio. Un passaggio **Messaggio o invito** ha un solo testo: viene inviato come messaggio a chi è già una tua connessione e come nota della richiesta a chiunque altro. Per questo il contatore sotto al testo mostra lo spazio disponibile per la nota. La scelta viene fatta al momento dell’invio: chi nel frattempo è entrato in contatto con te riceve il messaggio.

Un passaggio successivo all’accettazione segue naturalmente il passaggio precedente. Per ogni altro passaggio, puoi scegliere se inviarlo a chiunque, solo alle persone con cui sei in contatto o solo a quelle con cui non sei in contatto. Puoi anche scegliere di inviarlo subito, dopo alcuni minuti, ore o giorni dal passaggio precedente oppure dopo l’accettazione. Aggiungi, rimuovi e riordina i passaggi.

Inserisci `first_name`, `name`, `company` o `personal_line` tra parentesi graffe per compilare i campi. Le persone per cui non è noto un valore vengono saltate e il motivo compare nella lista.

Premi **Approva e attiva**. La sequenza viene prima salvata. Se qualcosa impedisce di attivarla, la finestra indica cosa correggere e in quale campo. I testi restano salvati. I segnaposto devono avere le parentesi graffe: `first_name` senza parentesi verrebbe inviato come parola, quindi non è accettato. Se chiudi la finestra con modifiche non salvate, ti viene chiesto se vuoi procedere.

Se modifichi un testo o un passaggio, la sequenza viene messa in pausa finché non la approvi di nuovo.

Non puoi impostare un limite superiore a quello del tuo account. Per aumentarlo, usa **Limiti** nella scheda LinkedIn.

In **Persone**, premi **Aggiungi persone** e incolla i link ai profili LinkedIn, uno per riga, oppure **Carica un CSV** con un link, un nome e un’azienda per riga. Puoi aggiungere fino a 500 persone alla volta. La lista mostra il passaggio e lo stato di ogni persona. **Ferma** interrompe la sequenza per una persona, mentre **Rimuovi** la elimina.

La lista indica quando un passaggio è stato saltato perché la condizione non era soddisfatta, per esempio «Passaggio 1 saltato: non è una tua connessione». Non è stato inviato nulla per quel passaggio. Se a una persona manca una frase personalizzata richiesta dai testi, compare subito **Nessun testo personalizzato: aggiungine uno per inviare**.

La sequenza per una persona si interrompe se ti scrive, se ha già ricevuto un invito, se il profilo non viene trovato, se il profilo mostra un altro nome oppure se premi **Ferma**.

Una forma abbreviata del nome conta come lo stesso nome, per esempio Alex per Alexander o Bob per Robert. Nei messaggi viene usato il nome con cui hai aggiunto la persona. Se la sequenza si è interrotta perché il profilo mostra un altro nome, aggiungi di nuovo la persona usando il nome indicato nel profilo. La sequenza riprende dal punto in cui si era fermata e i messaggi già inviati non vengono reinviati.

### Una frase personalizzata

Inserisci `personal_line` tra parentesi graffe in una nota di invito o in un messaggio per scrivere una frase diversa per ogni persona. Sotto la nota, la finestra mostra quanti caratteri restano disponibili.

La frase viene scritta da chi aggiunge la persona: da te, in un CSV con l’intestazione `link,name,company,personal_line`, oppure tramite una chiave, per ogni persona. Approvi una sola volta i testi che la circondano. La frase viene inviata così com’è, senza un’approvazione separata.

In **Persone** puoi vedere i messaggi di ogni persona come verranno inviati, con la sua frase in grassetto: prima chi ne ha bisogno, poi chi viene dopo. Più in basso, premi **Mostra i messaggi**. **Modifica testo** permette di cambiarlo fino all’invio, senza interrompere la sequenza. **Ferma** interrompe la sequenza per quella persona. Se manca una frase, la persona viene saltata. Premi **Scrivi una frase** per riprendere la sequenza. In Attività puoi vedere cosa è stato inviato.

La frase deve essere una sola riga di testo semplice, di massimo 300 caratteri, senza segnaposto o link. In una nota di invito deve rispettare il limite di 200 caratteri di LinkedIn, insieme al resto del testo. Questo viene verificato quando aggiungi la frase.

### Limiti e orari di invio

I **Limiti** nella lista Sequenze valgono per tutto il tuo account LinkedIn, in tutte le sequenze. Anche le risposte da Posta in arrivo vengono conteggiate:

- Richieste di connessione: 20 al giorno, 5 all’ora
- Messaggi: 50 al giorno, 10 all’ora

Ogni sequenza ha anche un limite giornaliero e orario per le nuove persone, che non può superare quello dell’account.

La sequenza invia i messaggi durante il suo orario di invio, che corrisponde al tuo orario di lavoro a meno che tu non ne scelga un altro. Gli invii vengono distribuiti in modo uniforme, così non partono tutti insieme. Anche un passaggio impostato per partire subito aspetta l’orario di invio: fuori da quell’orario, per una persona compare «Invio alle 09:00». Se viene superato un limite, compare «In attesa del limite orario» oppure «In attesa del limite di domani». Non viene perso nulla. Ogni sequenza mostra il prossimo invio previsto.

### Aggiungere persone con la tua chiave API

Zapier, Make o uno script creato da te possono aggiungere persone con una chiave di lettura e modifica. Nella sequenza, in **Chi può aggiungere persone**, premi **Nuova chiave**. Viene creata e selezionata una chiave di lettura e modifica, valida per un anno e con il nome della sequenza. Copia subito la chiave: viene mostrata una sola volta. Salva oppure, se la sequenza è attiva, approvala di nuovo. Anche le chiavi create in **Impostazioni**, **App** compaiono nella stessa lista. Poi invia una richiesta per ogni persona:

- `POST` all’indirizzo `/mcp` della tua Machine, con l’intestazione `Authorization: Bearer` e la tua chiave, e `Content-Type: application/json`.
- Il corpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` e `personal_line` sono facoltativi. Ometti `personal_line` se i testi non lo usano. Se invece lo usano, le persone senza quel valore vengono saltate e la risposta lo segnala.
- Aggiungere una persona due volte non cambia nulla, nemmeno la sua frase.
- Una chiave può aggiungere fino a 500 persone al giorno. Le persone già presenti nella sequenza non vengono conteggiate. Superato il limite, la risposta indica quando sarà possibile riprovare.

`list_linkedin_sequences` restituisce i nomi delle tue sequenze e `needs_personal_line` restituisce il nome di una sequenza se i suoi testi lo usano. Un’IA collegata in Ask può usare gli stessi due strumenti. Anche le IA collegate con accesso di lettura e modifica, come ChatGPT o Claude, compaiono in **Chi può aggiungere persone**. Se le selezioni, possono aggiungere persone allo stesso modo.

## Collegare LinkedIn

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli LinkedIn.
2. Scegli **Lavoro** (con la relativa azienda) oppure **Personale**, poi premi **Collega**.
3. Premi **Accedi a LinkedIn** e accedi nel browser della tua Machine. La connessione viene stabilita automaticamente.

Se usi una Machine ospitata, puoi anche andare alla pagina di configurazione all’indirizzo app.themachine.computer/setup: apri **Altre fonti**, seleziona LinkedIn, accedi quando richiesto e premi **Collega**. Sul tuo computer, `assistant connect linkedin` fa la stessa cosa dal terminale.

Un secondo account LinkedIn usa un browser dedicato. Se LinkedIn disconnette la tua Machine, consulta [Disconnessione da un sito](signed-out.md).

## Se LinkedIn chiede un codice

La prima volta che la tua Machine accede a LinkedIn, spesso LinkedIn invia un codice via email. Inseriscilo nella finestra di accesso sotto **Codice** e premi **Accedi**. La pagina resta aperta mentre inserisci il codice.

Se LinkedIn torna alla pagina iniziale o non succede nulla per due minuti, aspetta un minuto e premi **Riprova**. Se LinkedIn mostra un controllo per verificare che non sei un robot, completalo nel browser della tua Machine.

## Rimuovere LinkedIn

- Nella dashboard: apri **Connessioni**, seleziona LinkedIn, poi **Dettagli** e **Disconnetti**. La lettura si interrompe. I dati già importati restano.
- Se usi una Machine ospitata, puoi anche premere **Rimuovi** accanto a LinkedIn nella pagina di configurazione.

## Disconnettere la sessione da LinkedIn

In LinkedIn, apri Impostazioni, Accesso e sicurezza, Dove hai effettuato l’accesso, poi disconnetti la sessione del browser della tua Machine.
