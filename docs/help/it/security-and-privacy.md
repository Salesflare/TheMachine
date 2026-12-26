---
title: Sicurezza e privacy
area: security
summary: La tua Machine privata, email archiviate in modo cifrato e nulla viene inviato senza il tuo OK. In breve, con link.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link, Lost your authenticator app?, Remove authenticator app
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 27660a1192017cc5
---
## In breve

- La tua Machine: se ospitata, è nel cloud UE, solo per te e mai condivisa. Oppure puoi usarla sul tuo computer.
- Non leggiamo le tue email: i messaggi sono archiviati in modo cifrato e i nostri strumenti di assistenza non possono aprirli.
- Nulla viene inviato senza il tuo OK: la tua Machine legge e prepara bozze, ma decidi tu cosa inviare. Vedi [Fallo](do-it.md).
- I tuoi dati non vengono usati per addestrare l’IA: non addestriamo modelli di IA. Il provider che scegli opera con il tuo account e secondo i suoi termini. Se scegli l’IA inclusa, viene eseguita su Microsoft Azure OpenAI. Le richieste possono essere elaborate anche fuori dall’UE.
- Gli apprendimenti per il team, a meno che tu non li disattivi: ogni tanto vengono condivisi alcuni consigli generali, mai dati personali, dopo una verifica. Vedi [Condividere gli apprendimenti](share-learnings.md).
- Le segnalazioni di errore, a meno che tu non le disattivi: quando qualcosa non funziona, includono il tipo di errore e il punto del codice in cui si è verificato. Mai i tuoi messaggi, nomi o indirizzi. Vedi [Segnalazioni di errore](error-reports.md).
- Conteggi di utilizzo su una Machine ospitata: conteggi giornalieri di ciò che hai fatto, come le attività aperte o le email inviate, mai il loro contenuto; l’ora dell’ultimo uso di The Machine e dell’ultima attività gestita; la velocità di apertura del dashboard (solo tempi di caricamento, da telefono o computer, app o browser); e la velocità delle attività svolte dalla tua Machine (pochi numeri al giorno: frequenza e durata, e solo un’indicazione approssimativa del numero di messaggi).
- Puoi portare i tuoi dati con te o eliminarli: esporta tutto da **Impostazioni** › **Generale** oppure elimina la tua Machine e i suoi backup con un solo pulsante. Vedi [Annulla o elimina](cancel-and-delete.md).
- I nostri accessi vengono registrati: ogni volta che il nostro team consulta il report o i log della tua Machine ospitata. I proprietari e gli amministratori della Fleet lo vedono in **Movimenti**. Vedi [Fleet](fleet.md).

## Backup

Una Machine ospitata esegue il backup dei tuoi dati ogni notte. Il backup viene cifrato sulla tua Machine prima di essere trasferito e viene archiviato su Microsoft Azure nei Paesi Bassi (UE). Conserviamo gli ultimi 7 backup giornalieri, 4 settimanali e 3 mensili, per circa 3 mesi. Vengono eliminati quando elimini la tua Machine.

Possiamo aprirli? Sì, per ripristinare una Machine non funzionante: conserviamo la chiave, separata dai backup. I messaggi nel backup vengono cifrati una seconda volta con un’altra chiave, che conserviamo anche noi, tenuta al sicuro e mai inclusa nel backup.

Per conservare anche una tua chiave, usa **Crea una chiave di recupero** in **Backup**, da **Impostazioni** › **Generale** › **Esporta**. Viene creata sulla tua Machine e mostrata una sola volta, quindi non la vediamo mai. Da quella notte in poi, puoi usarla per aprire il backup e i suoi messaggi senza di noi.

Quando ripristini una Machine ospitata, restano eliminate le cose che hai eliminato o disattivato dopo il backup. La tua Machine ne conserva una breve registrazione, senza contenuti, accanto ai backup; durante il ripristino, la registrazione viene applicata prima dell’avvio della tua Machine.

La registrazione non copre gli ultimi 30 minuti prima della perdita di un server, un ripristino limitato (scelto dall’assistenza quando non è possibile usare la registrazione per intero) o le connessioni rimosse dopo una modifica della chiave.

I backup sono una rete di sicurezza, quindi conserva una copia personale di ciò che non vuoi perdere: **Tutto**, da **Impostazioni** › **Generale** › **Esporta**. Vedi [Trasferire su un altro computer](moving.md).

