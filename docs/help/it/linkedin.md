---
title: LinkedIn
area: connections
summary: Leggi i messaggi LinkedIn nel browser della tua Machine, con il tuo account già collegato. Le risposte partono solo dopo la tua approvazione.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 36d0692b0a6698c9
---
## Cosa legge

I tuoi messaggi LinkedIn. La tua Machine li legge ogni tanto, durante le ore di veglia, nel suo browser con il tuo account collegato. Non segna nulla come letto. Riceve anche le risposte nelle conversazioni che hai archiviato e le richieste di messaggi; lo spam resta escluso.

Se la tua Machine riceve prima un messaggio LinkedIn tramite le [Notifiche Android](android.md), può controllare LinkedIn prima, durante le ore di veglia. Per ogni Connessione, effettua al massimo un controllo aggiuntivo ogni cinque minuti. Se il browser è occupato, riprova poco dopo. Il messaggio completo sostituisce l’anteprima nella [Posta in arrivo](inbox.md).

Nella [Posta in arrivo](inbox.md), **Visualizzato** indica l’ultimo messaggio che LinkedIn segnala come letto. La Machine usa solo le conferme che LinkedIn le invia durante la normale sincronizzazione. Se LinkedIn non invia una conferma, non compare l’indicatore **Visualizzato**.

## Ruoli e aziende

La tua Machine aggiorna anche i ruoli e le aziende delle tue Connessioni LinkedIn per le persone già presenti nel tuo Graph, usando la tua lista di Connessioni. Non apre i loro profili e non aggiunge nuove persone. Quando cambia il ruolo o l’azienda di una persona, la cronologia lo segnala, per esempio: «Ora Head of Sales presso Acme, prima Sales Lead presso Acme».

Il ruolo viene ricavato dal titolo del profilo, per esempio «Head of Sales presso Acme» o «VP Sales and Strategy», mai da uno slogan. La persona viene identificata tramite il link al profilo oppure il nome e l’azienda. Se non c’è un’azienda con cui fare il confronto, basta che il nome completo appartenga a una sola persona nel tuo Graph. La pagina indica anche da quando siete in contatto.

La lettura è molto lenta: una pagina alla volta, a distanza di alcuni minuti, qualche decina di pagine al giorno e solo di giorno. Per circa 3.000 Connessioni servono all’incirca quattro giorni. Se LinkedIn si oppone, la lettura si interrompe fino al giorno successivo.

## Cosa può inviare

Una risposta nella [Posta in arrivo](inbox.md) o un messaggio che approvi in un’attività. La risposta parte quando premi **Invia**, sia dalla Posta in arrivo sia da un’attività, e le risposte vengono inviate in ordine usando il browser della tua Machine con il tuo account collegato. Le risposte possono riutilizzare una scheda in background mentre la tua Machine legge i messaggi più vecchi. Se LinkedIn non conferma l’invio, la tua Machine controlla senza inviare di nuovo il messaggio.

Quando una bozza è indirizzata a un profilo, l’anteprima dell’invio rimanda all’handle pubblico del destinatario oppure mostra **Profilo LinkedIn** se l’handle non è noto.

Il benvenuto LinkedIn qui sotto segue il proprio programma dopo che ne approvi i testi.

LinkedIn non offre un modo ufficiale per farlo. È molto improbabile che la lettura e l’invio occasionale di un messaggio da te approvato causino problemi; l’invio massivo o automatico può portare al blocco dell’account.

Le reazioni compaiono sul messaggio a cui si riferiscono. Passa il puntatore su un messaggio o tienilo premuto per reagire dal tuo account LinkedIn collegato. Scegli di nuovo la stessa emoji per rimuoverla.

## Benvenuto LinkedIn

La funzione dà il benvenuto alle persone aggiunte da una tua Connessione, come una procedura di iscrizione in Zapier: prima una richiesta di connessione con una nota, poi un messaggio 2 ore dopo che l’hanno accettata e un altro 3 giorni dopo.

Trovi il modello di benvenuto per le nuove iscrizioni in **Sequenze LinkedIn**. Se le sequenze sono disattivate, usa la funzione di benvenuto separata:

1. Sulla scheda LinkedIn in **Connessioni**, apri **Benvenuto LinkedIn** e premi **Configura**.
2. Scrivi la nota e i due messaggi. Inserisci `first_name` tra parentesi graffe in uno dei tre campi per aggiungere il nome della persona. Il contatore della nota ne stima la lunghezza usando un nome lungo.
3. Imposta il limite giornaliero di inviti. In **Aggiunge persone**, seleziona la chiave che aggiunge persone. Se non hai una chiave di lettura e modifica, segui le istruzioni in **Aggiungi una chiave** in **Impostazioni**, **App**.
4. Premi **Approva e attiva**.

Da quel momento, i messaggi vengono inviati automaticamente durante il tuo orario di lavoro. Il sistema salta le persone con cui sei già in contatto o a cui hai già inviato un invito e si ferma se una persona ti scrive o se il suo profilo ha un altro nome. Ogni invito e messaggio compare in Attività.

