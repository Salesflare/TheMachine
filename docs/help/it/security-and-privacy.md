---
title: Sicurezza e privacy
area: security
summary: La tua Machine privata, le email archiviate in modo cifrato e niente viene inviato senza il tuo OK. In breve, con i link.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: a66fc66804b48b27
---
## In breve

- La tua Machine privata: se ospitata, funziona nel cloud dell’UE solo per te, senza essere condivisa. Oppure puoi usarla sul tuo computer.
- Non leggiamo le tue email: i messaggi sono archiviati in modo cifrato e i nostri strumenti di assistenza non possono aprirli.
- Niente viene inviato senza il tuo OK: la tua Machine legge e prepara bozze, ma decidi tu cosa inviare. Vedi [Fallo](do-it.md).
- I tuoi dati non vengono usati per addestrare l’IA: non abbiamo una nostra IA. Il tuo provider opera con il tuo account e secondo i suoi termini.
- Apprendimenti per il team, a meno che tu non li disattivi: ogni tanto vengono condivisi alcuni consigli generali, mai informazioni personali, e li controlli prima che vengano inviati. Vedi [Condividere gli apprendimenti](share-learnings.md).
- Segnalazioni di errore, a meno che tu non le disattivi: quando qualcosa si rompe, inviamo il tipo di errore e il punto del codice in cui si è verificato. Mai i tuoi messaggi, nomi o indirizzi. Vedi [Segnalazioni di errore](error-reports.md).
- Conteggi di utilizzo su una Machine ospitata: conteggi giornalieri delle tue attività, come le attività aperte o le email inviate, mai il loro contenuto, e il tempo necessario per aprire la tua dashboard. Raccogliamo solo i tempi di caricamento, da telefono o computer, app o browser.
- Puoi portare via i tuoi dati o eliminarli: esporta tutto da **Impostazioni** › **Generale** oppure elimina la tua Machine e i relativi backup con un solo pulsante. Vedi [Disdici o elimina](cancel-and-delete.md).
- I nostri accessi vengono registrati: ogni volta che il nostro team consulta il report o i log della tua Machine ospitata. I proprietari e gli amministratori di Fleet li vedono in **Movimenti**. Vedi [Fleet](fleet.md).

## Backup

Una Machine ospitata crea un backup dei tuoi dati ogni notte. Il backup viene cifrato sulla tua Machine prima di essere trasferito e viene archiviato su Microsoft Azure nei Paesi Bassi (UE). Conserviamo gli ultimi 7 backup giornalieri, 4 settimanali e 3 mensili, per circa 3 mesi. Vengono eliminati quando elimini la tua Machine.

Possiamo aprirli? Sì, per ripristinare una Machine guasta: conserviamo la chiave separatamente dai backup. I messaggi inclusi in un backup vengono cifrati un’altra volta con una seconda chiave, che conserviamo anche noi, tenendola al sicuro e fuori dal backup.

Se vuoi conservare anche una chiave personale, usa **Crea una chiave di recupero** in **Backup**, sotto **Impostazioni** › **Generale** › **Esporta**. Viene creata sulla tua Machine e mostrata una sola volta, quindi non la vediamo mai. Da quella notte in poi, puoi usarla per aprire il backup e i relativi messaggi senza di noi.

Quando ripristini una Machine ospitata, restano eliminate o disattivate anche le cose che hai eliminato o disattivato dopo il backup. La tua Machine ne conserva un breve registro, senza contenuti, accanto ai backup, e lo applica prima di avviarsi.

Il registro non include gli ultimi 30 minuti prima che un server venga perso, un ripristino limitato (scelto dall’assistenza quando non è possibile usare tutto il registro) o le connessioni rimosse dopo una modifica della chiave.

I backup sono una rete di sicurezza, quindi conserva una copia personale di ciò che non vuoi perdere: **Tutto**, in **Impostazioni** › **Generale** › **Esporta**. Vedi [Sposta su un altro computer](moving.md).

