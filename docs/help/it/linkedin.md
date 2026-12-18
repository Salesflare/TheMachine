---
title: LinkedIn
area: connections
summary: I tuoi messaggi LinkedIn vengono letti nel browser della tua Machine, con la tua sessione attiva. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: dcd941fe557c4f75
---
## Cosa legge

I tuoi messaggi LinkedIn. La tua Machine li legge ogni tanto, durante le ore di veglia, nel proprio browser con la tua sessione attiva. Non segna nulla come letto. Legge anche le conversazioni archiviate e le richieste di messaggi, ma non lo spam.

I file, le foto, le GIF, i video e i messaggi vocali compaiono sotto il messaggio in [Posta in arrivo](inbox.md) e nelle attività. Tocca un allegato per aprire la conversazione su LinkedIn. Le revisioni e le IA collegate possono vedere gli allegati. La tua Machine non li scarica.

Quando LinkedIn fornisce il nome e le dimensioni dei file, li mostra. I post condivisi, i profili e i messaggi inoltrati sono contrassegnati con il titolo, se LinkedIn lo include.

Se la tua Machine riceve prima un messaggio LinkedIn tramite le [Notifiche Android](android.md), può controllare LinkedIn più spesso durante le ore di veglia. Fa al massimo un controllo aggiuntivo ogni cinque minuti per connessione. Se il browser è occupato, riprova poco dopo. Il messaggio completo sostituisce l’anteprima in [Posta in arrivo](inbox.md).

In [Posta in arrivo](inbox.md), **Visualizzato** indica l’ultimo messaggio che LinkedIn segnala come letto. La Machine usa solo le conferme di lettura che LinkedIn fornisce durante la normale sincronizzazione. Se LinkedIn non fornisce una conferma, non compare l’indicatore **Visualizzato**.

## Titoli e aziende

La tua Machine aggiorna anche i titoli e le aziende delle tue connessioni LinkedIn già presenti nel tuo Graph, usando l’elenco Connessioni. Non apre i loro profili e non aggiunge nuove persone. Quando cambia il titolo o l’azienda di una persona, la cronologia lo segnala, ad esempio: «Ora Head of Sales presso Acme, prima Sales Lead presso Acme».

Il titolo proviene dalla descrizione del profilo, ad esempio «Head of Sales presso Acme» o «VP Sales and Strategy», mai da uno slogan. La tua Machine trova le persone tramite il link al profilo o il nome e l’azienda. Se non c’è un’azienda con cui fare un confronto, basta che il nome completo appartenga a una sola persona nel tuo Graph. La pagina mostra anche da quando siete connessi.

La lettura è molto lenta: una pagina alla volta, a distanza di qualche minuto, qualche decina di pagine al giorno e solo di giorno. Per circa 3.000 connessioni servono quattro giorni. Se LinkedIn la blocca, la tua Machine si ferma fino al giorno successivo.

## Cosa può inviare

Una risposta in [Posta in arrivo](inbox.md) oppure un messaggio che approvi da un’attività. La risposta parte quando premi **Invia**, sia da Posta in arrivo sia da un’attività, e i messaggi vengono inviati in ordine dal browser della tua Machine con la tua sessione attiva. Le risposte possono riutilizzare una scheda in background mentre la tua Machine legge i messaggi meno recenti. Se LinkedIn non conferma l’invio, la tua Machine controlla che il messaggio sia stato inviato senza inviarlo di nuovo.

Quando una bozza è indirizzata a un profilo, l’anteprima di invio include un link al nome utente pubblico del destinatario oppure mostra **Profilo LinkedIn** se il nome utente non è noto.

Il benvenuto LinkedIn qui sotto segue il proprio programma dopo che ne approvi i testi.

LinkedIn non offre un modo ufficiale per farlo. Leggere e inviare occasionalmente un messaggio che hai approvato difficilmente causa problemi. L’invio massivo o automatizzato può bloccare un account.

Le reazioni compaiono sul messaggio a cui si riferiscono. Passa il puntatore su un messaggio o tienilo premuto per reagire dal tuo account LinkedIn collegato. Scegli di nuovo la stessa emoji per rimuoverla.

