---
title: LinkedIn
area: connections
summary: I tuoi messaggi LinkedIn, letti nel browser della tua Machine, dove hai effettuato l’accesso. Le risposte vengono inviate solo dopo la tua approvazione.
covers: connector:linkedin
code: connectors/linkedin.py, integrations/linkedin_inbox.py, machine/people/linkedin_connections.py, linkedin_welcome.py, linkedin_sequences.py
site: Connect, More sources, Remove
translated: 5c1d33bb537cbeb2
---
## Cosa legge

I tuoi messaggi LinkedIn. La tua Machine li legge ogni tanto, durante le ore di veglia, nel suo browser, dove hai effettuato l’accesso. Non segna nulla come letto. Vengono incluse anche le risposte nelle conversazioni che hai archiviato e le richieste di messaggi; lo spam viene escluso.

I file, le foto, le GIF, i video e i messaggi vocali appaiono sotto il messaggio in [Posta in arrivo](inbox.md) e nelle attività. Tocca un allegato per aprire la conversazione su LinkedIn. Chi esamina i messaggi e le IA collegate possono vedere cosa è stato allegato. La tua Machine non scarica gli allegati.

Quando LinkedIn fornisce il nome e le dimensioni dei file, li mostra. I post condivisi, i profili e i messaggi inoltrati vengono indicati con il titolo, se LinkedIn lo include.

Se la tua Machine riceve prima un messaggio LinkedIn tramite le [Notifiche Android](android.md), può controllare LinkedIn più spesso durante le ore di veglia. Esegue al massimo un controllo aggiuntivo ogni cinque minuti per connessione. Se il browser è occupato, riprova poco dopo. Il messaggio completo sostituisce l’anteprima nella [Posta in arrivo](inbox.md).

Nella [Posta in arrivo](inbox.md), **Visualizzato** indica l’ultimo messaggio che LinkedIn segnala come letto. La Machine usa solo le conferme di lettura che LinkedIn fornisce durante la normale sincronizzazione. Se LinkedIn non ne condivide una, l’indicatore **Visualizzato** non appare.

## Ruoli e aziende

La tua Machine mantiene aggiornati anche i ruoli e le aziende dei tuoi contatti LinkedIn che sono già presenti nel tuo Graph, usando l’elenco Connessioni. Non apre i loro profili né aggiunge nuove persone. Quando cambia il ruolo o l’azienda di qualcuno, la cronologia lo indica, ad esempio: «Ora Head of Sales presso Acme, prima Sales Lead presso Acme».

Il ruolo viene ricavato dal titolo del profilo, ad esempio «Head of Sales presso Acme» o «VP Sales and Strategy», mai da uno slogan. La persona viene identificata dal link al suo profilo oppure dal nome e dall’azienda. Se non c’è un’azienda da confrontare, basta che ci sia una sola persona con quel nome completo nel tuo Graph. Nella sua pagina trovi anche da quando siete collegati.

La lettura è molto lenta: una pagina alla volta, a distanza di alcuni minuti, qualche decina di pagine al giorno e solo di giorno. Per circa 3.000 contatti servono all’incirca quattro giorni. Se LinkedIn la blocca, si ferma fino al giorno successivo.

## Cosa può inviare

Una risposta nella [Posta in arrivo](inbox.md) oppure un messaggio da approvare in un’attività. Per inviare una risposta, premi **Invia**, sia dalla Posta in arrivo sia da un’attività. Le risposte vengono inviate in ordine usando il browser della tua Machine, dove hai effettuato l’accesso. Le risposte possono riutilizzare una scheda in background mentre la tua Machine legge i messaggi più vecchi. Se LinkedIn non conferma l’invio, la tua Machine controlla che il messaggio sia stato inviato senza inviarlo di nuovo.

Quando una bozza è indirizzata a un profilo, l’anteprima di invio rimanda all’handle pubblico del destinatario oppure mostra **Profilo LinkedIn** se l’handle non è noto.

Il benvenuto LinkedIn qui sotto segue una pianificazione specifica, dopo che ne approvi i testi.

LinkedIn non offre un modo ufficiale per farlo. Leggere e inviare ogni tanto un messaggio che hai approvato difficilmente causerà problemi; l’invio massivo o automatico può far bloccare un account.

