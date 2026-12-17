---
title: LinkedIn
area: connections
summary: I tuoi messaggi LinkedIn, letti nel browser della tua Machine, dove hai già effettuato l’accesso. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 43ca56f62af73100
---
## Cosa legge

I tuoi messaggi LinkedIn. La tua Machine li legge nel suo browser, dove hai effettuato l’accesso, di tanto in tanto durante le ore di veglia. Non segna nulla come letto. Ricevi anche le risposte nelle conversazioni che hai archiviato e i messaggi nelle richieste di contatto; lo spam resta escluso.

Se la tua Machine riceve prima un messaggio LinkedIn tramite le [Notifiche Android](android.md), può controllare LinkedIn più spesso durante le ore di veglia. Per ogni Connessione effettua al massimo un controllo aggiuntivo ogni cinque minuti. Se il browser è occupato, ci riprova poco dopo. Il messaggio completo sostituisce l’anteprima nella [Posta in arrivo](inbox.md).

Nella [Posta in arrivo](inbox.md), **Visualizzato** indica che LinkedIn segnala come letto l’ultimo messaggio. La Machine usa solo le conferme di lettura che LinkedIn le fornisce durante la sincronizzazione abituale. Se LinkedIn non fornisce una conferma, non compare l’indicatore **Visualizzato**.

## Ruoli e aziende

La Machine aggiorna anche i ruoli e le aziende delle tue Connessioni LinkedIn già presenti nel tuo Graph, usando l’elenco Connessioni. Non apre i loro profili e non aggiunge nuove persone. Quando cambia il ruolo o l’azienda di una persona, nella sua cronologia compare una nota, per esempio «Ora Head of Sales presso Acme, prima Sales Lead presso Acme».

Il ruolo viene ricavato dal titolo del profilo, per esempio «Head of Sales presso Acme» o «VP Sales and Strategy», mai da uno slogan. La persona viene identificata tramite il link al profilo oppure il nome e l’azienda. Se non c’è un’azienda con cui confrontare i dati, basta che nel tuo Graph ci sia una sola persona con quel nome completo. Nella pagina della persona trovi anche da quando siete in contatto.

La lettura è molto lenta: una pagina alla volta, a distanza di alcuni minuti, qualche decina di pagine al giorno e solo di giorno. Per circa 3.000 Connessioni servono all’incirca quattro giorni. Se LinkedIn oppone resistenza, la lettura si interrompe fino al giorno successivo.

## Cosa può inviare

Una risposta nella [Posta in arrivo](inbox.md) oppure un messaggio che approvi in un’attività. La risposta parte quando premi **Invia**, sia dalla Posta in arrivo sia da un’attività, e viene inviata in ordine dal browser della tua Machine, dove hai effettuato l’accesso. Mentre la tua Machine legge i messaggi meno recenti, le risposte possono riutilizzare una scheda in background. Se LinkedIn non conferma una risposta, la tua Machine controlla se è stata inviata senza inviarla di nuovo.

Quando una bozza è indirizzata a un profilo, l’anteprima dell’invio contiene un link al nome utente pubblico del destinatario oppure mostra **Profilo LinkedIn** se il nome utente non è noto.

Il Benvenuto LinkedIn qui sotto segue il proprio programma dopo che ne hai approvato i testi.

LinkedIn non offre un modo ufficiale per farlo. La lettura e l’invio occasionale di un messaggio che hai approvato difficilmente causano problemi; l’invio massivo o automatico può far bloccare un account.

Le reazioni compaiono sul messaggio a cui si riferiscono. Passa il cursore su un messaggio oppure tienilo premuto per reagire dal tuo account LinkedIn collegato. Scegli di nuovo la stessa emoji per rimuoverla.

## Benvenuto LinkedIn

