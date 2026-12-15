---
title: LinkedIn
area: connections
summary: I tuoi messaggi LinkedIn, letti nel browser della tua Machine con il tuo account. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: e5172dc8dbd27851
---
## Cosa legge

I tuoi messaggi LinkedIn. La tua Machine li legge ogni tanto nel proprio browser, con il tuo account, durante le ore in cui sei sveglio. Non segna nulla come letto. Legge anche le conversazioni archiviate e le richieste di messaggi; lo spam è escluso.

In [Posta in arrivo](inbox.md), **Visualizzato** indica l’ultimo messaggio che LinkedIn segnala come letto. La Machine usa solo le conferme che LinkedIn le fornisce durante la normale sincronizzazione. Se LinkedIn non condivide una conferma, non compare l’indicatore **Visualizzato**.

## Ruoli e aziende

La tua Machine aggiorna anche i ruoli e le aziende dei tuoi contatti LinkedIn già presenti nel Graph, usando l’elenco Connessioni. Non apre i loro profili né aggiunge nuove persone. Quando cambia il ruolo o l’azienda di una persona, nella sua cronologia compare una voce, per esempio: «Ora Head of Sales presso Acme, prima Sales Lead presso Acme».

Il ruolo viene ricavato dal titolo del profilo, per esempio «Head of Sales presso Acme» o «VP Sales and Strategy», mai da uno slogan. La persona viene identificata tramite il link al profilo oppure il nome e l’azienda. Se non c’è un’azienda con cui fare il confronto, basta che una sola persona nel tuo Graph abbia quel nome completo. La pagina mostra anche da quando siete collegati.

La lettura è molto lenta: una pagina alla volta, a distanza di alcuni minuti, poche decine di pagine al giorno e solo durante il giorno. Per circa 3.000 contatti servono circa quattro giorni. Se LinkedIn blocca l’operazione, si ferma fino al giorno successivo.

## Cosa può inviare

Una risposta in [Posta in arrivo](inbox.md) oppure un messaggio che approvi in un’attività. Per iniziare a rispondere, premi **Invia**, da Posta in arrivo o da un’attività. Le risposte vengono inviate in ordine usando il browser della tua Machine con il tuo account. Mentre legge i messaggi meno recenti, la tua Machine può riutilizzare una scheda in background. Se LinkedIn non conferma una risposta, la tua Machine verifica che sia stata inviata senza inviarla di nuovo.

Se una bozza è indirizzata a un profilo, l’anteprima dell’invio include un link al nome utente pubblico del destinatario oppure mostra **Profilo LinkedIn** se il nome utente non è noto.

Il messaggio di benvenuto LinkedIn qui sotto segue il proprio programma dopo che ne approvi i testi.

LinkedIn non offre un metodo ufficiale per farlo. Leggere e inviare ogni tanto un messaggio approvato da te difficilmente causerà problemi; l’invio massivo o automatizzato può portare al blocco dell’account.

Le reazioni vengono visualizzate sul messaggio a cui si riferiscono. Per reagire a un messaggio, usa LinkedIn. Questa connessione non può inviare reazioni.

## Benvenuto LinkedIn

Non è ancora disponibile su tutte le Machine. Questa funzione dà il benvenuto alle persone aggiunte da un tuo contatto, come una fase di iscrizione in Zapier: prima invia una richiesta di connessione con una nota, poi un messaggio 2 ore dopo che l’hanno accettata e un altro 3 giorni più tardi.

1. Nella scheda LinkedIn, in **Connessioni**, apri **Benvenuto LinkedIn** e premi **Configura**.
2. Scrivi la nota e i due messaggi. Inserisci `first_name` tra parentesi graffe in una delle tre caselle per aggiungere il nome della persona. Il contatore della nota ne stima la lunghezza usando un nome lungo.
3. Imposta il limite giornaliero di inviti. In **Aggiunge persone**, seleziona la chiave che aggiunge persone. Se non hai una chiave di lettura e modifica, segui le istruzioni in **Aggiungi una chiave** in **Impostazioni**, **App**.
4. Premi **Approva e attiva**.

Da quel momento, i messaggi vengono inviati automaticamente durante il tuo orario di lavoro. La funzione salta le persone con cui sei già collegato o a cui hai già inviato un invito e si ferma se una persona ti scrive o se il suo profilo ha un altro nome. Ogni invito e messaggio compare in Attività.