## Benvenuto LinkedIn

La preimpostazione **Dai il benvenuto ai nuovi iscritti** in **Sequenze LinkedIn** dà il benvenuto alle persone aggiunte da una tua connessione, come una fase di iscrizione in Zapier: prima una richiesta di connessione con una nota, poi un messaggio 2 ore dopo che l’hanno accettata e un altro 3 giorni dopo.

Per configurarla, usa **Dai il benvenuto ai nuovi iscritti** in **Sequenze LinkedIn**. Se le sequenze sono disattivate, configura il benvenuto autonomo:

1. Nella scheda LinkedIn in **Connessioni**, apri **Benvenuto LinkedIn** e premi **Configura**.
2. Scrivi la nota e i due messaggi. Inserisci `first_name` tra parentesi graffe in una qualsiasi delle tre caselle per aggiungere il nome della persona. Il contatore della nota ne stima la lunghezza usando un nome lungo.
3. Imposta il limite giornaliero di inviti. In **Aggiunge persone**, scegli la chiave che aggiunge le persone. Se non hai una chiave Read & edit, segui le istruzioni in **Aggiungi una chiave** in **Impostazioni**, **App**.
4. Premi **Approva e attiva**.

Da quel momento, i messaggi vengono inviati automaticamente durante il tuo orario di lavoro. La tua Machine esclude le persone a cui sei già connesso o che hai già invitato. Si ferma per una persona se ti scrive o se il suo profilo ha un altro nome. Ogni invito e messaggio compare in Attività.

Se modifichi un testo, l’invio viene messo in pausa finché non lo approvi di nuovo. Anche una pausa cautelativa lo interrompe, così come la disconnessione della tua Machine da LinkedIn o una richiesta di controllo di sicurezza. In tal caso, **Benvenuto LinkedIn** sulla scheda indica che serve il tuo intervento e perché. Puoi anche usare **Metti in pausa** e **Ferma**.

La chiave avvia la sequenza per qualcuno usando lo strumento `start_linkedin_welcome` e fornendo `name` e `linkedin_url`.

## Sequenze LinkedIn

Le sequenze LinkedIn sono disponibili quando colleghi LinkedIn. Ogni nuova sequenza resta disattivata finché non la approvi. Se hai già configurato il benvenuto, mantiene i suoi testi, le persone e l’approvazione.

Nella scheda LinkedIn in **Connessioni**, apri **Sequenze LinkedIn**. Quando è chiusa, mostra quante sequenze sono attive o in pausa e quando è previsto il prossimo invio. Si apre automaticamente quando una sequenza richiede il tuo intervento; altrimenti resta come l’hai lasciata.

Se il browser della tua Machine è occupato o si sta riavviando, la sequenza aspetta e riprova automaticamente. Si mette in pausa solo quando devi intervenire. Aprila con **Modifica** per vedere il motivo e premi **Riprendi** una volta risolto.

Premi **Nuova sequenza** e scegli una delle tre opzioni:

- **Invia messaggi alle connessioni esistenti (2 messaggi)**: un messaggio, seguito da un secondo più tardi.
- **Invia una richiesta di connessione o un messaggio, ringrazia quando accettano**: una fase **Messaggio o invito**, seguita da un ringraziamento entro un’ora dall’accettazione.
- **Dai il benvenuto ai nuovi iscritti**: il benvenuto LinkedIn.

Ogni fase consiste in un invito, una richiesta di connessione con una nota facoltativa oppure un messaggio. La fase **Messaggio o invito** ha un solo testo: viene inviato come messaggio a una persona a cui sei connesso e come nota della richiesta di connessione a chiunque altro. Per questo, il contatore sotto il testo indica lo spazio disponibile per la nota. La scelta viene fatta al momento dell’invio: se qualcuno si è connesso con te mentre era in attesa, riceve il messaggio.

Una fase successiva all’accettazione segue naturalmente quella precedente. Ogni altra fase può essere inviata a chiunque, solo alle persone con cui sei connesso o solo a quelle con cui non sei connesso. Può partire subito, dopo alcuni minuti, ore o giorni dalla fase precedente, oppure dopo l’accettazione. Puoi aggiungere, rimuovere e riordinare le fasi.