Le reazioni vengono mostrate sul messaggio a cui si riferiscono. Passa il puntatore su un messaggio oppure tienilo premuto per reagire con il tuo account LinkedIn collegato. Seleziona di nuovo la stessa emoji per rimuovere la reazione.

## Benvenuto LinkedIn

La preimpostazione **Dai il benvenuto ai nuovi iscritti** in **Sequenze LinkedIn** dà il benvenuto alle persone aggiunte da un tuo contatto, come una fase di iscrizione in Zapier: prima una richiesta di connessione con una nota, poi un messaggio due ore dopo l’accettazione e un altro tre giorni dopo.

Per configurarla, usa **Dai il benvenuto ai nuovi iscritti** in **Sequenze LinkedIn**. Se le sequenze sono disattivate, usa il benvenuto autonomo:

1. Nella scheda LinkedIn in **Connessioni**, apri **Benvenuto LinkedIn** e premi **Configura**.
2. Scrivi la nota e i due messaggi. Inserisci `first_name` tra parentesi graffe in uno qualsiasi dei tre campi per aggiungere il nome della persona. Il contatore della nota ne stima la lunghezza considerando un nome lungo.
3. Imposta il limite giornaliero di inviti. In **Aggiunge persone**, seleziona la chiave che aggiunge le persone. Se non hai una chiave Read & edit, segui le istruzioni in **Aggiungi una chiave** in **Impostazioni**, **App**.
4. Premi **Approva e attiva**.

Da quel momento, i messaggi vengono inviati automaticamente durante il tuo orario di lavoro. La sequenza salta le persone con cui sei già collegato o a cui hai già inviato un invito, e si interrompe per una persona se ti scrive o se il suo profilo ha un nome diverso. Ogni invito e messaggio appare in Attività.

Se modifichi un testo, la sequenza viene messa in pausa finché non lo approvi di nuovo. Anche la prudenza può metterla in pausa, così come un logout di LinkedIn dalla tua Machine o una richiesta di verifica di sicurezza. In quel caso, **Benvenuto LinkedIn** nella scheda indica che serve il tuo intervento e il motivo. Sono disponibili anche **Metti in pausa** e **Ferma**.

La chiave avvia la sequenza per una persona usando lo strumento `start_linkedin_welcome`, fornendo `name` e `linkedin_url`.

## Sequenze LinkedIn

Le sequenze LinkedIn sono disponibili quando colleghi LinkedIn. Ogni nuova sequenza resta disattivata finché non la approvi. Se hai già configurato il benvenuto, mantiene i suoi testi, le persone e l’approvazione.

Nella scheda LinkedIn in **Connessioni**, apri **Sequenze LinkedIn**. Quando è chiusa, indica quante sequenze sono attive o in pausa e quando verrà effettuato il prossimo invio. Si apre automaticamente quando una sequenza richiede il tuo intervento; altrimenti resta nello stato in cui l’hai lasciata.

Se il browser della tua Machine è occupato o si sta riavviando, la sequenza aspetta e riprova automaticamente. Si mette in pausa solo quando devi intervenire: aprila con **Modifica** per vedere il motivo e premi **Riprendi** una volta risolto.

Premi **Nuova sequenza** e scegli una delle tre opzioni:

- **Invia messaggi alle connessioni esistenti (2 messaggi)**: invia un messaggio e poi un secondo più tardi.
- **Invia una richiesta di connessione o un messaggio, ringrazia quando accettano**: include un passaggio **Messaggio o invito** e un ringraziamento entro un’ora dall’accettazione.
- **Dai il benvenuto ai nuovi iscritti**: il benvenuto LinkedIn.

Ogni passaggio è un invito, una richiesta di connessione con una nota facoltativa oppure un messaggio. Un passaggio **Messaggio o invito** ha un solo testo: viene inviato come messaggio a chi è già tra i tuoi contatti e come nota della richiesta di connessione a chiunque altro. Per questo, il contatore sottostante mostra lo spazio disponibile per la nota. La scelta viene fatta al momento dell’invio: chi si è collegato con te mentre aspettava riceve il messaggio.

Un passaggio successivo all’accettazione viene eseguito in modo naturale. Ogni altro passaggio può essere rivolto a chiunque, solo a chi è già tra i tuoi contatti o solo a chi non lo è. Può partire subito, dopo alcuni minuti, ore o giorni dal passaggio precedente, oppure dopo l’accettazione. Puoi aggiungere, rimuovere e riordinare i passaggi.