La sequenza preimpostata **Dai il benvenuto ai nuovi iscritti** in **Sequenze LinkedIn** dà il benvenuto alle persone aggiunte da una tua Connessione, come una fase di iscrizione in Zapier: una richiesta di connessione con una nota, poi un messaggio 2 ore dopo che viene accettata e un altro 3 giorni dopo.

Per configurarla, usa **Dai il benvenuto ai nuovi iscritti** in **Sequenze LinkedIn**. Se le sequenze sono disattivate, usa il benvenuto autonomo:

1. Sulla scheda LinkedIn in **Connessioni**, apri **Benvenuto LinkedIn** e premi **Configura**.
2. Scrivi la nota e i due messaggi. Inserisci `first_name` tra parentesi graffe in una qualsiasi delle tre caselle per aggiungere il nome della persona. Il contatore della nota ne stima la lunghezza considerando un nome lungo.
3. Imposta il limite giornaliero di inviti. In **Aggiunge persone**, scegli la chiave che aggiunge persone. Se non hai una chiave Read & edit, segui **Aggiungi una chiave** in **Impostazioni**, **App**.
4. Premi **Approva e attiva**.

Da quel momento, i messaggi vengono inviati automaticamente durante il tuo orario di lavoro. La sequenza ignora le persone con cui sei già in contatto o a cui hai già inviato un invito e si interrompe per una persona se ti scrive o se sul suo profilo compare un altro nome. Ogni invito e messaggio compare in Attività.

Se modifichi un testo, la sequenza viene messa in pausa finché non la approvi di nuovo. Anche un tuo intervento la mette in pausa, così come il fatto che LinkedIn faccia uscire la tua Machine dall’account o chieda un controllo di sicurezza. In quel caso, **Benvenuto LinkedIn** sulla scheda indica che serve il tuo intervento e ne spiega il motivo. Puoi anche usare **Metti in pausa** e **Ferma**.

La chiave avvia la sequenza per una persona usando lo strumento `start_linkedin_welcome`, fornendole `name` e `linkedin_url`.

## Sequenze LinkedIn

Le sequenze LinkedIn sono disponibili quando colleghi LinkedIn. Ogni nuova sequenza resta disattivata finché non la approvi. Se hai già configurato il benvenuto, testi, persone e approvazione restano invariati.

Sulla scheda LinkedIn in **Connessioni**, apri **Sequenze LinkedIn**. Quando è chiusa, indica quante sequenze sono attive o in pausa e quando è previsto il prossimo invio. Si apre automaticamente quando una sequenza richiede il tuo intervento; altrimenti resta nello stato in cui l’hai lasciata.

Premi **Nuova sequenza** e scegli una delle tre opzioni:

- **Invia messaggi alle connessioni esistenti (2 messaggi)**: un messaggio, seguito da un secondo messaggio più tardi.
- **Invia una richiesta di connessione o un messaggio, ringrazia quando accettano**: una fase **Messaggio o invito** e un messaggio di ringraziamento entro un’ora dall’accettazione.
- **Dai il benvenuto ai nuovi iscritti**: il benvenuto LinkedIn.

Ogni fase consiste in un invito, una richiesta di connessione con una nota facoltativa oppure un messaggio. Una fase **Messaggio o invito** ha un solo testo: viene inviato come messaggio a chi è già una tua Connessione e come nota della richiesta di connessione a chiunque altro. Per questo, il contatore sotto il testo indica lo spazio disponibile per la nota. La scelta viene fatta al momento dell’invio: chi si è collegato con te mentre aspettava riceverà il messaggio.

Una fase successiva all’accettazione segue naturalmente quella precedente. Ogni altra fase può essere inviata a chiunque, solo alle persone con cui sei in contatto o solo a quelle con cui non sei in contatto. Può partire subito, dopo alcuni minuti, ore o giorni dalla fase precedente oppure dopo l’accettazione. Puoi aggiungere, rimuovere e riordinare le fasi.

Inserisci `first_name`, `name`, `company` o `personal_line` tra parentesi graffe per sostituirli con i dati corrispondenti. Se un dato non è noto, la persona viene ignorata e il motivo compare nell’elenco.

