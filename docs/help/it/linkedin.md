---
title: LinkedIn
area: connections
summary: I tuoi messaggi LinkedIn, letti nel browser della tua Machine connesso al tuo account. Le risposte partono solo dopo la tua approvazione.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 0a794613ad97357f
---
## Cosa legge

I tuoi messaggi LinkedIn. La tua Machine li legge ogni tanto, durante le ore di veglia, nel suo browser connesso al tuo account. Non segna nulla come letto. Include anche le risposte nelle conversazioni che hai archiviato e le richieste di messaggi, ma non lo spam.

I file, le foto, le GIF, i video e i messaggi vocali compaiono sotto il messaggio in [Posta in arrivo](inbox.md) e nelle attività. Tocca un allegato per aprire la conversazione su LinkedIn. Le revisioni e le IA collegate possono vedere cosa era allegato. La tua Machine non scarica gli allegati.

Quando LinkedIn fornisce il nome e le dimensioni dei file, questi vengono mostrati. I post condivisi, i profili e i messaggi inoltrati sono contrassegnati con il titolo, se LinkedIn lo include.

Se la tua Machine riceve prima un messaggio LinkedIn tramite le [Notifiche Android](android.md), può controllare LinkedIn prima durante le ore di veglia. Fa al massimo un controllo aggiuntivo ogni cinque minuti per connessione. Se il browser è occupato, riprova poco dopo. L’intero messaggio sostituisce l’anteprima in [Posta in arrivo](inbox.md).

In [Posta in arrivo](inbox.md), **Visualizzato** indica l’ultimo messaggio che LinkedIn segnala come letto. La Machine usa solo le conferme di lettura che LinkedIn le fornisce durante la sincronizzazione abituale. Se LinkedIn non condivide una conferma, l’indicatore **Visualizzato** non compare.

## Ruoli e aziende

La tua Machine aggiorna anche i ruoli e le aziende dei tuoi contatti LinkedIn già presenti nel tuo Graph, prendendo i dati dall’elenco Connessioni. Non apre i loro profili e non aggiunge nuove persone. Quando cambia il ruolo o l’azienda di una persona, la sua cronologia lo segnala, ad esempio: «Ora Head of Sales presso Acme, prima Sales Lead presso Acme».

Il ruolo viene preso dal titolo del profilo, ad esempio «Head of Sales presso Acme» o «VP Sales and Strategy», mai da uno slogan. La persona viene identificata tramite il link al suo profilo oppure tramite nome e azienda. Se non c’è un’azienda da confrontare, basta un nome completo che appartenga a una sola persona nel tuo Graph. Nella sua pagina viene mostrato anche da quando siete in contatto.

La lettura è molto lenta: una pagina alla volta, a distanza di alcuni minuti, poche decine di pagine al giorno e solo durante il giorno. Per circa 3.000 contatti servono all’incirca quattro giorni. Se LinkedIn si oppone, la lettura si interrompe fino al giorno successivo.

## Cosa può inviare

Una risposta in [Posta in arrivo](inbox.md) o un messaggio che approvi da un’attività. La risposta parte quando premi **Invia**, sia da Posta in arrivo sia da un’attività. Le risposte vengono inviate in ordine usando il browser della tua Machine connesso al tuo account. Le risposte possono riutilizzare una scheda in background mentre la tua Machine legge i messaggi meno recenti. Se LinkedIn non conferma una risposta, la tua Machine controlla che sia stata inviata senza inviarla di nuovo.

Quando una bozza è indirizzata a un profilo, l’anteprima di invio rimanda al nome pubblico del destinatario oppure mostra **Profilo LinkedIn** se il nome non è noto.

Il messaggio di benvenuto LinkedIn qui sotto segue la propria pianificazione dopo che ne hai approvato i testi.

LinkedIn non offre un modo ufficiale per farlo. Leggere i messaggi e inviare occasionalmente un messaggio che hai approvato difficilmente causerà problemi; gli invii di massa o automatizzati possono portare al blocco dell’account.

