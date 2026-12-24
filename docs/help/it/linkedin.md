---
title: LinkedIn
area: connections
summary: I tuoi messaggi LinkedIn, letti nel browser della tua Machine, con il tuo account già connesso. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, machine/people/linkedin_connections.py, machine/people/linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 9900d0d2cebeedc5
---
## Cosa legge

I tuoi messaggi LinkedIn. La tua Machine li legge ogni tanto durante le ore di veglia, nel proprio browser connesso al tuo account. Non li segna mai come letti. Riceve anche i messaggi delle conversazioni che hai archiviato e le richieste di messaggi, ma non lo spam.

I file, le foto, le GIF, i video e i messaggi vocali compaiono sotto al messaggio in [Posta in arrivo](inbox.md) e nelle attività. Tocca un allegato per aprire la conversazione su LinkedIn. Le revisioni e le IA collegate possono vedere cosa è stato allegato. La tua Machine non scarica gli allegati.

Quando LinkedIn fornisce il nome e le dimensioni dei file, la tua Machine li mostra. I post condivisi, i profili e i messaggi inoltrati sono contrassegnati con il titolo, se LinkedIn lo include.

Se la tua Machine riceve prima un messaggio LinkedIn tramite le [Notifiche Android](android.md), può controllare LinkedIn prima durante le ore di veglia. Fa al massimo un controllo aggiuntivo ogni cinque minuti per Connessione. Se il browser è occupato, riprova poco dopo. Il messaggio completo sostituisce l’anteprima in [Posta in arrivo](inbox.md).

In [Posta in arrivo](inbox.md), **Visualizzato** indica l’ultimo messaggio che LinkedIn segnala come letto. La Machine usa solo le conferme di lettura che LinkedIn fornisce durante la normale sincronizzazione. Se LinkedIn non condivide una conferma, non compare l’indicatore **Visualizzato**.

## Ruoli e aziende

La tua Machine aggiorna anche i ruoli e le aziende dei tuoi contatti LinkedIn già presenti nel Graph, prendendoli dall’elenco Connessioni. Non apre i loro profili né aggiunge nuove persone. Quando cambia il ruolo o l’azienda di una persona, nella sua cronologia compare una nota, per esempio: «Ora Responsabile vendite presso Acme, prima Responsabile commerciale presso Acme».

Il ruolo viene ricavato dal titolo del profilo, per esempio «Responsabile vendite presso Acme» o «VP vendite e strategia», mai da uno slogan. La persona viene individuata tramite il link al suo profilo oppure il nome e l’azienda. Se non c’è un’azienda con cui fare il confronto, basta il nome completo, purché nel tuo Graph appartenga a una sola persona. Nella pagina della persona è indicato anche da quando siete in contatto.

La lettura è molto lenta: una pagina alla volta, a distanza di alcuni minuti, qualche decina di pagine al giorno e solo di giorno. Per circa 3.000 contatti servono più o meno quattro giorni. Se LinkedIn blocca la tua Machine, questa si ferma fino al giorno successivo.

## Cosa può inviare

Una risposta in [Posta in arrivo](inbox.md) o un messaggio che approvi in un’attività. Per avviare una risposta, premi **Invia**, da Posta in arrivo o da un’attività. Le risposte vengono inviate in ordine usando il browser della tua Machine, con il tuo account connesso. Mentre la tua Machine legge i messaggi più vecchi, le risposte possono riutilizzare una scheda in background. Se LinkedIn non conferma l’invio, la tua Machine controlla se la risposta è stata inviata senza inviarla di nuovo.

Quando una bozza è indirizzata a un profilo, l’anteprima di invio include il link al profilo pubblico del destinatario oppure mostra **Profilo LinkedIn** se il nome utente non è noto.

Il Benvenuto LinkedIn qui sotto segue il proprio programma dopo che ne approvi i testi.

LinkedIn non offre un modo ufficiale per farlo. Leggere i messaggi e inviare ogni tanto un messaggio che hai approvato difficilmente causerà problemi; l’invio massivo o automatico può portare al blocco dell’account.