Premi **Approva e attiva**. La sequenza viene prima salvata. Se qualcosa ne impedisce l’attivazione, la finestra indica cosa correggere e in quale campo. I testi restano salvati. Un segnaposto deve avere le parentesi graffe: `first_name` senza parentesi verrebbe inviato come testo, quindi non viene accettato. Se chiudi la finestra con modifiche non salvate, ti viene chiesto prima se vuoi procedere.

Se modifichi un testo o una fase, la sequenza viene messa in pausa finché non la approvi di nuovo.

Un limite superiore a quello del tuo account non viene accettato: aumentalo prima con **Limiti** sulla scheda LinkedIn.

In **Persone**, premi **Aggiungi persone** e incolla i link ai profili LinkedIn, uno per riga, oppure **Carica un CSV** con un link, un nome e un’azienda per riga. Puoi aggiungere fino a 500 persone alla volta. Nell’elenco trovi la fase e lo stato di ogni persona. **Ferma** interrompe la sequenza per una persona, mentre **Rimuovi** la elimina.

L’elenco indica quando una fase è stata ignorata perché la relativa condizione non era soddisfatta, per esempio «Fase 1 ignorata: non è una Connessione». Non è stato inviato nulla per quella fase. Se una persona viene aggiunta senza il testo personalizzato richiesto dai suoi messaggi, compare subito **Nessun testo personalizzato: aggiungine uno per inviare**.

La sequenza si interrompe per una persona se ti scrive, se ha già ricevuto un invito, se il profilo non viene trovato, se sul profilo compare un altro nome oppure se premi **Ferma**.

Una forma abbreviata del nome conta come lo stesso nome, per esempio Alex per Alexander o Bob per Robert. Nei messaggi viene usato il nome con cui la persona è stata aggiunta. Se la sequenza si è interrotta perché sul profilo compare un altro nome, aggiungi di nuovo la persona usando il nome del profilo. La sequenza riparte dal punto in cui si era interrotta e non invia di nuovo i messaggi già inviati.

### Una frase personalizzata

Inserisci `personal_line` tra parentesi graffe in una nota d’invito o in un messaggio per scrivere un testo diverso per ogni persona. Sotto la nota, la finestra mostra quanti caratteri restano per il testo.

La frase viene scritta da chi aggiunge la persona: tu, in un CSV con l’intestazione `link,name,company,personal_line`, oppure una chiave, per ogni persona. Approvi una sola volta i testi che la circondano. La frase viene inviata così com’è, senza un’approvazione separata.

In **Persone** trovi i messaggi di ogni persona così come verranno inviati, con la frase in grassetto: prima quelli per cui serve una frase, poi gli altri. Più in basso, premi **Mostra i messaggi**. **Modifica testo** permette di modificarla finché non viene inviata, senza interrompere la sequenza. **Ferma** interrompe la sequenza per quella persona. Chi non ha una frase viene ignorato: premi **Scrivi una frase** per riprendere la sequenza. In Attività trovi i messaggi inviati.

La frase deve essere una sola riga di testo semplice, di massimo 300 caratteri, senza segnaposto né link. In una nota d’invito, deve rientrare nei 200 caratteri di LinkedIn insieme al resto del testo. La lunghezza viene controllata quando la aggiungi.

### Limiti e orari di invio

I **Limiti** nell’elenco delle sequenze valgono per tutto il tuo account LinkedIn, per tutte le sequenze. Si applicano anche alle risposte della Posta in arrivo:

- Richieste di connessione: 20 al giorno, 5 all’ora
- Messaggi: 50 al giorno, 10 all’ora

Ogni sequenza ha anche un limite giornaliero e orario per le nuove persone, che non può superare i limiti dell’account.