Le reazioni vengono mostrate sul messaggio a cui si riferiscono. Passa il cursore su un messaggio o tienilo premuto per reagire dal tuo account LinkedIn collegato. Seleziona di nuovo la stessa emoji per rimuoverla.

## Benvenuto LinkedIn

La sequenza preimpostata **Dai il benvenuto ai nuovi iscritti** in **Sequenze LinkedIn** dà il benvenuto alle persone aggiunte da un tuo contatto, come una fase di iscrizione in Zapier: una richiesta di connessione con una nota, poi un messaggio 2 ore dopo che accettano e un altro 3 giorni più tardi.

Per configurarla, usa **Dai il benvenuto ai nuovi iscritti** in **Sequenze LinkedIn**. Se le sequenze sono disattivate, usa il messaggio di benvenuto autonomo:

1. Nella scheda LinkedIn in **Connessioni**, apri **Benvenuto LinkedIn** e premi **Configura**.
2. Scrivi la nota e i due messaggi. Inserisci `first_name` tra parentesi graffe in uno qualsiasi dei tre campi per aggiungere il nome della persona. Il contatore della nota ne stima la lunghezza usando un nome lungo.
3. Imposta il limite giornaliero di inviti. In **Aggiunge persone**, seleziona la chiave che aggiunge le persone. Se non hai una chiave di lettura e modifica, segui **Aggiungi una chiave** in **Impostazioni**, **App**.
4. Premi **Approva e attiva**.

Da quel momento invia i messaggi in automatico durante il tuo orario di lavoro. Salta le persone con cui sei già in contatto o a cui hai già inviato un invito e interrompe l’invio a una persona quando ti scrive o il suo profilo mostra un altro nome. Ogni invito e messaggio compare in Attività.

Se modifichi un testo, la sequenza si mette in pausa finché non la approvi di nuovo. Anche un’attenta supervisione può metterla in pausa, così come la disconnessione della tua Machine da LinkedIn o una richiesta di controllo di sicurezza. In quel caso, **Benvenuto LinkedIn** nella scheda indica che serve il tuo intervento e ne spiega il motivo. Sono disponibili anche **Metti in pausa** e **Ferma**.

La chiave avvia la sequenza per una persona usando lo strumento `start_linkedin_welcome` e fornendogli `name` e `linkedin_url`.

## Sequenze LinkedIn

Le sequenze LinkedIn sono disponibili quando colleghi LinkedIn. Ogni nuova sequenza rimane disattivata finché non la approvi. Se hai già configurato il messaggio di benvenuto, ne mantiene i testi, le persone e l’approvazione.

Nella scheda LinkedIn in **Connessioni**, apri **Sequenze LinkedIn**. Quando è chiusa, mostra quante sequenze sono attive o in pausa e quando è previsto il prossimo invio. Si apre automaticamente quando una sequenza richiede il tuo intervento; altrimenti resta com’era.

Premi **Nuova sequenza** e scegli una delle tre opzioni:

- **Invia messaggi alle connessioni esistenti (2 messaggi)**: un messaggio e poi un secondo più tardi.
- **Invia una richiesta di connessione o un messaggio, ringrazia quando accettano**: un passaggio **Messaggio o invito** e un ringraziamento entro un’ora dall’accettazione.
- **Dai il benvenuto ai nuovi iscritti**: il messaggio di benvenuto LinkedIn.

Ogni passaggio consiste in un invito, una richiesta di connessione con una nota facoltativa oppure un messaggio. Un passaggio **Messaggio o invito** ha un solo testo: viene inviato come messaggio a chi è già in contatto con te e come nota della richiesta di connessione a chiunque altro. Per questo, il contatore sotto al testo mostra lo spazio disponibile per la nota. La scelta viene fatta al momento dell’invio: chi nel frattempo ha stabilito una connessione con te riceve il messaggio.

Un passaggio impostato per l’invio dopo che la persona accetta segue naturalmente la richiesta. Ogni altro passaggio può essere inviato a chiunque, solo a chi è già in contatto con te oppure solo a chi non lo è. Puoi impostarlo per l’invio immediato, dopo alcuni minuti, ore o giorni dal passaggio precedente oppure dopo che la persona accetta. Aggiungi, rimuovi e riordina i passaggi.