Se modifichi un testo, l’invio si mette in pausa finché non lo approvi di nuovo. Anche un problema può metterlo in pausa, così come la disconnessione della tua Machine da LinkedIn o una richiesta di controllo di sicurezza: sulla scheda, **Benvenuto LinkedIn** indica che serve il tuo intervento e ne spiega il motivo. Sono disponibili anche **Metti in pausa** e **Ferma**.

La chiave lo avvia per una persona usando lo strumento `start_linkedin_welcome` e fornendo `name` e `linkedin_url`.

## Sequenze LinkedIn

Le sequenze sono disponibili quando colleghi LinkedIn. Ogni nuova sequenza resta disattivata fino alla tua approvazione. Se hai già configurato il benvenuto, conserva testi, persone e approvazione.

Sulla scheda LinkedIn in **Connessioni**, apri **Sequenze LinkedIn**. Quando è chiusa, indica quante sequenze sono attive o in pausa e quando è previsto il prossimo invio. Si apre automaticamente quando serve il tuo intervento; altrimenti resta nello stato in cui l’hai lasciata.

Premi **Nuova sequenza** e scegli una delle tre opzioni:

- **Invia messaggi alle connessioni esistenti (2 messaggi)**: un messaggio, seguito da un secondo più tardi.
- **Invia una richiesta di connessione o un messaggio, ringrazia quando accettano**: un passaggio **Messaggio o invito** e un messaggio di ringraziamento entro un’ora dall’accettazione.
- **Dai il benvenuto ai nuovi iscritti**: il benvenuto LinkedIn.

Ogni passaggio è un invito, una richiesta di connessione con una nota facoltativa oppure un messaggio. Un passaggio **Messaggio o invito** ha un solo testo: viene inviato come messaggio a chi è già una tua Connessione e come nota della richiesta di connessione a chiunque altro. Per questo il contatore sottostante indica lo spazio disponibile per la nota. La scelta viene fatta al momento dell’invio: chi entra in contatto con te mentre è in attesa riceve il messaggio.

Un passaggio successivo all’accettazione viene inviato subito dopo. Ogni altro passaggio può essere inviato a chiunque, solo a chi è una tua Connessione oppure solo a chi non lo è, subito o dopo alcuni minuti, ore o giorni dal passaggio precedente oppure dopo l’accettazione. Puoi aggiungere, rimuovere e riordinare i passaggi.

Inserisci `first_name`, `name`, `company` o `personal_line` tra parentesi graffe per compilare questi campi. Le persone per cui non è noto uno di questi valori vengono saltate e il motivo è indicato nella lista.

Premi **Approva e attiva**. Prima, la sequenza viene salvata. Se qualcosa impedisce di attivarla, la finestra indica cosa correggere e in quale campo. I testi restano salvati. Un segnaposto deve includere le parentesi graffe: `first_name` senza parentesi verrebbe inviato come una parola, quindi non è accettato. Se chiudi la finestra con modifiche non salvate, ti verrà chiesto di confermare.

Se modifichi un testo o un passaggio, la sequenza si mette in pausa finché non la approvi di nuovo.

Un limite superiore a quello del tuo account non viene accettato: prima aumentalo con **Limiti** sulla scheda LinkedIn.

In **Persone**, premi **Aggiungi persone** e incolla i link ai profili LinkedIn, uno per riga, oppure **Carica un CSV** con un link, un nome e un’azienda per riga. Puoi aggiungere fino a 500 persone alla volta. La lista mostra il passaggio e lo stato di ciascuna persona. **Ferma** interrompe la sequenza per una persona; **Rimuovi** la elimina.

La lista indica quando un passaggio è stato saltato perché la condizione non era soddisfatta, per esempio «Passaggio 1 saltato: non è una Connessione». In quel caso non è stato inviato nulla. Se una persona viene aggiunta senza il testo personalizzato richiesto, compare subito **Nessun testo personalizzato: aggiungine uno per inviare**.

La sequenza per una persona si interrompe se ti scrive, se ha già ricevuto un invito, se il profilo non viene trovato, se il profilo ha un altro nome o se premi **Ferma**.

Una versione abbreviata del nome conta come lo stesso nome, per esempio Alex per Alexander o Bob per Robert. Nei messaggi viene usato il nome con cui la persona è stata aggiunta. Se la sequenza si è fermata perché il profilo ha un altro nome, aggiungi di nuovo la persona usando il nome indicato nel profilo. La sequenza riprende dal punto in cui si era fermata e non ripete gli invii già effettuati.

### Una frase personalizzata

Inserisci `personal_line` tra parentesi graffe in una nota di invito o in un messaggio per scrivere un testo diverso per ogni persona. Sotto la nota, la finestra indica quanti caratteri restano per inserirlo.

Chi aggiunge la persona scrive il testo: tu, in un CSV con l’intestazione `link,name,company,personal_line`, oppure una chiave, insieme a ogni persona. Approvi una volta sola i testi che lo accompagnano. Il testo personalizzato viene inviato così com’è, senza un’approvazione separata.