Inserisci `first_name`, `name`, `company` o `personal_line` tra parentesi graffe per sostituirli con i dati corrispondenti. Se non si conosce il valore di una persona, la sequenza la salta e ne indica il motivo nell’elenco.

Premi **Approva e attiva**. Prima la sequenza viene salvata. Se qualcosa impedisce di attivarla, la finestra indica cosa correggere, nel campo pertinente, e i testi restano salvati. I segnaposto devono avere le parentesi graffe: `first_name` senza parentesi verrebbe inviato come parola, quindi non è accettato. Se chiudi la finestra con modifiche non salvate, ti verrà chiesto di confermare.

Se modifichi un testo o un passaggio, la sequenza viene messa in pausa finché non la approvi di nuovo.

Se il limite supera quello del tuo account, non viene accettato. Prima aumentalo con **Limiti** nella scheda LinkedIn.

In **Persone**, premi **Aggiungi persone** e incolla i link ai profili LinkedIn, uno per riga, oppure premi **Carica un CSV** con un link, un nome e un’azienda per riga. Puoi aggiungere fino a 500 persone alla volta. L’elenco mostra il passaggio e lo stato di ciascuna persona. **Ferma** interrompe la sequenza per una persona, mentre **Rimuovi** la elimina dall’elenco.

L’elenco indica quando un passaggio viene saltato perché la sua condizione non è soddisfatta, ad esempio «Passaggio 1 saltato: non è tra i tuoi contatti». Non viene inviato nulla per quel passaggio. Se una persona viene aggiunta senza il testo personalizzato richiesto dai messaggi, l’indicazione **Nessun testo personalizzato: aggiungine uno per inviare** appare subito.

La sequenza per una persona si interrompe se ti scrive, se ha già ricevuto un invito, se il suo profilo non viene trovato, se il profilo ha un altro nome o se premi **Ferma**.

Una forma abbreviata del nome conta come lo stesso nome, ad esempio Alex per Alexander o Bob per Robert. Nei messaggi viene usato il nome con cui la persona è stata aggiunta. Se la sequenza si è interrotta perché il profilo ha un altro nome, aggiungi di nuovo la persona usando il nome del profilo. La sequenza riparte da dove si era fermata e non ripete gli invii già effettuati.

### Una frase personalizzata

Inserisci `personal_line` tra parentesi graffe in una nota di invito o in un messaggio per dire qualcosa di diverso a ogni persona. Sotto la nota, la finestra mostra quanti caratteri restano disponibili.

La frase viene scritta da chi aggiunge la persona: tu, in un CSV con l’intestazione `link,name,company,personal_line`, oppure una chiave, per ogni persona. Approvi una sola volta i testi che la circondano. La frase viene inviata così com’è, senza un’approvazione separata.

In **Persone** trovi i messaggi di ciascuno così come verranno inviati, con la frase in grassetto: prima quelli per cui serve una frase, poi gli altri. Più in basso, premi **Mostra i messaggi**. **Modifica testo** permette di modificarla fino all’invio, senza interrompere la sequenza. **Ferma** interrompe la sequenza per quella persona. Chi non ha una frase viene saltato: premi **Scrivi una frase** per far proseguire la sequenza. Attività mostra cosa è stato inviato.

La frase deve essere una sola riga di testo semplice, fino a 300 caratteri, senza segnaposto o link. In una nota di invito deve rientrare nei 200 caratteri consentiti da LinkedIn, insieme al resto del testo. La lunghezza viene verificata quando la aggiungi.

### Limiti e orari di invio

I **Limiti** nell’elenco delle sequenze si applicano all’intero account LinkedIn, a tutte le sequenze. Le risposte dalla Posta in arrivo rientrano nei limiti:

- Richieste di connessione: 20 al giorno, 5 all’ora
- Messaggi: 50 al giorno, 10 all’ora

Ogni sequenza ha anche un limite giornaliero e orario per le nuove persone, che non può superare quello dell’account.

La sequenza distribuisce gli invii durante l’orario di invio, che corrisponde al tuo orario di lavoro a meno che tu non ne scelga un altro. Anche un passaggio programmato per l’invio immediato aspetta gli orari e il rispetto dei limiti. Ogni sequenza mostra il prossimo invio programmato.

