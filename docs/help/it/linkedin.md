---
title: LinkedIn
area: connections
summary: Leggi i messaggi di LinkedIn nel browser della tua Machine, con il tuo account. Le risposte partono solo dopo la tua approvazione.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, machine/people/linkedin_connections.py, machine/people/linkedin_catch_up.py, machine/app/linkedin_catch_up.py, machine/people/linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 766064361250b4c1
---
## Cosa legge

I tuoi messaggi di LinkedIn. La tua Machine li legge nel suo browser, con il tuo account, ogni tanto durante le ore di veglia. Non segna nulla come letto. Legge anche le conversazioni archiviate e le richieste di messaggi, ma non lo spam.

File, foto, GIF, video e messaggi vocali compaiono sotto al messaggio in [Posta in arrivo](inbox.md) e nelle attività. Tocca un allegato per aprire la conversazione su LinkedIn. Le revisioni e le IA collegate possono vedere cosa era allegato. La tua Machine non scarica gli allegati.

Quando LinkedIn lo consente, i file mostrano il nome e le dimensioni. I post condivisi, i profili e i messaggi inoltrati riportano il titolo, se LinkedIn lo include.

Se la tua Machine riceve prima un messaggio di LinkedIn tramite le [Notifiche Android](android.md), può controllare LinkedIn più spesso durante le ore di veglia. Esegue al massimo un controllo aggiuntivo ogni cinque minuti per connessione. Se il browser è occupato, riprova poco dopo. Il messaggio completo sostituisce l’anteprima in [Posta in arrivo](inbox.md).

In [Posta in arrivo](inbox.md), **Visualizzato** indica l’ultimo messaggio che LinkedIn segnala come letto. La Machine usa solo le conferme di lettura ricevute da LinkedIn durante la normale sincronizzazione. Se LinkedIn non condivide una conferma, non compare l’indicatore **Visualizzato**.

## Ruoli e aziende

La tua Machine tiene aggiornati anche i ruoli e le aziende delle tue connessioni LinkedIn già presenti nel Graph, usando la tua lista Connessioni. Non apre i loro profili e non aggiunge nuove persone. Quando cambia il ruolo o l’azienda di una persona, la cronologia lo indica, per esempio: «Ora Head of Sales in Acme, prima Sales Lead in Acme». La prima volta che legge le informazioni di una persona, si limita a completarne i dettagli.

Il ruolo viene ricavato dal titolo del profilo, per esempio «Head of Sales in Acme» o «VP Sales and Strategy», mai da uno slogan. La persona viene individuata tramite il link al profilo oppure nome e azienda. Se non c’è un’azienda da confrontare, basta che nel tuo Graph ci sia una sola persona con quel nome completo. La pagina mostra anche da quando siete connessi.

La lettura è molto lenta: una pagina alla volta, a distanza di alcuni minuti, poche decine di pagine al giorno e solo di giorno. Per circa 3.000 connessioni servono quattro giorni. Se LinkedIn pone dei limiti, la lettura si interrompe fino al giorno successivo.

## Cambi di lavoro e compleanni

È ancora in fase di test ed è disattivato. Su una Machine che gestisci tu, `linkedin_catch_up` in `config.json` lo attiva.

Una volta al giorno legge anche la pagina Catch up di LinkedIn: chi ha cambiato lavoro e chi compie gli anni. Le informazioni vengono aggiunte alle persone già presenti nel tuo Graph. Gli anniversari di lavoro non vengono inclusi.

Un cambio di lavoro diventa un’attività solo se una persona con cui sei davvero in contatto è passata a un’altra azienda e da allora non vi siete sentiti. L’attività include una breve bozza nel canale in cui di solito le scrivi e viene inviata solo quando la invii. Al massimo una al giorno e due a settimana, e nella maggior parte delle settimane nessuna.

Il nuovo lavoro viene ricavato dal titolo del profilo, quindi l’attività può arrivare anche una settimana dopo. La prima volta che legge la pagina, non crea attività.