Le reazioni compaiono sul messaggio a cui si riferiscono. Passa il cursore su un messaggio o tienilo premuto per reagire dal tuo account LinkedIn collegato. Scegli di nuovo la stessa emoji per rimuoverla.

## Benvenuto LinkedIn

La preimpostazione **Dai il benvenuto ai nuovi iscritti** in **Sequenze LinkedIn** dà il benvenuto alle persone aggiunte da un tuo contatto, come una fase di iscrizione in Zapier: una richiesta di connessione con una nota, poi un messaggio 2 ore dopo che l’hanno accettata e un altro 3 giorni dopo.

Per configurarla, usa **Dai il benvenuto ai nuovi iscritti** in **Sequenze LinkedIn**. Se le sequenze sono disattivate, usa il benvenuto autonomo:

1. Nella scheda LinkedIn in **Connessioni**, apri **Benvenuto LinkedIn** e premi **Configura**.
2. Scrivi la nota e i due messaggi. Inserisci `first_name` tra parentesi graffe in una qualsiasi delle tre caselle per inserire il nome della persona. Il contatore della nota ne stima la lunghezza usando un nome lungo.
3. Imposta il limite giornaliero di inviti. In **Aggiunge persone**, scegli la chiave che aggiunge le persone. Se non hai una chiave di lettura e modifica, segui **Aggiungi una chiave** in **Impostazioni**, **App**.
4. Premi **Approva e attiva**.

Da quel momento invia i messaggi in automatico durante il tuo orario di lavoro. Salta le persone con cui sei già in contatto o a cui hai già inviato un invito, e si ferma se una persona ti scrive o il suo profilo ha un altro nome. Ogni invito e messaggio compare in Attività.

Se modifichi un testo, la sequenza viene messa in pausa finché non la approvi di nuovo. Anche una pausa per cautela la mette in pausa, così come la disconnessione della tua Machine da LinkedIn o una richiesta di verifica di sicurezza. In quel caso, nella scheda **Benvenuto LinkedIn** viene indicato che serve il tuo intervento e perché. Puoi anche usare **Metti in pausa** e **Ferma**.

La chiave la avvia per una persona con lo strumento `start_linkedin_welcome`, fornendole `name` e `linkedin_url`.

## Sequenze LinkedIn

Le sequenze LinkedIn sono disponibili quando colleghi LinkedIn. Ogni nuova sequenza resta disattivata finché non la approvi. Se hai già configurato il benvenuto, mantiene i suoi testi, le persone e l’approvazione.

Nella scheda LinkedIn in **Connessioni**, apri **Sequenze LinkedIn**. Quando è chiusa, indica quante sequenze sono attive o in pausa e quando è previsto il prossimo invio. Si apre automaticamente quando una sequenza richiede il tuo intervento; altrimenti resta come l’hai lasciata.

Se il browser della tua Machine è occupato o si sta riavviando, la sequenza aspetta e riprova in automatico. Si mette in pausa solo quando devi intervenire: aprila con **Modifica** per vedere il motivo e premi **Riprendi** una volta risolto.

Premi **Nuova sequenza** e scegli uno dei tre modelli:

- **Invia messaggi alle connessioni esistenti (2 messaggi)**: un messaggio, poi un secondo più tardi.
- **Invia una richiesta di connessione o un messaggio, ringrazia quando accettano**: un passaggio **Messaggio o invito** e un messaggio di ringraziamento entro un’ora dall’accettazione.
- **Dai il benvenuto ai nuovi iscritti**: il Benvenuto LinkedIn.

Ogni passaggio è un invito, una richiesta di connessione con una nota facoltativa oppure un messaggio. Un passaggio **Messaggio o invito** ha un solo testo: viene inviato come messaggio a una persona con cui sei in contatto e come nota della richiesta di connessione a chiunque altro. Per questo, il contatore sotto il testo mostra lo spazio disponibile per la nota. La modalità viene decisa al momento dell’invio: se una persona si è collegata con te mentre aspettava, riceve il messaggio.

Un passaggio successivo all’accettazione avviene subito dopo. Ogni altro passaggio può essere inviato a chiunque, solo a chi è già in contatto con te o solo a chi non lo è, subito o dopo alcuni minuti, ore o giorni dal passaggio precedente oppure dopo l’accettazione. Puoi aggiungere, rimuovere e riordinare i passaggi.

