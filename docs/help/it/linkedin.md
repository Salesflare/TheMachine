---
title: LinkedIn
area: connections
summary: I messaggi LinkedIn, letti dal browser della tua Machine con il tuo account. Le risposte partono solo dopo la tua approvazione.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: d1de85cbbf8f6f49
---
## Cosa legge

I tuoi messaggi LinkedIn. La tua Machine li legge di tanto in tanto, durante le ore di veglia, dal suo browser con il tuo account. Non li segna come letti. Riceve anche le risposte alle conversazioni che hai archiviato e le richieste di messaggio; lo spam resta escluso.

Se la tua Machine riceve prima un messaggio LinkedIn tramite le [Notifiche Android](android.md), può controllare LinkedIn più spesso durante le ore di veglia. Aggiunge al massimo un controllo ogni cinque minuti per connessione. Se il browser è occupato, riprova poco dopo. Il messaggio completo sostituisce l’anteprima nella [Posta in arrivo](inbox.md).

Nella [Posta in arrivo](inbox.md), **Visualizzato** indica l’ultimo messaggio che LinkedIn segnala come letto. La tua Machine usa solo le ricevute che LinkedIn le fornisce durante la normale sincronizzazione. Se LinkedIn non condivide una ricevuta, non compare l’indicatore **Visualizzato**.

## Ruoli e aziende

Aggiorna anche i ruoli e le aziende delle tue connessioni LinkedIn già presenti nel tuo Graph, usando la tua lista di Connessioni. Non apre i loro profili né aggiunge nuove persone. Quando cambia il ruolo o l’azienda di qualcuno, lo trovi nella sua cronologia, per esempio «Ora responsabile vendite presso Acme, prima responsabile commerciale presso Acme».

Il ruolo si basa sul titolo del profilo, per esempio «Responsabile vendite presso Acme» o «Vicepresidente vendite e strategia», mai su uno slogan. La persona viene identificata tramite il link al profilo oppure nome e azienda. Se non c’è un’azienda con cui confrontarlo, basta che una sola persona nel tuo Graph abbia quel nome completo. Nella pagina trovi anche da quando siete connessi.

La lettura è molto lenta: una pagina alla volta, a distanza di alcuni minuti, qualche decina di pagine al giorno e solo di giorno. Per circa 3.000 connessioni ci vogliono quattro giorni. Se LinkedIn blocca l’accesso, la lettura si interrompe fino al giorno dopo.

## Cosa può inviare

Una risposta dalla [Posta in arrivo](inbox.md) o un messaggio che approvi da un’attività. La risposta parte quando premi **Invia**, dalla Posta in arrivo o da un’attività, e viene inviata in ordine usando il browser della tua Machine con il tuo account. Mentre la tua Machine legge i messaggi più vecchi, le risposte possono riutilizzare una scheda in background. Se LinkedIn non conferma una risposta, la tua Machine verifica che sia stata inviata senza inviarla di nuovo.

Quando una bozza è indirizzata a un profilo, l’anteprima d’invio include un link al nome utente pubblico del destinatario oppure mostra **Profilo LinkedIn** se il nome utente non è noto.

Il **Benvenuto LinkedIn** qui sotto segue il suo programma dopo che ne approvi i testi.

LinkedIn non offre un modo ufficiale per farlo. Leggere e inviare ogni tanto un messaggio che hai approvato difficilmente causerà problemi; l’invio massivo o automatico può portare al blocco dell’account.

Le reazioni compaiono sul messaggio a cui si riferiscono. Passa il cursore sul messaggio o tienilo premuto per reagire dal tuo account LinkedIn collegato. Scegli di nuovo la stessa emoji per rimuoverla.

## Benvenuto LinkedIn

Non è ancora disponibile su tutte le Machine. Dà il benvenuto alle persone aggiunte da una tua connessione, come una fase di iscrizione in Zapier: prima una richiesta di connessione con una nota, poi un messaggio due ore dopo l’accettazione e un altro tre giorni dopo.

1. Sulla scheda LinkedIn in **Connessioni**, apri **Benvenuto LinkedIn** e premi **Configura**.
2. Scrivi la nota e i due messaggi. Inserisci `first_name` tra parentesi graffe in una qualsiasi delle tre caselle per aggiungere il nome della persona. Il contatore della nota ne stima la lunghezza usando un nome lungo.
3. Imposta il limite giornaliero di inviti. In **Aggiunge persone**, scegli la chiave che aggiunge le persone. Se non hai una chiave di lettura e modifica, segui **Aggiungi una chiave** in **Impostazioni**, **App**.
4. Premi **Approva e attiva**.

Da quel momento, invia i messaggi automaticamente durante il tuo orario di lavoro. Salta le persone con cui sei già connesso o a cui hai già inviato un invito, e si ferma se una persona ti scrive o se il suo profilo ha un altro nome. Ogni invito e messaggio compare in Attività.