Se LinkedIn rifiuta l’accesso per tre giorni di fila, smette di leggere quella pagina. La scheda di LinkedIn in **Connessioni** lo indica con **Riattiva**. Se LinkedIn ti chiede di accedere, aspetta finché non lo fai.

Un compleanno viene conteggiato nella routine **Compleanni** in [Routine](routines.md), come uno inserito nel calendario. Non sostituisce mai un compleanno che hai inserito tu.

## Cosa può inviare

Una risposta in [Posta in arrivo](inbox.md) o un messaggio che approvi in un’attività. Una risposta parte quando premi **Invia**, sia da Posta in arrivo sia da un’attività. Le risposte vengono inviate in ordine usando il browser della tua Machine con il tuo account. Le risposte possono riutilizzare una scheda in background mentre la tua Machine legge i messaggi meno recenti. Se LinkedIn non conferma una risposta, la tua Machine controlla se è stata inviata senza inviarla di nuovo.

Quando una bozza è indirizzata a un profilo, l’anteprima dell’invio include un link al nome utente pubblico del destinatario oppure mostra **Profilo LinkedIn** se il nome utente non è noto.

Il benvenuto LinkedIn qui sotto segue una pianificazione specifica dopo che ne hai approvato i testi.

LinkedIn non offre un modo ufficiale per farlo. La lettura e l’invio occasionale di un messaggio approvato difficilmente causano problemi. L’invio massivo o automatico può comportare il blocco dell’account.

Le reazioni compaiono sul messaggio a cui si riferiscono. Passa il puntatore su un messaggio o tienilo premuto per reagire dal tuo account LinkedIn collegato. Scegli di nuovo la stessa emoji per rimuoverla.

## Benvenuto LinkedIn

La configurazione **Dai il benvenuto ai nuovi iscritti** in **Sequenze LinkedIn** dà il benvenuto alle persone aggiunte da una tua connessione, come un passaggio di iscrizione in Zapier: una richiesta di connessione con una nota, poi un messaggio due ore dopo che accettano e un altro tre giorni dopo.

Usa **Dai il benvenuto ai nuovi iscritti** in **Sequenze LinkedIn** per configurarla. Se le sequenze sono disattivate, usa il benvenuto autonomo:

1. Nella scheda LinkedIn in **Connessioni**, apri **Benvenuto LinkedIn** e premi **Configura**.
2. Scrivi la nota e i due messaggi. Inserisci `first_name` tra parentesi graffe in una qualsiasi delle tre caselle per includere il nome della persona. Il contatore della nota ne stima la lunghezza usando un nome lungo.
3. Imposta il limite giornaliero di inviti. In **Aggiunge persone**, scegli la chiave che aggiunge persone. Se non hai una chiave Read & edit, segui **Aggiungi una chiave** in **Impostazioni**, **App**.
4. Premi **Approva e attiva**.

Da quel momento li invia automaticamente durante il tuo orario di lavoro. Salta le persone con cui sei già connesso o a cui hai già inviato un invito, e si ferma se una persona ti scrive o se il suo profilo ha un nome diverso. Ogni invito e messaggio compare in Attività.

Se modifichi un testo, la sequenza si mette in pausa finché non lo approvi di nuovo. Puoi anche metterla in pausa manualmente. Si mette in pausa anche se LinkedIn disconnette la tua Machine o richiede un controllo di sicurezza. In quel caso, **Benvenuto LinkedIn** nella scheda indica che serve il tuo intervento e ne spiega il motivo. Puoi anche usare **Metti in pausa** e **Ferma**.

La chiave avvia la sequenza per una persona usando lo strumento `start_linkedin_welcome`, fornendole `name` e `linkedin_url`.

## Sequenze LinkedIn

Le sequenze LinkedIn sono disponibili quando colleghi LinkedIn. Ogni nuova sequenza resta disattivata finché non la approvi. Se hai già configurato il benvenuto, mantiene i suoi testi, le persone e l’approvazione.