Inserisci `first_name`, `name`, `company` o `personal_line` tra parentesi graffe per compilare i campi. Le persone per cui non è noto uno dei valori vengono saltate e il motivo compare nell’elenco.

Premi **Approva e attiva**. La sequenza viene salvata prima. Se qualcosa impedisce di attivarla, la finestra indica cosa correggere e in quale campo. I testi restano salvati. I segnaposto devono avere le parentesi graffe: `first_name` senza parentesi verrebbe inviato come parola, quindi non è accettato. Se chiudi la finestra con modifiche non salvate, ti verrà chiesto se vuoi continuare.

Se modifichi un testo o un passaggio, la sequenza si mette in pausa finché non la approvi di nuovo.

Un limite superiore a quello del tuo account non viene accettato. Aumentalo prima usando **Limiti** nella scheda LinkedIn.

In **Persone**, premi **Aggiungi persone** e incolla i link ai profili LinkedIn, uno per riga, oppure usa **Carica un CSV** con un link, un nome e un’azienda per riga. Puoi aggiungere fino a 500 persone alla volta. L’elenco mostra il passaggio e lo stato di ogni persona. **Ferma** interrompe la sequenza per una persona, mentre **Rimuovi** la elimina.

L’elenco indica quando un passaggio è stato saltato perché la condizione non era soddisfatta, ad esempio «Passaggio 1 saltato: non in contatto». Non è stato inviato nulla. Se una persona viene aggiunta senza il testo personalizzato richiesto dai suoi messaggi, compare subito **Nessun testo personalizzato: aggiungine uno per inviare**.

La sequenza per una persona si interrompe se ti scrive, se le hai già inviato un invito, se il profilo non viene trovato, se il profilo mostra un altro nome o se premi **Ferma**.

Una forma abbreviata del nome conta come lo stesso nome, ad esempio Alex per Alexander o Bob per Robert. I messaggi usano il nome con cui hai aggiunto la persona. Se la sequenza si è interrotta perché il profilo mostra un altro nome, aggiungila di nuovo usando il nome che compare sul profilo. La sequenza riprende dal punto in cui si era interrotta e i messaggi già inviati non vengono inviati di nuovo.

### Una frase personalizzata

Inserisci `personal_line` tra parentesi graffe in una nota di invito o in un messaggio per scrivere un testo diverso per ogni persona. Sotto la nota, la finestra mostra quanti caratteri restano disponibili.

Chi aggiunge la persona scrive la frase: tu, in un CSV con l’intestazione `link,name,company,personal_line`, oppure una chiave, insieme a ogni persona. Approvi una sola volta i testi che la circondano. La frase viene inviata così com’è, senza un’approvazione separata.

**Persone** mostra i messaggi di ogni persona come verranno inviati, con la frase in grassetto: prima quelli per cui serve una frase, poi gli altri. Più in basso, premi **Mostra i messaggi**. **Modifica testo** ti permette di cambiarlo finché non viene inviato, senza interrompere la sequenza. **Ferma** interrompe la sequenza per quella persona. Chi non ha una frase viene saltato: premi **Scrivi una frase** per continuare. Attività mostra cosa è stato inviato.

La frase deve essere una singola riga di testo semplice, di massimo 300 caratteri, senza segnaposto o link. In una nota di invito deve rientrare nei 200 caratteri consentiti da LinkedIn insieme al resto del testo. Il controllo avviene quando la aggiungi.

### Limiti e orari di invio

**Limiti** nell’elenco delle sequenze si applica a tutto il tuo account LinkedIn, per tutte le sequenze. Anche le risposte da Posta in arrivo rientrano nei limiti:

- Richieste di connessione: 20 al giorno, 5 all’ora
- Messaggi: 50 al giorno, 10 all’ora

Ogni sequenza ha anche un limite giornaliero e orario per le nuove persone, che non può superare quello dell’account.

