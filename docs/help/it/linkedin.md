---
title: LinkedIn
area: connections
summary: I tuoi messaggi LinkedIn, letti nel browser della tua Machine con il tuo account. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 00be4c664004ad20
---
## Cosa legge

I tuoi messaggi LinkedIn. La tua Machine li legge ogni tanto, durante le ore di veglia, nel suo browser con il tuo account. Non segna nulla come letto. Riceve anche le risposte nelle conversazioni che hai archiviato e le richieste di messaggio. Lo spam è escluso.

Nella [Posta in arrivo](inbox.md), **Visualizzato** indica l’ultimo messaggio che LinkedIn segnala come letto. La Machine usa solo le conferme di lettura che LinkedIn le fornisce durante la normale sincronizzazione. Se LinkedIn non condivide una conferma, l’indicatore **Visualizzato** non compare.

## Ruoli e aziende

La tua Machine aggiorna anche i ruoli e le aziende delle tue connessioni LinkedIn già presenti nel tuo Graph, partendo dall’elenco Connessioni. Non apre i loro profili e non aggiunge nuove persone. Quando cambia il ruolo o l’azienda di una persona, lo trovi nella sua cronologia, per esempio: "Ora Head of Sales presso Acme, prima Sales Lead presso Acme".

Il ruolo è ricavato dal titolo del profilo, per esempio "Head of Sales presso Acme" o "VP Sales and Strategy", mai da uno slogan. La persona viene individuata tramite il link al profilo oppure il nome e l’azienda. Se non c’è un’azienda con cui confrontare i dati, basta che il nome completo appartenga a una sola persona nel tuo Graph. Nella sua pagina trovi anche da quando siete connessi.

La lettura è molto lenta: una pagina alla volta, a distanza di alcuni minuti, qualche decina di pagine al giorno e solo di giorno. Per circa 3.000 connessioni servono più o meno quattro giorni. Se LinkedIn oppone resistenza, la lettura si ferma fino al giorno successivo.

## Cosa può inviare

Una risposta nella [Posta in arrivo](inbox.md) o un messaggio che approvi in un’attività. Per avviare una risposta, premi **Invia**, dalla Posta in arrivo o da un’attività. Le risposte vengono inviate in ordine usando il browser della tua Machine, con il tuo account. Le risposte possono riutilizzare una scheda in background mentre la tua Machine legge i messaggi più vecchi. Se LinkedIn non conferma una risposta, la tua Machine controlla che sia stata inviata senza inviarla di nuovo.

Quando una bozza è indirizzata a un profilo, l’anteprima di invio contiene un link al nome pubblico del destinatario oppure mostra **Profilo LinkedIn** se il nome non è noto.

Il messaggio di benvenuto LinkedIn qui sotto segue il suo programma dopo che ne approvi i testi.

LinkedIn non offre un modo ufficiale per farlo. La lettura e l’invio occasionale di un messaggio che hai approvato difficilmente causano problemi. L’invio massivo o automatizzato può far bloccare un account.

Le reazioni vengono mostrate sul messaggio a cui si riferiscono. Per reagire a un messaggio, usa LinkedIn. Questa connessione non può inviare reazioni.

## Messaggio di benvenuto LinkedIn

Non è ancora disponibile su tutte le Machine. Dà il benvenuto alle persone che una tua connessione aggiunge, come una fase di registrazione in Zapier: prima una richiesta di connessione con una nota, poi un messaggio 2 ore dopo l’accettazione e un altro 3 giorni dopo.

1. Sulla scheda LinkedIn in **Connessioni**, apri **Benvenuto LinkedIn** e premi **Configura**.
2. Scrivi la nota e i due messaggi. Inserisci `first_name` tra parentesi graffe in uno qualsiasi dei tre campi per aggiungere il nome della persona. Il contatore della nota ne stima la lunghezza usando un nome lungo.
3. Imposta il limite giornaliero di inviti. In **Aggiunge persone**, scegli la chiave che aggiunge persone. Se non hai una chiave di lettura e modifica, segui **Aggiungi una chiave** in **Impostazioni**, **App**.
4. Premi **Approva e attiva**.

Da quel momento, la tua Machine invia i messaggi in automatico durante il tuo orario di lavoro. Salta le persone con cui sei già connesso o a cui hai già inviato un invito. Inoltre, interrompe i messaggi a una persona se ti scrive o se il nome sul suo profilo è diverso. Ogni invito e messaggio compare in Attività.