Nella scheda LinkedIn in **Connessioni**, apri **Sequenze LinkedIn**. Quando è chiusa, indica quante sequenze sono attive o in pausa e quando è previsto il prossimo invio. Si apre automaticamente quando una sequenza richiede il tuo intervento, altrimenti resta nello stato in cui l’hai lasciata.

Se il browser della tua Machine è occupato o LinkedIn non è raggiungibile, la sequenza riprova da sola: dopo mezz’ora, dopo due ore e il giorno lavorativo successivo. Solo allora si mette in pausa. Non invia mai nulla due volte: se non è chiaro se un messaggio è partito, non lo invia di nuovo.

### Quando una sequenza si interrompe da sola

Ti avvisa una volta, con un’attività e una notifica in un giorno lavorativo: quale sequenza, perché si è fermata, quante persone sono in attesa e quale pulsante premere per risolvere il problema. Dopo tre giorni lavorativi ricevi un promemoria. L’attività si chiude da sola quando la sequenza riparte. La riga di LinkedIn in **Connessioni** mostra la stessa informazione, per esempio «2 sequenze in pausa».

- LinkedIn non è raggiungibile per un giorno lavorativo: riprova una volta al giorno e riparte quando riesce a collegarsi. **Riprendi** avvia un nuovo tentativo subito.
- Hai effettuato la disconnessione da LinkedIn: premi **Accedi a LinkedIn**. La sequenza riparte da sola entro poche ore dall’accesso.
- Hai raggiunto il limite imposto da LinkedIn: la sequenza riparte da sola dopo una settimana. Prima, il limite giornaliero dell’account viene dimezzato. Puoi aumentarlo di nuovo da **Limiti**.
- LinkedIn chiede una verifica di sicurezza: premi **Apri LinkedIn**, completala e poi premi **Riprendi**. La sequenza non riparte senza il tuo intervento. Tutte le sequenze di quell’account LinkedIn restano in pausa, così come la lettura dei cambi di lavoro e dei compleanni, finché LinkedIn non torna a funzionare normalmente.
- Una sequenza che si riattiva da sola indica quando lo farà. Per tenerla in pausa finché non premi **Riprendi**, aprila con **Modifica** e premi **Lasciala in pausa**.
- **Inviare messaggi previa approvazione** è stato disattivato per LinkedIn, in **Dettagli**. Si riattiva quando l’opzione viene attivata di nuovo.
- L’account LinkedIn non è più collegato: collega LinkedIn e approva di nuovo la sequenza da **Modifica**.

Una sequenza che hai messo in pausa tu resta in pausa finché non la riprendi.

Se il profilo di una sola persona continua a non essere raggiungibile, la sequenza prosegue senza di lei. In **Persone** compare «Impossibile raggiungere, 2 tentativi». Aggiungi di nuovo il link per riprovare una volta.

Premi **Nuova sequenza** e scegli uno dei tre modelli:

- **Invia messaggi alle connessioni esistenti (2 messaggi)**: un messaggio, seguito da un secondo più tardi.
- **Invia una richiesta di connessione o un messaggio, ringrazia quando accettano**: un passaggio **Messaggio o invito** e un messaggio di ringraziamento entro un’ora dall’accettazione.
- **Dai il benvenuto ai nuovi iscritti**: il benvenuto LinkedIn.

Ogni passaggio è un invito, una richiesta di connessione con una nota facoltativa oppure un messaggio. Un passaggio **Messaggio o invito** ha un solo testo: viene inviato come messaggio a una persona con cui sei connesso e come nota della richiesta di connessione a tutte le altre. Per questo il contatore sotto al testo indica lo spazio disponibile per la nota. La scelta viene fatta al momento dell’invio: se una persona si è connessa con te mentre era in attesa, riceve il messaggio.

Un passaggio successivo all’accettazione segue naturalmente quello precedente. Ogni altro passaggio può essere inviato a chiunque, solo alle persone con cui sei connesso oppure solo a quelle con cui non lo sei. Può partire subito, dopo alcuni minuti, ore o giorni dal passaggio precedente, oppure dopo che la persona ha accettato. Puoi aggiungere, rimuovere e riordinare i passaggi.