Inserisci `first_name`, `name`, `company` o `personal_line` tra parentesi graffe per sostituirli con i dati corrispondenti. Se un dato non è noto, la persona viene esclusa e il motivo compare nell’elenco.

Premi **Approva e attiva**. La sequenza viene salvata per prima cosa. Se qualcosa ne impedisce l’attivazione, la finestra indica cosa correggere e in quale campo. I testi restano salvati. I segnaposto devono essere racchiusi tra parentesi graffe: `first_name` senza parentesi verrebbe inviato come testo, quindi non è accettato. Se chiudi la finestra con modifiche non salvate, ti verrà chiesto cosa vuoi fare.

Se modifichi un testo o una fase, la sequenza viene messa in pausa finché non la approvi di nuovo.

Se un limite supera quello del tuo account, non viene accettato. Prima aumentalo con **Limiti** nella scheda LinkedIn.

In **Persone**, premi **Aggiungi persone** e incolla i link ai profili LinkedIn, uno per riga, oppure **Carica un CSV** con un link, un nome e un’azienda per riga. Puoi aggiungere fino a 500 persone alla volta. L’elenco mostra la fase e lo stato di ogni persona. **Ferma** interrompe la sequenza per una persona; **Rimuovi** la elimina.

L’elenco indica quando una fase viene ignorata perché la condizione non è soddisfatta, ad esempio «Fase 1 ignorata: non connesso». In quel caso non viene inviato nulla. Se una persona viene aggiunta senza il testo personalizzato richiesto, compare subito **Nessun testo personalizzato: aggiungine uno per inviare**.

La sequenza si interrompe per una persona se ti scrive, se è già stata invitata, se il profilo non viene trovato, se il profilo ha un altro nome o se premi **Ferma**.

Una forma abbreviata del nome conta come lo stesso nome, ad esempio Alex per Alexander o Bob per Robert. I messaggi usano il nome con cui la persona è stata aggiunta. Se la sequenza si è fermata perché il profilo ha un altro nome, aggiungi di nuovo la persona usando il nome presente nel profilo. La sequenza riprende da dove si era interrotta e non invia di nuovo i messaggi già spediti.

### Una frase personalizzata

Inserisci `personal_line` tra parentesi graffe in una nota di invito o in un messaggio per scrivere un testo diverso per ogni persona. Sotto la nota, la finestra mostra quanti caratteri restano disponibili.

La frase viene scritta da chi aggiunge la persona: tu, in un CSV con l’intestazione `link,name,company,personal_line`, oppure una chiave, insieme a ogni persona. Devi approvare una sola volta i testi che la circondano. La frase viene inviata così com’è, senza un’approvazione separata.

In **Persone** puoi vedere i messaggi di ogni persona come verranno inviati, con la frase in grassetto: prima quelli per cui serve una frase, poi chi segue. Più in basso, premi **Mostra i messaggi**. **Modifica testo** ti permette di cambiare la frase prima dell’invio, senza interrompere la sequenza. **Ferma** interrompe la sequenza per quella persona. Se manca una frase, la persona viene esclusa. Premi **Scrivi una frase** per farla proseguire. Attività mostra i messaggi inviati.

La frase deve essere una sola riga di testo semplice, lunga al massimo 300 caratteri, senza segnaposto o link. In una nota di invito deve rientrare nei 200 caratteri consentiti da LinkedIn insieme al resto del testo. Questo viene verificato quando la aggiungi.

### Limiti e orari di invio

I **Limiti** nell’elenco delle sequenze valgono per tutto il tuo account LinkedIn, per tutte le sequenze. Anche le risposte da Posta in arrivo vengono conteggiate:

- Richieste di connessione: 20 al giorno, 5 all’ora
- Messaggi: 50 al giorno, 10 all’ora

Ogni sequenza ha anche un limite giornaliero e orario per le nuove persone, che non può superare quello dell’account.

