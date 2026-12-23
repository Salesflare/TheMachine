---
title: Sicurezza e privacy
area: security
summary: La tua Machine privata, email archiviate in forma crittografata e niente viene inviato senza il tuo consenso. Ecco una panoramica, con link di approfondimento.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 62cc22a181888392
---
## In breve

- La tua Machine, tutta per te: se è ospitata, funziona nel cloud dell’UE ed è riservata a te. Oppure puoi usarla sul tuo computer.
- Non leggiamo le tue email: i messaggi sono archiviati in forma crittografata e i nostri strumenti di assistenza non possono aprirli.
- Niente viene inviato senza il tuo consenso: la tua Machine legge e prepara bozze, ma decidi tu cosa inviare. Vedi [Fallo](do-it.md).
- I tuoi dati non vengono usati per addestrare l’IA: non addestriamo modelli di IA. Il tuo provider lavora con il tuo account e secondo i suoi termini. Se scegli l’IA inclusa, viene eseguita su Microsoft Azure OpenAI. Le richieste possono essere elaborate anche fuori dall’UE.
- Apprendimenti condivisi con il team, a meno che tu non li disattivi: ogni tanto vengono condivisi alcuni consigli generali, mai dati personali, dopo averli controllati. Vedi [Condividere gli apprendimenti](share-learnings.md).
- Segnalazioni di errore, a meno che tu non le disattivi: se qualcosa si rompe, viene segnalato il tipo di errore e il punto del codice in cui si è verificato. Mai i tuoi messaggi, nomi o indirizzi. Vedi [Segnalazioni di errore](error-reports.md).
- Dati di utilizzo su una Machine ospitata: conteggi giornalieri delle tue attività, ad esempio le attività aperte o le email inviate, mai il loro contenuto; l’ora dell’ultimo utilizzo di The Machine e dell’ultima attività gestita; e la velocità di apertura del dashboard (solo tempi di caricamento, da telefono o computer, app o browser).
- Porta i tuoi dati con te o eliminali: esporta tutto da **Impostazioni** › **Generale** oppure elimina la tua Machine e i suoi backup con un solo pulsante. Vedi [Annullare o eliminare](cancel-and-delete.md).
- Gli accessi del nostro team vengono registrati: ogni volta che qualcuno legge il report o i log della tua Machine ospitata. I proprietari e gli amministratori della Fleet possono consultarli in **Movimenti**. Vedi [Fleet](fleet.md).

## Backup

Una Machine ospitata esegue il backup dei tuoi dati ogni notte. Prima di lasciare la tua Machine, il backup viene crittografato e archiviato su Microsoft Azure nei Paesi Bassi (UE). Conserviamo gli ultimi 7 backup giornalieri, 4 settimanali e 3 mensili, quindi circa 3 mesi. Vengono eliminati quando elimini la tua Machine.

Possiamo aprirli? Sì, per ripristinare una Machine guasta: conserviamo la chiave separatamente dai backup. I messaggi contenuti in un backup vengono crittografati un’altra volta con una seconda chiave, che conserviamo anche noi, custodita separatamente e mai inclusa nel backup.

Per conservare anche una chiave tutta tua, usa **Crea una chiave di recupero** in **Backup**, in **Impostazioni** › **Generale** › **Esporta**. Viene creata sulla tua Machine e mostrata una sola volta, quindi non la vediamo mai. A partire da quella notte, ti permette di aprire il backup e i suoi messaggi senza di noi.

Quando ripristini una Machine ospitata, restano eliminate o disattivate anche le cose che hai eliminato o disattivato dopo il backup. La tua Machine conserva un breve registro di queste modifiche, senza contenuti, accanto ai backup, e lo applica prima di avviarsi.

Il registro non include gli ultimi 30 minuti prima della perdita di un server, un ripristino limitato (scelto dal team di assistenza quando non è possibile usare il registro per intero) o le connessioni rimosse dopo una modifica della chiave.

I backup sono una rete di sicurezza, quindi conserva una tua copia di ciò che non vuoi perdere: **Tutto**, in **Impostazioni** › **Generale** › **Esporta**. Vedi [Sposta su un altro computer](moving.md).