Inserisci `first_name`, `name`, `company` o `personal_line` tra parentesi graffe per sostituirli con i relativi dati. Se un dato non è noto, la persona viene saltata e il motivo compare nella lista.

Premi **Approva e attiva**. La sequenza viene prima salvata. Se non può essere attivata, la finestra indica cosa correggere e in quale campo. I testi restano salvati. I segnaposto devono includere le parentesi graffe: `first_name` senza parentesi verrebbe inviato come parola, quindi non viene accettato. Se chiudi la finestra con modifiche non salvate, ti verrà chiesto di confermare.

Se modifichi un testo o un passaggio, la sequenza si mette in pausa finché non la approvi di nuovo.

Un limite superiore a quello del tuo account non viene accettato. Aumentalo prima con **Limiti** nella scheda LinkedIn.

In **Persone**, premi **Aggiungi persone** e incolla i link ai profili LinkedIn, uno per riga, oppure **Carica un CSV** con un link, un nome e un’azienda per riga. Puoi aggiungere fino a 500 persone alla volta. La lista mostra il passaggio e lo stato di ogni persona. **Ferma** interrompe la sequenza per una persona, mentre **Rimuovi** la elimina.

La lista indica quando un passaggio è stato saltato perché la relativa condizione non era soddisfatta, per esempio «Passaggio 1 saltato: non è una connessione». Non viene inviato nulla per quel passaggio. Se una persona viene aggiunta senza il testo personalizzato richiesto, compare subito **Nessun testo personalizzato: aggiungine uno per inviare**.

La sequenza per una persona si interrompe se ti scrive, se ha già ricevuto un invito, se il profilo non viene trovato, se il profilo ha un nome diverso o se premi **Ferma**.

Una forma breve del nome vale come lo stesso nome, per esempio Alex per Alexander o Bob per Robert. I messaggi usano il nome con cui la persona è stata aggiunta. Se la sequenza si è interrotta perché il profilo ha un nome diverso, aggiungi di nuovo la persona usando il nome del profilo. La sequenza riprende da dove si era fermata e non invia di nuovo i messaggi già inviati.

### Una frase personalizzata

Inserisci `personal_line` tra parentesi graffe in una nota di invito o in un messaggio per scrivere un testo diverso per ogni persona. Sotto alla nota, la finestra mostra quanti caratteri restano disponibili.

La frase viene scritta da chi aggiunge la persona: tu, in un CSV con l’intestazione `link,name,company,personal_line`, oppure una chiave, per ogni persona. Devi approvare una volta i testi che la precedono e la seguono. La frase viene inviata così com’è, senza un’approvazione separata.

In **Persone** puoi vedere i messaggi di ciascuno come verranno inviati, con la frase in grassetto. Prima le persone a cui serve una frase, poi quelle che seguono. Più in basso, premi **Mostra i messaggi**. **Modifica testo** permette di cambiarla finché non viene inviata, senza interrompere la sequenza. **Ferma** interrompe la sequenza per quella persona. Se manca una frase, la persona viene saltata. Premi **Scrivi una frase** per farla proseguire. In Attività puoi vedere cosa è stato inviato.

La frase deve essere una sola riga di testo semplice, di massimo 300 caratteri, senza segnaposto o link. In una nota di invito deve rientrare nei 200 caratteri previsti da LinkedIn insieme al resto del testo. Il sistema lo verifica quando la aggiungi.

### Limiti e orari di invio

I **Limiti** nella lista delle sequenze si applicano a tutto il tuo account LinkedIn, a tutte le sequenze. Anche le risposte da Posta in arrivo vengono conteggiate:

- Richieste di connessione: 20 al giorno, 5 all’ora
- Messaggi: 50 al giorno, 10 all’ora

Ogni sequenza ha anche un limite giornaliero e orario per le nuove persone, che non può superare quello dell’account.