La sequenza distribuisce gli invii nell’orario di invio, che per impostazione predefinita corrisponde al tuo orario di lavoro, a meno che tu non ne scelga un altro. Anche una fase impostata per partire subito aspetta l’orario e il rispetto dei limiti. Ogni sequenza mostra il prossimo invio previsto.

In **Persone**, solo la persona che deve ricevere il prossimo messaggio mostra «Invio alle». Per le persone successive viene indicata una stima: arrotondata a cinque minuti per oggi o domani, oppure al giorno della settimana se l’invio è più lontano. Le stime possono cambiare se le persone rispondono o accettano, oppure se altri invii usano i limiti dell’account. Non viene indicata una stima per chi deve ancora fornire una frase, aspetta un’accettazione o ha un invio previsto troppo in là.

### Aggiungere persone con la tua chiave API

Zapier, Make o un tuo script possono aggiungere persone con una chiave Read & edit. Nella sequenza, in **Chi può aggiungere persone**, premi **Nuova chiave**. Viene creata e selezionata una chiave Read & edit con il nome della sequenza, valida per un anno. Copia subito la chiave: verrà mostrata una sola volta. Salva oppure approva di nuovo se la sequenza è attiva. Le chiavi create in **Impostazioni**, **App** compaiono nello stesso elenco. Poi invia una richiesta per ogni persona:

- `POST` all’indirizzo `/mcp` della tua Machine, con l’intestazione `Authorization: Bearer` e la tua chiave, e `Content-Type: application/json`.
- Il corpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` e `personal_line` sono facoltativi. Ometti `personal_line` se i testi non lo usano. Se invece lo usano, chi non ha quel dato viene escluso e la risposta lo indica.
- Aggiungere due volte la stessa persona non cambia nulla, nemmeno la sua frase.
- Una chiave può aggiungere fino a 500 persone al giorno. Le persone già incluse non vengono conteggiate. Superato il limite, la risposta indica quando sarà possibile riprovare.

`list_linkedin_sequences` fornisce i nomi delle tue sequenze e `needs_personal_line` fornisce i dati corrispondenti per una sequenza i cui testi lo usano. Un’IA collegata in Chiedi può usare gli stessi due strumenti. Anche le IA collegate con Read & edit, come ChatGPT o Claude, compaiono in **Chi può aggiungere persone**. Se selezionate, possono aggiungere persone nello stesso modo.

## Collegare LinkedIn

1. Nella dashboard, apri **Connessioni**, poi **Chat**, e scegli LinkedIn.
2. Scegli **Lavoro** (con la relativa azienda) o **Personale**, poi premi **Collega**.
3. Premi **Accedi a LinkedIn** e accedi nel browser della tua Machine. Una volta effettuato l’accesso, il collegamento avviene automaticamente.

Se usi una Machine ospitata, puoi anche visitare la pagina di configurazione all’indirizzo app.themachine.computer/setup: vai su **Altre fonti**, apri LinkedIn, accedi quando richiesto e premi **Collega**. Sul tuo computer, `assistant connect linkedin` esegue la stessa operazione da terminale.

Un secondo account LinkedIn usa un browser separato. Se LinkedIn disconnette la tua Machine, consulta [Disconnessione da un sito](signed-out.md).

## Se LinkedIn chiede un codice

La prima volta che la tua Machine accede, LinkedIn spesso invia un codice via email. Inseriscilo nella finestra di accesso, in **Codice**, e premi **Accedi**. La pagina resta aperta mentre inserisci il codice.

Se LinkedIn torna all’inizio o non succede nulla per due minuti, aspetta un minuto e premi **Riprova**. Se LinkedIn mostra un controllo antirobot, completalo nel browser della tua Machine.

## Rimuovere LinkedIn

- Nella dashboard, apri **Connessioni**, poi LinkedIn, **Dettagli** e **Disconnetti**. La tua Machine smette di leggere i messaggi. Quelli già ricevuti restano.
- Se usi una Machine ospitata, puoi anche premere **Rimuovi** accanto a LinkedIn nella pagina di configurazione.

## Disconnettere la sessione da LinkedIn

Su LinkedIn, apri Settings, Sign in and security, Where you're signed in e disconnetti la sessione del browser della tua Machine.