Se modifichi un testo, la sequenza viene messa in pausa fino a una nuova approvazione. Anche un’attività attenta la mette in pausa, così come quando LinkedIn disconnette la tua Machine o chiede un controllo di sicurezza. Sulla scheda, **Benvenuto LinkedIn** indica che serve il tuo intervento e ne spiega il motivo. Sono disponibili anche **Metti in pausa** e **Ferma**.

La chiave avvia la sequenza per una persona con lo strumento `start_linkedin_welcome`, fornendo `name` e `linkedin_url`.

## Sequenze LinkedIn

Non è ancora disponibile su tutte le Machine. Dove è disponibile, il messaggio di benvenuto LinkedIn qui sopra diventa una delle tue sequenze, con i relativi testi, le persone e le approvazioni già impostati. Una sequenza invia in automatico a ogni persona che aggiungi i passaggi che hai approvato, rispettando i limiti.

Sulla scheda LinkedIn in **Connessioni**, apri **Sequenze LinkedIn**. Quando è chiusa, indica quante sequenze sono attive o in pausa e quando è previsto il prossimo invio. Si apre automaticamente quando serve il tuo intervento. Altrimenti, rimane nello stato in cui l’hai lasciata.

Premi **Nuova sequenza** e scegli uno dei tre modelli:

- **Invia messaggi alle connessioni esistenti (2 messaggi)**: un messaggio, seguito da un secondo più tardi.
- **Invia una richiesta di connessione o un messaggio, ringrazia quando accettano**: se siete connessi, invia un messaggio. Altrimenti, invia una richiesta di connessione con una nota e un ringraziamento entro un’ora dall’accettazione.
- **Dai il benvenuto ai nuovi iscritti**: il messaggio di benvenuto LinkedIn.

Ogni passaggio è un invito, una richiesta di connessione con una nota facoltativa oppure un messaggio. Può essere inviato a chiunque, solo alle persone con cui sei connesso o solo a quelle con cui non sei connesso. Può partire subito, dopo alcuni minuti, ore o giorni dal passaggio precedente, oppure dopo che la persona accetta. Puoi aggiungere, rimuovere e riordinare i passaggi.

Inserisci `first_name`, `name`, `company` o `personal_line` tra parentesi graffe per sostituire i campi. Se non è noto il valore di un campo per una persona, la persona viene saltata e nell’elenco ne trovi il motivo.

Premi **Approva e attiva**. Prima la sequenza viene salvata. Se qualcosa ne impedisce l’attivazione, la finestra indica cosa correggere nel campo interessato e i testi restano salvati. I segnaposto devono avere le parentesi graffe: `first_name` senza parentesi verrebbe inviato come parola, quindi non è accettato. Se chiudi la finestra con modifiche non salvate, ti viene chiesto se vuoi proseguire.

Se modifichi un testo o un passaggio, la sequenza viene messa in pausa fino a una nuova approvazione.

Non puoi impostare un limite superiore a quello del tuo account. Per aumentarlo, usa **Limiti** sulla scheda LinkedIn.

In **Persone**, premi **Aggiungi persone** e incolla i link ai profili LinkedIn, uno per riga, oppure **Carica un CSV** con un link, un nome e un’azienda per riga. Puoi aggiungerne fino a 500 alla volta. Nell’elenco trovi il passaggio e lo stato di ogni persona. **Ferma** termina la sequenza per una persona, mentre **Rimuovi** la toglie dall’elenco.

La sequenza per una persona si interrompe se ti scrive, se ha già ricevuto un invito, se il profilo non viene trovato, se il nome sul profilo è diverso o se premi **Ferma**.

Una forma abbreviata del nome conta come lo stesso nome, per esempio Alex per Alexander o Bob per Robert. Nei messaggi viene usato il nome con cui hai aggiunto la persona. Se la sequenza si è fermata perché il nome sul profilo è diverso, aggiungi di nuovo la persona usando il nome del profilo. La sequenza riprende dal punto in cui si era fermata e i messaggi già inviati non vengono reinviati.

### Una frase personalizzata

Inserisci `personal_line` tra parentesi graffe in una nota d’invito o in un messaggio per scrivere una frase diversa per ogni persona. Sotto la nota, la finestra mostra quanti caratteri restano.

La frase viene scritta da chi aggiunge la persona: tu, in un CSV con l’intestazione `link,name,company,personal_line`, oppure una chiave, per ogni persona. Approvi una sola volta i testi che la circondano. La frase viene inviata così com’è, senza un’approvazione separata.