La sequenza distribuisce gli invii nell’orario scelto, che corrisponde al tuo orario di lavoro a meno che tu non ne scelga un altro. Anche un passaggio impostato per partire subito aspetta gli orari e i limiti previsti. Ogni sequenza mostra il prossimo invio programmato.

In **Persone**, solo la persona programmata per il prossimo invio mostra «Invio alle». Per le persone successive compare una stima: arrotondata a cinque minuti per oggi o domani, e al giorno della settimana per date più lontane. Le stime possono cambiare quando le persone rispondono o accettano, oppure quando altri invii usano i limiti dell’account. Non c’è una stima per chi deve aggiungere una frase, aspetta un’accettazione o è programmato molto più avanti.

### Aggiungere persone con la chiave API

Zapier, Make o uno script personalizzato possono aggiungere persone con una chiave Read & edit. Nella sequenza, in **Chi può aggiungere persone**, premi **Nuova chiave**. Viene creata una chiave Read & edit con il nome della sequenza, valida per un anno, e selezionata. Copia subito la chiave: viene mostrata una sola volta. Salva oppure approva di nuovo se la sequenza è attiva. Le chiavi create in **Impostazioni**, **App** compaiono nella stessa lista. Poi invia una richiesta per ogni persona:

- `POST` all’indirizzo `/mcp` della tua Machine, con l’intestazione `Authorization: Bearer` e la tua chiave, e `Content-Type: application/json`.
- Il corpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` e `personal_line` sono facoltativi. Ometti `personal_line` se i testi non lo usano. Se invece lo usano, le persone per cui il dato manca vengono saltate e la risposta lo indica.
- Se aggiungi due volte la stessa persona, non cambia nulla, nemmeno la sua frase.
- Una chiave può aggiungere fino a 500 persone al giorno. Le persone già presenti non vengono conteggiate. Superato il limite, la risposta indica quando potrai riprovare.

`list_linkedin_sequences` restituisce i nomi delle tue sequenze, mentre `needs_personal_line` restituisce il valore per una sequenza i cui testi lo usano. Anche un’IA collegata in Chiedi può usare gli stessi due strumenti. Le IA collegate con Read & edit, come ChatGPT o Claude, compaiono anche in **Chi può aggiungere persone**. Se selezionate, possono aggiungere persone allo stesso modo.

## Collegare LinkedIn

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli LinkedIn.
2. Scegli **Lavoro** (con la relativa azienda) o **Personale**, poi premi **Collega**.
3. Premi **Accedi a LinkedIn** e accedi nel browser della tua Machine. Una volta effettuato l’accesso, la connessione viene stabilita automaticamente.

Anche la pagina di configurazione della tua Machine ospitata su app.themachine.computer/setup funziona: vai su **Altre fonti**, apri LinkedIn, accedi quando richiesto, poi premi **Collega**. Sul tuo computer, `assistant connect linkedin` esegue la stessa operazione da un terminale.

Un secondo account LinkedIn usa un browser separato. Se LinkedIn disconnette la tua Machine, consulta [Disconnessione da un sito](signed-out.md).

## Se LinkedIn chiede un codice

La prima volta che la tua Machine accede, LinkedIn invia spesso un codice via email. Inseriscilo nella finestra di accesso, sotto **Codice**, e premi **Accedi**. La pagina resta aperta mentre inserisci il codice.

Se LinkedIn torna all’inizio o non succede nulla per due minuti, aspetta un minuto e premi **Riprova**. Se LinkedIn mostra una verifica antirobot, completala nel browser della tua Machine.

## Rimuovere LinkedIn

- Nella dashboard: apri **Connessioni**, poi LinkedIn, **Dettagli** e infine **Disconnetti**. La lettura si interrompe. I contenuti già importati restano.
- Se la tua Machine è ospitata, puoi anche premere **Rimuovi** accanto a LinkedIn nella pagina di configurazione.

## Disconnettere la Machine da LinkedIn

Su LinkedIn, apri Settings, Sign in and security, Where you're signed in e disconnetti la sessione del browser della tua Machine.