Se modifichi un testo, la funzione viene messa in pausa finché non lo approvi di nuovo. Anche la modalità prudente la mette in pausa. La funzione viene messa in pausa anche se LinkedIn disconnette la tua Machine o richiede una verifica di sicurezza: sulla scheda, **Benvenuto LinkedIn** indica che serve il tuo intervento e ne spiega il motivo. Sono disponibili anche **Metti in pausa** e **Ferma**.

La chiave avvia la funzione per una persona usando lo strumento `start_linkedin_welcome`, fornendole `name` e `linkedin_url`.

## Sequenze LinkedIn

Non è ancora disponibile su tutte le Machine. Dove è attiva, il messaggio di benvenuto LinkedIn qui sopra diventa una delle tue sequenze, con gli stessi testi, persone e approvazioni. Una sequenza invia automaticamente a ogni persona che aggiungi i passaggi che hai approvato, nel rispetto dei limiti impostati.

Nella scheda LinkedIn, in **Connessioni**, apri **Sequenze LinkedIn**. Quando è chiusa, mostra quante sequenze sono attive o in pausa e quando è previsto il prossimo invio. Si apre automaticamente quando una sequenza richiede il tuo intervento; altrimenti resta come l’hai lasciata.

Premi **Nuova sequenza** e scegli uno dei tre modelli:

- **Invia messaggi alle connessioni esistenti (2 messaggi)**: un messaggio, poi un secondo più tardi.
- **Invia una richiesta di connessione o un messaggio, ringrazia quando accettano**: se siete già collegati, invia un messaggio; altrimenti, invia una richiesta di connessione con una nota e un messaggio di ringraziamento entro un’ora dall’accettazione.
- **Dai il benvenuto ai nuovi iscritti**: il messaggio di benvenuto LinkedIn.

Ogni passaggio può essere un invito, una richiesta di connessione con una nota facoltativa o un messaggio. Può essere inviato a chiunque, solo alle persone con cui sei collegato o solo a quelle con cui non lo sei. L’invio può avvenire subito, dopo alcuni minuti, ore o giorni dal passaggio precedente oppure dopo che la persona accetta. Puoi aggiungere, rimuovere e riordinare i passaggi.

Inserisci `first_name`, `name`, `company` o `personal_line` tra parentesi graffe per sostituirli con i dati corrispondenti. Le persone per cui uno di questi dati non è noto vengono saltate; il motivo compare nell’elenco.

Premi **Approva e attiva**. La sequenza viene prima salvata. Se qualcosa ne impedisce l’attivazione, la finestra indica cosa correggere e in quale campo. I testi restano salvati. Un segnaposto deve avere le parentesi graffe: `first_name` senza parentesi verrebbe inviato come parola, quindi non è accettato. Se chiudi la finestra con modifiche non salvate, ti verrà chiesto di confermare.

Se modifichi un testo o un passaggio, la sequenza viene messa in pausa finché non la approvi di nuovo.

Non puoi impostare un limite superiore a quello del tuo account: prima aumentalo con **Limiti** nella scheda LinkedIn.

In **Persone**, premi **Aggiungi persone** e incolla i link ai profili LinkedIn, uno per riga, oppure premi **Carica un CSV** con un link, un nome e un’azienda per riga. Puoi aggiungere fino a 500 persone alla volta. L’elenco mostra il passaggio e lo stato di ogni persona. **Ferma** interrompe la sequenza per una persona, mentre **Rimuovi** la toglie dall’elenco.

La sequenza per una persona si interrompe se ti scrive, se ha già ricevuto un invito, se il profilo non viene trovato o se premi **Ferma**.

### Una frase personalizzata

Inserisci `personal_line` tra parentesi graffe in una nota di invito o in un messaggio per scrivere un testo diverso per ogni persona. Sotto la nota, la finestra mostra quanti caratteri restano disponibili.

La frase viene scritta da chi aggiunge la persona: tu, in un CSV con l’intestazione `link,name,company,personal_line`, oppure una chiave, insieme ai dati di ogni persona. Approvi una volta i testi che la precedono o la seguono. La frase viene inviata così com’è, senza un’approvazione separata.

In **Persone** puoi vedere i messaggi di ogni persona così come verranno inviati, con la frase in grassetto: prima quelli per cui serve una frase, poi quelli che seguono. Più in basso, premi **Mostra i messaggi**. **Modifica testo** ti permette di cambiare la frase finché non viene inviata, senza interrompere la sequenza. **Ferma** interrompe la sequenza per quella persona. Chi non ha una frase viene saltato: premi **Scrivi una frase** per includerlo. Attività mostra cosa è stato inviato.