La sequenza distribuisce gli invii nell’orario di invio, che corrisponde al tuo orario di lavoro, a meno che tu non ne scelga un altro. Anche un passaggio impostato per l’invio immediato deve aspettare gli orari e i limiti previsti. Ogni sequenza mostra il prossimo invio programmato.

In **Persone**, solo la persona che sta per ricevere il prossimo messaggio mostra «Invio alle». Per le persone successive viene mostrata una stima, arrotondata a intervalli di cinque minuti per oggi o domani e al solo giorno della settimana per le date più lontane. Le stime possono cambiare quando le persone rispondono o accettano, oppure quando altri invii usano i limiti dell’account. Non viene mostrata una stima per chi deve ancora aggiungere una frase, è in attesa di un’accettazione o ha una data troppo lontana.

### Aggiungere persone con la tua chiave API

Zapier, Make o uno script che hai creato possono aggiungere persone con una chiave di lettura e modifica. Nella sequenza, in **Chi può aggiungere persone**, premi **Nuova chiave**. Viene creata una chiave di lettura e modifica, con il nome della sequenza e valida per un anno, e viene selezionata. Copia subito la chiave: viene mostrata una sola volta. Salva oppure approva di nuovo se la sequenza è attiva. Una chiave creata in **Impostazioni**, **App** compare nello stesso elenco. Poi invia una richiesta per ogni persona:

- `POST` all’indirizzo `/mcp` della tua Machine, con l’intestazione `Authorization: Bearer` e la tua chiave, e `Content-Type: application/json`.
- Il corpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` e `personal_line` sono facoltativi. Ometti `personal_line` se i testi non lo usano. Se invece lo usano, le persone per cui non è disponibile vengono saltate e la risposta lo indica.
- Aggiungere due volte la stessa persona non cambia nulla, nemmeno la sua frase.
- Una chiave può aggiungere fino a 500 persone al giorno. Le persone già presenti non vengono conteggiate. Superato il limite, la risposta indica quando sarà possibile riprovare.

`list_linkedin_sequences` restituisce i nomi delle tue sequenze e `needs_personal_line` restituisce quelli di una sequenza i cui testi lo usano. Anche un’IA collegata può usare gli stessi due strumenti da Chiedi. Le IA collegate con accesso di lettura e modifica, come ChatGPT o Claude, compaiono anche in **Chi può aggiungere persone**. Se sono selezionate, possono aggiungere persone allo stesso modo.

## Collegare LinkedIn

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli LinkedIn.
2. Scegli **Lavoro** (con la relativa azienda) o **Personale**, poi premi **Collega**.
3. Premi **Accedi a LinkedIn** e accedi nel browser della tua Machine. Una volta effettuato l’accesso, la connessione viene stabilita automaticamente.

Se usi una Machine ospitata, puoi anche visitare la pagina di configurazione su app.themachine.computer/setup: vai a **Altre fonti**, apri LinkedIn, accedi quando richiesto e premi **Collega**. Sul tuo computer, `assistant connect linkedin` esegue la stessa operazione da terminale.

Un secondo account LinkedIn usa un browser separato. Se LinkedIn disconnette la tua Machine, consulta [Disconnessione da un sito](signed-out.md).

## Se LinkedIn chiede un codice

La prima volta che la tua Machine accede, LinkedIn spesso invia un codice via email. Inseriscilo nella finestra di accesso, in **Codice**, poi premi **Accedi**. La pagina non cambia mentre inserisci il codice.

Se LinkedIn torna alla pagina iniziale o non succede nulla per due minuti, aspetta un minuto e premi **Riprova**. Se LinkedIn mostra un controllo antirobot, completalo nel browser della tua Machine.

## Rimuovere LinkedIn

- Nella dashboard: apri **Connessioni**, poi LinkedIn, **Dettagli** e **Disconnetti**. La lettura si interrompe, ma i dati già importati restano.
- Se usi una Machine ospitata, puoi anche premere **Rimuovi** accanto a LinkedIn nella pagina di configurazione.

## Disconnettere la sessione da LinkedIn

Su LinkedIn, apri Impostazioni, Accesso e sicurezza, Dove hai effettuato l’accesso, quindi disconnetti la sessione del browser della tua Machine.