Sul tuo computer, attiva **Backup** in **Impostazioni** › **Generale** › **Esporta**. Ogni notte viene inviata una copia crittografata a un altro disco o server a tua scelta, e noi non ne conserviamo nessuna. La chiave di recupero viene mostrata una sola volta: stampala o salvala lontano da questo computer. Senza di essa non puoi aprire il backup.

Se un backup non va a buon fine, ad esempio perché il disco è scollegato, viene riprovato qualche ora dopo. Dopo tre giorni senza un backup, ricevi un’attività, **Il tuo backup richiede attenzione**, con il motivo.

Le nuove chiavi di recupero hanno 14 gruppi di quattro caratteri. Le chiavi esistenti con nove gruppi continuano a funzionare.

Un ripristino non recupera mai ciò che hai eliminato o disattivato dopo il backup. Se non riesce a determinare cosa è cambiato dopo il backup, si ferma, spiega il motivo e non modifica nulla. Se non riesce o viene interrotto a metà, annulla tutte le modifiche apportate. Dopo un arresto anomalo o un’interruzione di corrente, il ripristino te lo segnala: sposta la cartella dei dati e poi riprova.

Per ripristinare comunque, aggiungi `--restricted`. Verranno applicati i dati ancora attendibili, ma potrebbero ricomparire alcune cose che hai eliminato nel frattempo. Le IA collegate verranno disattivate, i promemoria successivi e gli apprendimenti resteranno in attesa della tua conferma e una Fleet ti chiederà prima di applicare **Sempre** (i fatti brevi passano a **Mai**).

Vengono disattivate anche le opzioni che condividono dati a tuo nome: la condivisione del Graph del team, il Network, il lavoro nel secondo cervello, le richieste che altre Machine possono fare, la ricerca dei contatti di lavoro e la condivisione delle richieste di aiuto. Non viene eliminato nulla e le impostazioni di Fallo restano come le hai configurate. Gli elementi conservati o disattivati sono elencati per nome in **Backup**: per ciascuno, **Tieni** o **Rimetti**.

Puoi anche usare un’esportazione di **Tutto** protetta da passphrase: conservala su un altro disco e importala per ripristinare i dati. Vedi [Per iniziare](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Livelli di sicurezza

**Standard** mantiene le impostazioni predefinite attuali. **Prudente** non mostra testo nelle notifiche, non salva gli accessi e condivide meno dati. Conserva tutta la cronologia, come Standard. L’amministratore di una Fleet di lavoro può impostare la Fleet su Prudente. Vedi [Livelli di sicurezza](security-levels.md).

## Accesso

Per aprire un dashboard ospitato serve una passkey oppure l’accesso con Google o Microsoft insieme a un codice di autenticazione.

Nuovo dispositivo e passkey sul telefono? Premi **Usa la tua passkey**, scegli il telefono nella finestra che si apre e scansiona il codice. Poi puoi aggiungere una passkey per il nuovo dispositivo.

Non hai il telefono con te? Apri **Non hai il telefono con te? Ricevi un link via email** e premi **Inviami un link via email**. Apri il link sul nuovo dispositivo per aggiungere una passkey. Il link si può usare una sola volta, entro 15 minuti e solo dopo aver effettuato l’accesso con Google o Microsoft su quel dispositivo. Puoi riceverne al massimo 3 all’ora. Ogni volta che aggiungi una passkey in questo modo, ricevi un’email.

## Connessioni

L’articolo di ogni connessione spiega cosa legge e cosa può inviare. Puoi scollegare qualsiasi connessione in qualunque momento: vedi [Connessioni](connections.md).

## Assistenza

L’assistenza funziona sulla tua Machine e non può vedere i tuoi dati. Al team di The Machine viene inviato solo l’argomento di ogni domanda, mai le tue parole. Vedi [Chiedi ad Aiuto](help-chat.md#what-the-team-sees).

## Altro

- [Sicurezza](/security): come è costruita, cosa il nostro staff può e non può vedere e come cerchiamo eventuali problemi.
- [Informativa sulla privacy](/privacy) e [termini sul trattamento dei dati](/dpa).
- Hai trovato un problema di sicurezza? Consulta le [norme di sicurezza](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