Se modifichi un testo, la sequenza viene messa in pausa finché non la approvi di nuovo. Si mette in pausa anche se fai attenzione, se LinkedIn disconnette la tua Machine o se chiede un controllo di sicurezza: sulla scheda, **Benvenuto LinkedIn** indica che serve il tuo intervento e spiega perché. Sono disponibili anche **Metti in pausa** e **Ferma**.

La chiave avvia la sequenza per qualcuno usando lo strumento `start_linkedin_welcome` e fornendo `name` e `linkedin_url`.

## Sequenze LinkedIn

Non è ancora disponibile su tutte le Machine. Dove è disponibile, il Benvenuto LinkedIn qui sopra diventa una delle tue sequenze, con i testi, le persone e l’approvazione che aveva già. Una sequenza invia automaticamente a ogni persona che aggiungi i passaggi che hai approvato, rispettando i limiti impostati.

Sulla scheda LinkedIn in **Connessioni**, apri **Sequenze LinkedIn**. Quando è chiusa, indica quante sequenze sono attive o in pausa e quando è previsto il prossimo invio. Si apre automaticamente quando serve il tuo intervento; altrimenti resta nello stato in cui l’hai lasciata.

Premi **Nuova sequenza** e scegli uno dei tre modelli:

- **Invia messaggi alle connessioni esistenti (2 messaggi)**: un messaggio, seguito da un secondo più tardi.
- **Invia una richiesta di connessione o un messaggio, ringrazia quando accettano**: un passaggio **Messaggio o invito**, seguito da un ringraziamento entro un’ora dall’accettazione.
- **Dai il benvenuto ai nuovi iscritti**: il Benvenuto LinkedIn.

Ogni passaggio è un invito, una richiesta di connessione con una nota facoltativa oppure un messaggio. Il passaggio **Messaggio o invito** ha un solo testo: viene inviato come messaggio a chi è già una tua connessione e come nota della richiesta di connessione a chiunque altro. Per questo, il contatore sottostante mostra lo spazio disponibile per la nota. La scelta viene fatta al momento dell’invio: chi si è connesso con te mentre aspettava riceve il messaggio.

Un passaggio successivo all’accettazione viene eseguito in modo naturale. Per ogni altro passaggio, scegli se inviarlo a chiunque, solo alle persone con cui sei connesso o solo a quelle con cui non sei connesso. Puoi anche scegliere se inviarlo subito, dopo alcuni minuti, ore o giorni dal passaggio precedente oppure dopo l’accettazione. Aggiungi, rimuovi e riordina i passaggi.

Inserisci `first_name`, `name`, `company` o `personal_line` tra parentesi graffe per aggiungere questi dati. Se un dato non è disponibile per una persona, la persona viene saltata e il motivo compare nella lista.

Premi **Approva e attiva**. La sequenza viene salvata per prima cosa. Se qualcosa ne impedisce l’attivazione, la finestra indica cosa correggere e in quale campo. I testi restano salvati. I segnaposto devono avere le parentesi graffe: `first_name` senza parentesi verrebbe inviato come parola, quindi non è accettato. Se chiudi la finestra con modifiche non salvate, ti viene chiesta conferma.

Se modifichi un testo o un passaggio, la sequenza viene messa in pausa finché non la approvi di nuovo.

Non puoi impostare un limite superiore a quello del tuo account. Per aumentarlo, prima usa **Limiti** sulla scheda LinkedIn.

In **Persone**, premi **Aggiungi persone** e incolla i link ai profili LinkedIn, uno per riga, oppure **Carica un CSV** con un link, un nome e un’azienda per riga. Puoi aggiungere fino a 500 persone alla volta. La lista mostra il passaggio e lo stato di ciascuna persona. **Ferma** interrompe la sequenza per una persona; **Rimuovi** la elimina.

La lista indica quando un passaggio è stato saltato perché la sua condizione non era soddisfatta, per esempio «Passaggio 1 saltato: non connesso». In quel caso, non è stato inviato nulla. Se una persona viene aggiunta senza il testo personalizzato richiesto dai messaggi, compare subito **Nessun testo personalizzato: aggiungine uno per inviare**.

La sequenza si interrompe per una persona se ti scrive, se ha già ricevuto un invito, se il profilo non viene trovato, se il profilo ha un altro nome o se premi **Ferma**.

Una forma abbreviata del nome vale come lo stesso nome, per esempio Alex per Alexander o Bob per Robert. I messaggi usano il nome con cui la persona è stata aggiunta. Se la sequenza si è interrotta perché il profilo ha un altro nome, aggiungi di nuovo la persona usando il nome indicato nel profilo. La sequenza riprende da dove si era interrotta e non reinvia i messaggi già inviati.

### Una frase personalizzata

Inserisci `personal_line` tra parentesi graffe in una nota d’invito o in un messaggio per personalizzarlo per ogni persona. Sotto la nota, la finestra mostra quanti caratteri restano disponibili.

Chi aggiunge la persona scrive la frase: tu, in un CSV con l’intestazione `link,name,company,personal_line`, oppure una chiave, insieme a ogni persona. Approvi una volta i testi che la circondano. La frase viene inviata così com’è, senza un’approvazione separata.