Inserisci `first_name`, `name`, `company` o `personal_line` tra parentesi graffe per compilare i campi. Le persone per cui non è noto un valore vengono saltate e il motivo è indicato nell’elenco.

Premi **Approva e attiva**. Prima, la sequenza viene salvata. Se qualcosa impedisce di attivarla, la finestra indica cosa correggere e in quale campo. I testi restano salvati. I segnaposto devono avere le parentesi graffe: `first_name` senza parentesi verrebbe inviato come parola, quindi non è accettato. Se chiudi la finestra con modifiche non salvate, ti verrà chiesto di confermare.

Se modifichi un testo o un passaggio, la sequenza viene messa in pausa finché non la approvi di nuovo.

Un limite superiore a quello del tuo account non è accettato: aumentalo prima con **Limiti** nella scheda LinkedIn.

In **Persone**, premi **Aggiungi persone** e incolla i link ai profili LinkedIn, uno per riga, oppure **Carica un CSV** con un link, un nome e un’azienda per riga. Puoi aggiungerne fino a 500 alla volta. L’elenco mostra il passaggio e lo stato di ogni persona. **Ferma** interrompe la sequenza per una persona, mentre **Rimuovi** la toglie dall’elenco.

L’elenco indica quando un passaggio è stato saltato perché la condizione non era soddisfatta, per esempio «Passaggio 1 saltato: non è in contatto»: non è stato inviato nulla. Se una persona viene aggiunta senza il testo personalizzato richiesto, viene subito mostrato **Nessun testo personalizzato: aggiungine uno per inviare**.

La sequenza per una persona si interrompe se ti scrive, se ha già ricevuto un invito, se il profilo non viene trovato, se il profilo ha un altro nome o se premi **Ferma**.

Una forma abbreviata del nome conta come lo stesso nome, per esempio Alex per Alexander o Bob per Robert. Nei messaggi viene usato il nome con cui la persona è stata aggiunta. Se la sequenza si è interrotta perché il profilo ha un altro nome, aggiungi di nuovo la persona usando il nome del suo profilo. La sequenza riprende da dove si era fermata e non reinvia i messaggi già inviati.

### Una frase personalizzata

Inserisci `personal_line` tra parentesi graffe in una nota d’invito o in un messaggio per scrivere qualcosa di diverso per ogni persona. Sotto la nota, la finestra mostra quanti caratteri sono ancora disponibili.

La frase viene scritta da chi aggiunge la persona: tu, in un CSV con l’intestazione `link,name,company,personal_line`, oppure una chiave, insieme a ogni persona. Approvi una sola volta i testi che la circondano. La frase viene inviata così com’è, senza un’approvazione separata.

In **Persone** puoi vedere i messaggi di ogni persona come verranno inviati, con la frase in grassetto: prima quelli che hanno bisogno di una frase, poi gli altri. Più in basso, premi **Mostra i messaggi**. **Modifica testo** ti permette di cambiarla finché non viene inviata, senza interrompere la sequenza. **Ferma** interrompe la sequenza per quella persona. Chi non ha una frase viene saltato: premi **Scrivi una frase** per farlo proseguire. Attività mostra cosa è stato inviato.

La frase deve essere una sola riga di testo semplice, fino a 300 caratteri, senza segnaposto né link. In una nota d’invito deve rientrare nei 200 caratteri previsti da LinkedIn, insieme al resto del testo. Questo viene verificato quando la aggiungi.

### Limiti e orari di invio

I **Limiti** nell’elenco delle sequenze valgono per tutto il tuo account LinkedIn, in tutte le sequenze, e includono le risposte da Posta in arrivo:

- Richieste di connessione: 20 al giorno, 5 all’ora
- Messaggi: 50 al giorno, 10 all’ora

Ogni sequenza ha anche un proprio limite giornaliero e orario per le nuove persone, che non può superare quello dell’account.