La frase deve essere una singola riga di testo semplice, di massimo 300 caratteri, senza segnaposto né link. In una nota di invito, deve rientrare nei 200 caratteri consentiti da LinkedIn insieme al resto del testo. La lunghezza viene verificata quando la aggiungi.

### Limiti e orari di invio

I **Limiti** nell’elenco delle sequenze valgono per tutto il tuo account LinkedIn, in tutte le sequenze. I limiti includono anche le risposte inviate da Posta in arrivo:

- Richieste di connessione: 20 al giorno, 5 all’ora
- Messaggi: 50 al giorno, 10 all’ora

Ogni sequenza ha anche un proprio limite giornaliero e orario per le nuove persone, che non può superare quello dell’account.

La sequenza invia i messaggi durante il proprio orario di invio, che corrisponde al tuo orario di lavoro a meno che tu non ne scelga un altro. Gli invii sono distribuiti uniformemente nell’arco di queste ore, così non partono tutti insieme. Anche un passaggio impostato per l’invio immediato attende l’orario di invio: al di fuori di questo orario, per una persona compare «Invio alle 09:00». Quando viene raggiunto un limite, compare «In attesa del limite orario» o «In attesa del limite di domani». Non viene saltato nulla. Ogni sequenza mostra il prossimo invio previsto.

### Aggiungere persone con la chiave API

Zapier, Make o uno script personale possono aggiungere persone usando una chiave di lettura e modifica. Creane una in **Impostazioni**, **App**, seleziona la casella **Aggiungi persone con la chiave API** nella sequenza e approva di nuovo. Poi invia una richiesta per ogni persona:

- `POST` all’indirizzo `/mcp` della tua Machine, con l’intestazione `Authorization: Bearer` e la tua chiave, e `Content-Type: application/json`.
- Il corpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` e `personal_line` sono facoltativi. Se i testi non li usano, ometti `personal_line`. Se invece li usano, le persone per cui uno di questi dati non è disponibile vengono saltate e la risposta lo indica.
- Se aggiungi una persona due volte, non cambia nulla, nemmeno la sua frase.
- Una chiave può aggiungere fino a 500 persone al giorno. Chi è già nella sequenza non viene conteggiato. Superato il limite, la risposta indica quando sarà possibile riprovare.

`list_linkedin_sequences` restituisce i nomi delle tue sequenze; `needs_personal_line` restituisce i nomi delle persone per una sequenza i cui testi lo usano. Un’IA collegata in Chiedi può usare gli stessi due strumenti.

## Collegare LinkedIn

1. Nella dashboard, apri **Connessioni**, poi **Chat** e seleziona LinkedIn.
2. Seleziona **Lavoro** (con la relativa azienda) o **Personale**, poi premi **Collega**.
3. Premi **Accedi** a LinkedIn e accedi dal browser della tua Machine. Una volta effettuato l’accesso, la connessione viene stabilita automaticamente.

Se usi una Machine ospitata, puoi anche aprire la pagina di configurazione su app.themachine.computer/setup: vai su **Altre fonti**, apri LinkedIn e accedi quando richiesto, poi premi **Collega**. Sul tuo computer, `assistant connect linkedin` fa la stessa cosa da un terminale.

Un secondo account LinkedIn ha un browser dedicato. Se LinkedIn disconnette la tua Machine, consulta [Disconnessione da un sito](signed-out.md).

## Se LinkedIn chiede un codice

La prima volta che la tua Machine accede, LinkedIn spesso invia un codice via email. Inseriscilo nella finestra di accesso, sotto **Codice**, poi premi **Accedi**. La pagina resta aperta mentre inserisci il codice.

Se LinkedIn torna alla schermata iniziale o non succede nulla per due minuti, aspetta un minuto e premi **Riprova**. Se LinkedIn mostra una verifica antirobot, completala nel browser della tua Machine.

## Rimuovere LinkedIn

- Nella dashboard: apri **Connessioni**, seleziona LinkedIn, poi **Dettagli** e **Disconnetti**. La lettura si interrompe. I dati già importati restano.
- Se usi una Machine ospitata, puoi anche premere **Rimuovi** accanto a LinkedIn nella pagina di configurazione.

## Disconnettere la sessione da LinkedIn

In LinkedIn, apri Impostazioni, Accesso e sicurezza, Dove hai effettuato l’accesso, quindi esci dalla sessione del browser della tua Machine.