In **Persone** trovi i messaggi di ogni persona come verranno inviati, con la sua frase in grassetto. Per prima compare la persona per cui serve una frase, poi quella successiva. Più sotto, premi **Mostra i messaggi**. **Modifica testo** cambia la frase fino al suo invio, senza interrompere la sequenza. **Ferma** interrompe la sequenza per quella persona. Se manca una frase, la persona viene saltata: premi **Scrivi una frase** per farla proseguire. In Attività trovi i messaggi inviati.

La frase deve essere un’unica riga di testo semplice, di massimo 300 caratteri, senza segnaposto né link. In una nota d’invito, insieme al resto del testo deve rientrare nei 200 caratteri consentiti da LinkedIn. Questo limite viene controllato quando aggiungi la frase.

### Limiti e orari di invio

I **Limiti** nell’elenco Sequenze valgono per l’intero account LinkedIn, per tutte le sequenze. Anche le risposte dalla Posta in arrivo rientrano nei limiti:

- Richieste di connessione: 20 al giorno, 5 all’ora
- Messaggi: 50 al giorno, 10 all’ora

Ogni sequenza ha anche un limite giornaliero e orario per le nuove persone, che non può superare quello dell’account.

Una sequenza invia i messaggi durante il suo orario di invio, che per impostazione predefinita corrisponde al tuo orario di lavoro, ma puoi sceglierne un altro. Gli invii sono distribuiti uniformemente, per evitare raffiche. Anche un passaggio impostato per l’invio immediato aspetta l’orario di invio: al di fuori di quell’orario, accanto alla persona compare "Invio alle 09:00". Se viene superato un limite, compare "In attesa del limite orario" o "In attesa del limite di domani". Nessun invio viene eliminato. Ogni sequenza mostra il prossimo invio programmato.

### Aggiungere persone con la tua chiave API

Zapier, Make o un tuo script possono aggiungere persone con una chiave di lettura e modifica. Creane una in **Impostazioni**, **App**, selezionala in **Aggiungi persone con la tua chiave API** nella sequenza e approva di nuovo. Poi invia una richiesta per ogni persona:

- `POST` all’indirizzo `/mcp` della tua Machine, con l’intestazione `Authorization: Bearer` e la tua chiave, e `Content-Type: application/json`.
- Il corpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` e `personal_line` sono facoltativi. Ometti `personal_line` se i testi non lo usano. Se invece lo usano, le persone senza questo valore vengono saltate e la risposta lo indica.
- Aggiungere una persona due volte non cambia nulla, nemmeno la sua frase.
- Una chiave può aggiungere fino a 500 persone al giorno. Le persone già presenti non vengono conteggiate. Superato il limite, la risposta indica quando sarà possibile riprovare.

`list_linkedin_sequences` restituisce i nomi delle tue sequenze e `needs_personal_line` restituisce quelli di una sequenza i cui testi lo usano. Anche un’IA connessa in Chiedi può usare gli stessi due strumenti.

## Collegare LinkedIn

1. Nella dashboard, apri **Connessioni**, poi **Chat**, e scegli LinkedIn.
2. Scegli **Lavoro** (con la relativa azienda) o **Personale**, poi premi **Collega**.
3. Premi **Accedi a LinkedIn** e accedi nel browser della tua Machine. La connessione viene completata automaticamente.

Se usi una Machine ospitata, puoi anche andare alla pagina di configurazione su app.themachine.computer/setup: apri **Altre fonti**, scegli LinkedIn e accedi quando richiesto, poi premi **Collega**. Sul tuo computer, `assistant connect linkedin` esegue la stessa operazione dal terminale.

Un secondo account LinkedIn usa un browser separato. Se LinkedIn disconnette la tua Machine, consulta [Disconnessione da un sito](signed-out.md).

## Se LinkedIn chiede un codice

La prima volta che la tua Machine accede, LinkedIn spesso invia un codice via email. Inseriscilo nella finestra di accesso sotto **Codice** e premi **Accedi**. La pagina resta aperta mentre inserisci il codice.

Se LinkedIn torna all’inizio o non succede nulla per due minuti, aspetta un minuto e premi **Riprova**. Se LinkedIn mostra una verifica antirobot, completala nel browser della tua Machine.

## Rimuovere LinkedIn

- Nella dashboard: apri **Connessioni**, seleziona LinkedIn, poi **Dettagli** e **Disconnetti**. La lettura si interrompe. I dati già importati restano.
- Se usi una Machine ospitata, puoi anche premere **Rimuovi** accanto a LinkedIn nella pagina di configurazione.

## Disconnettere la Machine da LinkedIn

In LinkedIn, apri Impostazioni, Accesso e sicurezza, Dove hai effettuato l’accesso, poi disconnetti la sessione del browser della tua Machine.