In **Persone**, solo la persona programmata per l’invio successivo mostra «Invio alle». Per le persone successive viene mostrata una stima, arrotondata a cinque minuti per oggi o domani e al giorno della settimana per le date più lontane. Le stime possono cambiare quando le persone rispondono o accettano, oppure quando altri invii consumano i limiti dell’account. Non viene mostrata una stima per chi deve ancora aggiungere una frase, aspetta un’accettazione o ha una data troppo lontana.

### Aggiungere persone con la chiave API

Zapier, Make o un tuo script possono aggiungere persone con una chiave Read & edit. Nella sequenza, in **Chi può aggiungere persone**, premi **Nuova chiave**. Verrà creata una chiave Read & edit con il nome della sequenza, valida per un anno, e verrà selezionata. Copia subito la chiave: viene mostrata una volta sola. Salva, oppure approva di nuovo se la sequenza è attiva. Le chiavi create in **Impostazioni**, **App** compaiono nello stesso elenco. Poi invia una richiesta per ogni persona:

- `POST` all’indirizzo `/mcp` della tua Machine, con l’intestazione `Authorization: Bearer` e la tua chiave, e `Content-Type: application/json`.
- Il corpo: `{"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "add_to_linkedin_sequence", "arguments": {"sequence": "Partners", "linkedin_url": "https://www.linkedin.com/in/their-profile/", "name": "Their Name", "company": "Their Company", "personal_line": "Your talk on city hives was great."}}}`
- `name`, `company` e `personal_line` sono facoltativi. Ometti `personal_line` se i testi non lo usano. Se invece lo usano, chi non ha questo dato viene saltato e la risposta lo indica.
- Se aggiungi due volte la stessa persona, non cambia nulla, nemmeno la sua frase.
- Una chiave può aggiungere fino a 500 persone al giorno. Chi è già nell’elenco non viene conteggiato. Superato il limite, la risposta indica quando sarà possibile riprovare.

`list_linkedin_sequences` restituisce i nomi delle tue sequenze e `needs_personal_line` restituisce quelli della sequenza che lo usa. Un’IA collegata in Chiedi può usare gli stessi due strumenti. Anche le IA collegate con Read & edit, come ChatGPT o Claude, compaiono in **Chi può aggiungere persone**. Se selezionate, possono aggiungere persone allo stesso modo.

## Collegare LinkedIn

1. Nella dashboard, apri **Connessioni**, poi **Chat** e seleziona LinkedIn.
2. Seleziona **Lavoro** (con la relativa azienda) oppure **Personale**, poi premi **Collega**.
3. Premi **Accedi a LinkedIn** ed effettua l’accesso nel browser della tua Machine. Una volta dentro, la connessione viene stabilita automaticamente.

Se usi una Machine ospitata, puoi anche andare alla pagina di configurazione su app.themachine.computer/setup: apri **Altre fonti**, seleziona LinkedIn, accedi quando richiesto e premi **Collega**. Sul tuo computer, `assistant connect linkedin` esegue la stessa procedura da terminale.

Un secondo account LinkedIn usa un browser separato. Se LinkedIn disconnette la tua Machine, consulta [Disconnessione da un sito](signed-out.md).

## Se LinkedIn chiede un codice

La prima volta che la tua Machine accede, spesso LinkedIn invia un codice via email. Inseriscilo nella finestra di accesso, in **Codice**, e premi **Accedi**. La pagina resta aperta mentre lo inserisci.

Se LinkedIn torna alla pagina iniziale o non succede nulla per due minuti, aspetta un minuto e premi **Riprova**. Se LinkedIn mostra un controllo anti-robot, completalo nel browser della tua Machine.

## Rimuovere LinkedIn

- Nella dashboard: apri **Connessioni**, seleziona LinkedIn, poi **Dettagli** e **Disconnetti**. La lettura si interrompe. I dati già importati restano.
- Se usi una Machine ospitata, puoi anche premere **Rimuovi** accanto a LinkedIn nella pagina di configurazione.

## Disconnettere la sessione di LinkedIn

Su LinkedIn, apri Settings, Sign in and security, Where you're signed in e disconnetti la sessione del browser della tua Machine.