In **Persone** puoi vedere i messaggi di ciascuna persona esattamente come verranno inviati, con il relativo testo in grassetto: prima le persone per cui serve un testo, poi quelle che vengono dopo. Più in basso, premi **Mostra i messaggi**. **Modifica testo** consente di modificarlo fino all’invio, senza interrompere la sequenza. **Ferma** interrompe la sequenza per quella persona. Chi non ha un testo viene saltato: premi **Scrivi una frase** per continuare. Attività mostra cosa è stato inviato.

Il testo deve essere una sola riga di testo semplice, lunga al massimo 300 caratteri, senza segnaposto o link. In una nota di invito deve rientrare nei 200 caratteri consentiti da LinkedIn, insieme al resto della nota. Questo viene verificato quando aggiungi la persona.

### Limiti e orari di invio

I **Limiti** nella lista delle sequenze si applicano a tutto il tuo account LinkedIn, per tutte le sequenze, e includono anche le risposte dalla Posta in arrivo:

- Richieste di connessione: 20 al giorno, 5 all’ora
- Messaggi: 50 al giorno, 10 all’ora

Ogni sequenza ha anche un limite giornaliero e orario per le nuove persone, che non può superare quello dell’account.

La sequenza invia i messaggi durante il suo orario di invio, che corrisponde al tuo orario di lavoro, a meno che tu non ne scelga un altro. Gli invii sono distribuiti uniformemente in quell’orario, così non partono tutti insieme. Anche un passaggio impostato per l’invio immediato attende l’orario di invio: fuori da quell’orario, la persona vede «Invio alle 09:00». Se viene raggiunto un limite, compare «In attesa del limite orario» oppure «In attesa del limite di domani». Nessun invio viene eliminato. Ogni sequenza mostra il prossimo invio programmato.

### Aggiungere persone con la tua chiave API

Zapier, Make o uno script personalizzato possono aggiungere persone usando una chiave di lettura e modifica. Nella sequenza, in **Chi può aggiungere persone**, premi **Nuova chiave**. Viene creata una chiave di lettura e modifica con il nome della sequenza, valida per un anno, e viene selezionata. Copia subito la chiave: viene mostrata una sola volta. Salva oppure approva di nuovo se la sequenza è attiva. Le chiavi create in **Impostazioni**, **App** compaiono nella stessa lista. Poi invia una richiesta per ogni persona:

- `POST` all’indirizzo `/mcp` della tua Machine, con l’intestazione `Authorization: Bearer` e la tua chiave, e `Content-Type: application/json`.
- Corpo della richiesta: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` e `personal_line` sono facoltativi. Se i testi non li usano, ometti `personal_line`. Se invece li usano, le persone senza uno di questi valori vengono saltate e la risposta lo indica.
- Aggiungere due volte la stessa persona non cambia nulla, nemmeno il suo testo personalizzato.
- Una chiave può aggiungere fino a 500 persone al giorno. Le persone già presenti non vengono conteggiate. Superato il limite, la risposta indica quando sarà possibile riprovare.

`list_linkedin_sequences` restituisce i nomi delle tue sequenze; `needs_personal_line` restituisce i nomi di quelle che usano questo campo nei testi. Anche un’IA collegata in Ask può usare gli stessi due strumenti. Le IA collegate con accesso di lettura e modifica, come ChatGPT o Claude, compaiono anche in **Chi può aggiungere persone**: se selezionate, possono aggiungere persone allo stesso modo.

## Collega LinkedIn

1. Nel dashboard, apri **Connessioni**, poi **Chat**, e scegli LinkedIn.
2. Scegli **Lavoro** (con la relativa azienda) oppure **Personale**, poi premi **Collega**.
3. Premi **Accedi a LinkedIn** e accedi dal browser della tua Machine. L’account si collega automaticamente quando hai effettuato l’accesso.

Se usi una Machine ospitata, puoi anche andare alla pagina di configurazione su app.themachine.computer/setup: apri **Altre fonti**, scegli LinkedIn, accedi quando richiesto e poi premi **Collega**. Sul tuo computer, `assistant connect linkedin` esegue la stessa operazione da terminale.

Un secondo account LinkedIn usa un browser separato. Se LinkedIn disconnette la tua Machine, consulta [Disconnessione da un sito](signed-out.md).

## Se LinkedIn chiede un codice

La prima volta che la tua Machine accede, spesso LinkedIn invia un codice via email. Inseriscilo nella finestra di accesso, sotto **Codice**, e premi **Accedi**. La pagina resta aperta mentre inserisci il codice.

Se LinkedIn torna alla schermata iniziale o non succede nulla per due minuti, attendi un minuto e premi **Riprova**. Se LinkedIn mostra un controllo antirobot, completalo nel browser della tua Machine.

## Rimuovi LinkedIn

- Nel dashboard: apri **Connessioni**, scegli LinkedIn, premi **Dettagli** e poi **Disconnetti**. La lettura si interrompe. I dati già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a LinkedIn nella pagina di configurazione.

## Disconnetti la sessione da LinkedIn

In LinkedIn, apri Settings, Sign in and security, Where you're signed in e disconnetti la sessione del browser della tua Machine.