In **Persone** trovi i messaggi di ogni persona come verranno inviati, con la frase personalizzata in grassetto: prima chi ne ha bisogno, poi chi segue. Più in basso, premi **Mostra i messaggi**. **Modifica testo** ti permette di cambiarla fino all’invio, mentre la sequenza continua. **Ferma** interrompe la sequenza per quella persona. Se una persona non ha una frase, viene saltata: premi **Scrivi una frase** per farla proseguire. In Attività trovi i messaggi inviati.

La frase deve essere una sola riga di testo semplice, al massimo 300 caratteri, senza segnaposto né link. In una nota d’invito deve rientrare nei 200 caratteri consentiti da LinkedIn insieme al resto del testo. Il limite viene verificato quando la aggiungi.

### Limiti e orari di invio

I **Limiti** nella lista delle sequenze valgono per tutto il tuo account LinkedIn, per tutte le sequenze. Sono incluse anche le risposte dalla Posta in arrivo:

- Richieste di connessione: 20 al giorno, 5 all’ora
- Messaggi: 50 al giorno, 10 all’ora

Ogni sequenza ha anche un limite giornaliero e orario per le nuove persone, che non può superare quello dell’account.

La sequenza invia i messaggi durante i suoi orari di invio: il tuo orario di lavoro, a meno che tu non ne scelga un altro. Gli invii sono distribuiti in modo uniforme, così non partono tutti insieme. Anche un passaggio impostato per partire subito aspetta l’orario previsto: al di fuori di questi orari, per una persona compare «Invio alle 09:00». Se viene superato un limite, compare «In attesa del limite orario» o «In attesa del limite di domani». Non viene tralasciato nulla. Ogni sequenza mostra il prossimo invio programmato.

### Aggiungere persone con la chiave API

Zapier, Make o uno script creato da te possono aggiungere persone con una chiave di lettura e modifica. Nella sequenza, in **Chi può aggiungere persone**, premi **Nuova chiave**. Viene creata una chiave di lettura e modifica con il nome della sequenza, valida per un anno e selezionata. Copia subito la chiave: viene mostrata una sola volta. Salva oppure, se la sequenza è attiva, approvala di nuovo. Anche le chiavi create in **Impostazioni**, **App** compaiono nella stessa lista. Poi invia una richiesta per ogni persona:

- `POST` all’indirizzo `/mcp` della tua Machine, con l’intestazione `Authorization: Bearer` e la tua chiave, e `Content-Type: application/json`.
- Il corpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` e `personal_line` sono facoltativi. Ometti `personal_line` se i testi non lo usano. Se invece lo usano, chi ne è sprovvisto viene saltato e la risposta lo indica.
- Aggiungere due volte la stessa persona non cambia nulla, nemmeno la sua frase.
- Una chiave può aggiungere fino a 500 persone al giorno. Chi è già nella sequenza non viene conteggiato. Superato il limite, la risposta indica quando sarà possibile riprovare.

`list_linkedin_sequences` restituisce i nomi delle tue sequenze, mentre `needs_personal_line` restituisce il nome di una sequenza che usa quel dato nei suoi testi. Anche un’IA connessa in Chiedi può usare gli stessi due strumenti. Le IA connesse con accesso di lettura e modifica, come ChatGPT o Claude, compaiono anche in **Chi può aggiungere persone**: se selezionate, possono aggiungere persone allo stesso modo.

## Collegarla

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli LinkedIn.
2. Scegli **Lavoro** (con la relativa azienda) oppure **Personale**, poi premi **Collega**.
3. Premi **Accedi a LinkedIn** e accedi dal browser della tua Machine. La connessione si attiva automaticamente dopo l’accesso.

Se usi una Machine ospitata, puoi anche andare alla pagina di configurazione su app.themachine.computer/setup: apri **Altre fonti**, seleziona LinkedIn, accedi quando richiesto e premi **Collega**. Sul tuo computer, `assistant connect linkedin` fa lo stesso da terminale.

Un secondo account LinkedIn ha un browser dedicato. Se LinkedIn disconnette la tua Machine, consulta [Disconnessione da un sito](signed-out.md).

## Se LinkedIn chiede un codice

La prima volta che la tua Machine accede, spesso LinkedIn invia un codice via email. Inseriscilo nella finestra di accesso, sotto **Codice**, e premi **Accedi**. La pagina resta aperta mentre scrivi.

Se LinkedIn torna alla schermata iniziale o non succede nulla per due minuti, aspetta un minuto e premi **Riprova**. Se LinkedIn mostra un controllo per verificare che non sei un robot, completalo nel browser della tua Machine.

## Rimuoverla

- Dalla dashboard: apri **Connessioni**, seleziona LinkedIn, premi **Dettagli** e poi **Disconnetti**. La lettura si interrompe. I dati già importati restano.
- Se usi una Machine ospitata, puoi anche premere **Rimuovi** accanto a LinkedIn nella pagina di configurazione.

## Disconnetterla da LinkedIn

In LinkedIn, apri Impostazioni, Accesso e sicurezza, Dove hai effettuato l’accesso e disconnetti la sessione del browser della tua Machine.