La sequenza invia i messaggi durante gli orari di invio, che corrispondono al tuo orario di lavoro a meno che tu non ne scelga altri. Gli invii sono distribuiti uniformemente, per evitare che avvengano tutti insieme. Anche una fase impostata per partire subito aspetta quegli orari: al di fuori di essi, per una persona compare «Invio alle 09:00». Se viene superato un limite, compare «In attesa del limite orario» oppure «In attesa del limite di domani». Non viene tralasciato nulla. Ogni sequenza mostra il prossimo invio programmato.

### Aggiungere persone con la chiave API

Zapier, Make o uno script personalizzato possono aggiungere persone con una chiave Read & edit. Nella sequenza, in **Chi può aggiungere persone**, premi **Nuova chiave**. Viene creata una chiave Read & edit con il nome della sequenza, valida per un anno e selezionata. Copiala subito: viene mostrata una sola volta. Salva oppure approva di nuovo se la sequenza è attiva. Anche le chiavi create in **Impostazioni**, **App** compaiono nello stesso elenco. Poi invia una richiesta per ogni persona:

- `POST` all’indirizzo `/mcp` della tua Machine, con l’intestazione `Authorization: Bearer` e la tua chiave, e `Content-Type: application/json`.
- Il corpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` e `personal_line` sono facoltativi. Ometti `personal_line` se i testi non lo usano. Se invece lo usano, chi non ha un valore viene ignorato e la risposta lo indica.
- Aggiungere due volte la stessa persona non cambia nulla, nemmeno la sua frase.
- Una chiave può aggiungere fino a 500 persone al giorno. Le persone già presenti nella sequenza non vengono conteggiate. Superato il limite, la risposta indica quando sarà possibile riprovare.

`list_linkedin_sequences` restituisce i nomi delle tue sequenze, mentre `needs_personal_line` restituisce i nomi di una sequenza i cui testi lo usano. Un’IA collegata in Ask può usare gli stessi due strumenti. Anche le IA collegate con Read & edit, come ChatGPT o Claude, compaiono in **Chi può aggiungere persone**: se le selezioni, possono aggiungere persone allo stesso modo.

## Collegare LinkedIn

1. Nella dashboard, apri **Connessioni**, poi **Chat** e scegli LinkedIn.
2. Scegli **Lavoro** (con l’azienda) o **Personale**, poi premi **Collega**.
3. Premi **Accedi a LinkedIn** e accedi dal browser della tua Machine. Una volta effettuato l’accesso, la connessione si attiva automaticamente.

Se usi una Machine ospitata, puoi anche andare alla pagina di configurazione su app.themachine.computer/setup: apri **Altre fonti**, scegli LinkedIn e accedi quando richiesto, poi premi **Collega**. Sul tuo computer, esegui `assistant connect linkedin` in un terminale per fare lo stesso.

Un secondo account LinkedIn avrà un browser dedicato. Se LinkedIn fa uscire la tua Machine dall’account, consulta [Disconnessione da un sito](signed-out.md).

## Se LinkedIn chiede un codice

La prima volta che la tua Machine accede, LinkedIn invia spesso un codice via email. Inseriscilo nella finestra di accesso, sotto **Codice**, e premi **Accedi**. La pagina resta aperta mentre digiti.

Se LinkedIn torna alla schermata iniziale o non succede nulla per due minuti, aspetta un minuto e premi **Riprova**. Se LinkedIn mostra un controllo anti-robot, completalo nel browser della tua Machine.

## Rimuovere LinkedIn

- Nella dashboard: apri **Connessioni**, scegli LinkedIn, poi **Dettagli** e **Disconnetti**. La lettura si interrompe. I dati già importati restano.
- Se usi una Machine ospitata, puoi anche premere **Rimuovi** accanto a LinkedIn nella pagina di configurazione.

## Disconnettere LinkedIn

In LinkedIn, apri Impostazioni, Accesso e sicurezza, Dove hai effettuato l’accesso e termina la sessione del browser della tua Machine.