Sul tuo computer, attiva **Backup** da **Impostazioni** › **Generale** › **Esporta**. Ogni notte viene inviata una copia cifrata a un altro disco o server che scegli tu, e noi non ne conserviamo una copia. La chiave di recupero viene mostrata una sola volta: stampala o salvala lontano da questo computer. Senza di essa, non puoi aprire il backup.

Se un backup non riesce, per esempio perché il disco è scollegato, il tentativo viene ripetuto qualche ora dopo. Dopo tre giorni senza backup, ricevi un’attività, **Il tuo backup richiede attenzione**, con il motivo.

Le nuove chiavi di recupero hanno 14 gruppi di quattro. Le chiavi esistenti con nove gruppi continuano a funzionare.

Un ripristino non recupera mai ciò che hai eliminato o disattivato dopo il backup. Se non riesce a stabilire cosa è cambiato dopo il backup, si ferma, spiega il motivo e non modifica nulla. Se non riesce o viene interrotto a metà, annulla tutte le modifiche apportate. Dopo un arresto anomalo o un’interruzione di corrente, il ripristino te lo segnala: sposta la cartella dei dati, poi riprova.

Per ripristinare comunque, aggiungi `--restricted`. Verrà applicato tutto ciò di cui è ancora possibile fidarsi, ma potrebbero tornare alcuni elementi che hai eliminato nel frattempo. Perciò le IA collegate vengono disattivate e le attività di follow-up e gli apprendimenti restano in attesa. Inoltre, una Fleet di lavoro impostata su **Sempre** ti chiederà prima il consenso (i fatti brevi vengono inviati a **Mai**).

Anche la condivisione di ciò che ti riguarda viene disattivata: la condivisione di Team Graph, il Network, il lavoro nel second brain, le richieste di altre Machine, la ricerca dei contatti di lavoro e la condivisione delle richieste inviate ad Help. Non viene eliminato nulla e **Fallo** resta come l’avevi impostato. Gli elementi conservati o disattivati sono elencati in **Backup**, con il rispettivo nome: **Tieni** o **Rimetti** ciascuno.

Puoi anche usare un’esportazione di **Tutto** con una passphrase: conservala su un altro disco e importala per ripristinare i dati. Vedi [Per iniziare](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Livelli di sicurezza

**Standard** mantiene le impostazioni predefinite di oggi. **Prudente** non mostra testo nelle notifiche, non salva gli accessi e condivide meno. Conserva tutta la cronologia, come Standard. L’amministratore di una Fleet di lavoro può impostare la Fleet su Prudente. Vedi [Livelli di sicurezza](security-levels.md).

## Accesso

Per accedere al dashboard di una Machine ospitata serve una passkey oppure l’accesso con Google o Microsoft e un codice di autenticazione.

Nuovo dispositivo e passkey sul telefono? Premi **Usa la tua passkey**, scegli il telefono nella finestra che si apre e scansiona il codice. Poi puoi aggiungere una passkey per il nuovo dispositivo.

Non hai il telefono con te? Apri **Non hai il telefono con te? Ricevi un link via email** e premi **Inviami un link via email**. Apri il link sul nuovo dispositivo per aggiungere una passkey. Puoi usarlo una sola volta, entro 15 minuti e solo dopo aver effettuato l’accesso con Google o Microsoft su quel dispositivo. Puoi ricevere al massimo 3 link all’ora; ogni volta che aggiungi una passkey in questo modo, ricevi un’email.

Hai perso l’app di autenticazione? Accedi con Google o Microsoft. Nella pagina in cui ti viene chiesto il codice, apri **Hai perso l’app di autenticazione?** e premi **Inviami un link via email**. Funziona allo stesso modo. La vecchia app di autenticazione continua a funzionare finché non premi **Rimuovi l’app di autenticazione** nella pagina del tuo account, sotto **Sicurezza**.

## Connessioni

L’articolo di ogni connessione spiega cosa legge e cosa può inviare. Puoi disconnettere una connessione in qualsiasi momento: vedi [Connessioni](connections.md).

## Assistenza

L’assistenza viene eseguita sulla tua Machine e non può vedere i tuoi dati. Al team di The Machine viene inviato solo l’argomento di ogni domanda, mai le tue parole. Vedi [Chiedi ad Aiuto](help-chat.md#what-the-team-sees).

## Altro

- [Sicurezza](/security): come è stata progettata, cosa può e non può vedere il nostro personale e come cerchiamo eventuali problemi.
- [Informativa sulla privacy](/privacy) e [termini sul trattamento dei dati](/dpa).
- Hai trovato un problema di sicurezza? Consulta la [politica di sicurezza](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