La sequenza distribuisce gli invii durante l’orario di invio, che corrisponde al tuo orario di lavoro, a meno che tu non ne scelga un altro. Anche un passaggio impostato per l’invio immediato aspetta l’orario e il rispetto dei limiti. Ogni sequenza mostra il prossimo invio previsto.

In **Persone**, solo la persona che deve ricevere il prossimo invio mostra «Invio alle». Per le persone successive viene mostrata una stima, arrotondata a cinque minuti per oggi o domani e al giorno della settimana per le date più lontane. Le stime possono cambiare quando le persone rispondono o accettano, oppure quando altri invii consumano i limiti dell’account. Non viene mostrata una stima per chi deve ancora fornire una frase, aspetta un’accettazione o ha una data di invio troppo lontana.

### Aggiungere persone con la tua chiave API

Zapier, Make o uno script personalizzato possono aggiungere persone con una chiave di lettura e modifica. Nella sequenza, in **Chi può aggiungere persone**, premi **Nuova chiave**. Viene creata una chiave di lettura e modifica, chiamata come la sequenza, valida per un anno e selezionata. Copia subito la chiave: viene mostrata una sola volta. Salva oppure approva di nuovo se la sequenza è attiva. Le chiavi create in **Impostazioni**, **App** compaiono nello stesso elenco. Poi invia una richiesta per ogni persona:

- `POST` all’indirizzo `/mcp` della tua Machine, con l’intestazione `Authorization: Bearer` e la tua chiave, e `Content-Type: application/json`.
- Corpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` e `personal_line` sono facoltativi. Ometti `personal_line` se i testi non lo usano. Se invece lo usano, chi non ha un valore viene saltato e la risposta lo indica.
- Se aggiungi una persona due volte, non cambia nulla, nemmeno la sua frase.
- Una chiave può aggiungere fino a 500 persone al giorno. Le persone già presenti non vengono conteggiate. Oltre il limite, la risposta indica quando potrai riprovare.

`list_linkedin_sequences` restituisce i nomi delle tue sequenze e `needs_personal_line` restituisce i nomi di quelle che usano i testi corrispondenti. Un’IA collegata in Chiedi può usare gli stessi due strumenti. Anche le IA collegate con accesso di lettura e modifica, come ChatGPT o Claude, compaiono in **Chi può aggiungere persone**: se selezionate, possono aggiungere persone allo stesso modo.

## Collegare LinkedIn

1. Nella dashboard, apri **Connessioni**, poi **Chat**, e scegli LinkedIn.
2. Scegli **Lavoro** (con la relativa azienda) o **Personale**, poi premi **Collega**.
3. Premi **Accedi a LinkedIn** e accedi dal browser della tua Machine. Una volta effettuato l’accesso, la connessione avviene in automatico.

Se usi una Machine ospitata, puoi anche aprire la pagina di configurazione su app.themachine.computer/setup: vai su **Altre fonti**, apri LinkedIn, accedi quando richiesto e premi **Collega**. Sul tuo computer, `assistant connect linkedin` esegue la stessa procedura da terminale.

Un secondo account LinkedIn usa un browser separato. Se LinkedIn disconnette la tua Machine, consulta [Disconnessione da un sito](signed-out.md).

## Se LinkedIn chiede un codice

La prima volta che la tua Machine accede, spesso LinkedIn invia un codice via email. Inseriscilo nella finestra di accesso, sotto **Codice**, e premi **Accedi**. La pagina resta aperta mentre inserisci il codice.

Se LinkedIn torna alla schermata iniziale o non succede nulla per due minuti, aspetta un minuto e premi **Riprova**. Se LinkedIn mostra una verifica robot, completala nel browser della tua Machine.

## Rimuovere LinkedIn

- Nella dashboard: apri **Connessioni**, poi LinkedIn, **Dettagli** e **Disconnetti**. La lettura si interrompe. Quello che è già stato importato resta.
- Se usi una Machine ospitata, puoi anche premere **Rimuovi** accanto a LinkedIn nella pagina di configurazione.

## Disconnettere la sessione da LinkedIn

Su LinkedIn, apri Impostazioni, Accesso e sicurezza, Dove hai effettuato l’accesso e disconnetti la sessione del browser della tua Machine.