Sul tuo computer, attiva **Backup** in **Impostazioni** › **Generale** › **Esporta**. Ogni notte viene inviata una copia cifrata a un altro disco o server che scegli tu. Noi non ne conserviamo alcuna copia. La chiave di recupero viene mostrata una sola volta: stampala o salvala lontano da questo computer. Senza di essa, non puoi aprire il backup.

Le nuove chiavi di recupero hanno 14 gruppi di quattro caratteri. Le chiavi esistenti con nove gruppi continuano a funzionare.

Il ripristino non recupera mai ciò che hai eliminato o disattivato dopo il backup. Se non riesce a capire cosa è cambiato dopo il backup, si ferma, spiega il motivo e non modifica nulla. Se non riesce o viene interrotto a metà, annulla tutto ciò che aveva ripristinato. Dopo un arresto anomalo o un’interruzione di corrente, il ripristino te lo segnala: sposta la cartella dei dati e riprova.

Per ripristinare comunque, aggiungi `--restricted`. Verrà applicato tutto ciò di cui è ancora possibile fidarsi, ma potrebbero ricomparire alcune cose che hai eliminato da allora. Per questo, le IA collegate vengono disattivate, i promemoria e gli apprendimenti restano in attesa del tuo intervento e l’impostazione **Sempre** di Fleet ti chiede prima conferma (i fatti brevi vengono impostati su **Mai**).

Anche le opzioni di condivisione sono disattivate: condivisione di Graph del team, Network, lavoro nel secondo cervello, richieste da parte di altre Machine, ricerca dei contatti di lavoro e condivisione delle domande rivolte ad Aiuto. Non viene eliminato nulla e Fallo resta come l’avevi impostato. In **Backup** trovi l’elenco di ciò che è stato mantenuto o disattivato, con il nome di ogni elemento: scegli **Tieni** o **Rimetti**.

Puoi anche usare un’esportazione di **Tutto** con una passphrase: conservala su un altro disco e importala per ripristinare i dati. Vedi [Per iniziare](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Livelli di sicurezza

**Standard** mantiene le impostazioni predefinite attuali. **Prudente** non mostra testo nelle notifiche, non salva gli accessi e condivide meno dati. Conserva tutta la cronologia, come Standard. L’amministratore di una Fleet di lavoro può impostare Fleet su Prudente. Vedi [Livelli di sicurezza](security-levels.md).

## Accesso

Per accedere a una dashboard ospitata serve una passkey oppure l’accesso con Google o Microsoft e un codice di autenticazione.

Nuovo dispositivo e passkey sul telefono? Premi **Usa la tua passkey**, scegli il telefono nella finestra che si apre e scansiona il codice. Poi puoi aggiungere una passkey per il nuovo dispositivo.

Non hai il telefono con te? Apri **Non hai il telefono con te? Ricevi un link via email** e premi **Inviami un link via email**. Apri il link sul nuovo dispositivo per aggiungere una passkey. Il link può essere usato una sola volta, per 15 minuti, e solo dopo aver effettuato l’accesso con Google o Microsoft su quel dispositivo. Puoi riceverne al massimo 3 all’ora e ricevi un’email ogni volta che aggiungi una passkey in questo modo.

## Connessioni

L’articolo di ogni connessione spiega cosa legge e cosa può inviare. Puoi disconnettere qualsiasi connessione in ogni momento: vedi [Connessioni](connections.md).

## Aiuto

Aiuto funziona sulla tua Machine e non può vedere i tuoi dati. Al team di The Machine viene inviato solo l’argomento di ogni domanda, mai quello che scrivi. Vedi [Chiedi aiuto](help-chat.md#what-the-team-sees).

## Altro

- [Sicurezza](/security): come è stato realizzato il prodotto, cosa può e non può vedere il nostro staff e come cerchiamo eventuali problemi.
- [Informativa sulla privacy](/privacy) e [termini sul trattamento dei dati](/dpa).
- Hai trovato un problema di sicurezza? Consulta la [politica di sicurezza](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
