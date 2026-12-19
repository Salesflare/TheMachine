---
title: Sicurezza e privacy
area: security
summary: La tua Machine privata, email archiviate in forma cifrata e niente viene inviato senza il tuo OK. In breve, con link.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 3a29681b14f71494
---
## In breve

- La tua Machine: se è ospitata, gira nel cloud dell’UE, solo per te e mai condivisa. Oppure puoi usarla sul tuo computer.
- Non leggiamo le tue email: i messaggi sono archiviati in forma cifrata e i nostri strumenti di assistenza non possono aprirli.
- Niente viene inviato senza il tuo OK: legge e prepara bozze, ma decidi tu cosa inviare. Vedi [Fallo](do-it.md).
- I tuoi dati non vengono usati per addestrare l’IA: non addestriamo modelli di IA. Il tuo provider opera con il tuo account e secondo i suoi termini. Se scegli l’IA inclusa, viene eseguita su Microsoft Azure OpenAI nell’UE.
- Apprendimenti per il team, a meno che tu non li disattivi: ogni tanto condividiamo alcuni consigli generali, niente di personale, e li controlliamo prima di inviarli. Vedi [Condividere gli apprendimenti](share-learnings.md).
- Segnalazioni di errore, a meno che tu non le disattivi: quando qualcosa non funziona, includono il tipo di errore e il punto del codice in cui si è verificato. Mai i tuoi messaggi, nomi o indirizzi. Vedi [Segnalazioni di errore](error-reports.md).
- Conteggi di utilizzo su una Machine ospitata: conteggi giornalieri di quello che hai fatto, come attività aperte o email inviate, mai il loro contenuto; l’ora dell’ultimo utilizzo di The Machine e dell’ultima attività gestita; e la velocità di apertura della dashboard, misurata solo in base ai tempi di caricamento, su telefono o computer, app o browser.
- Portala con te o eliminala: esporta tutto da **Impostazioni** › **Generale** oppure elimina la tua Machine e i suoi backup con un solo pulsante. Vedi [Annullare o eliminare](cancel-and-delete.md).
- I nostri accessi vengono registrati ogni volta che il team legge la segnalazione della tua Machine ospitata o i suoi log. Chi possiede una Fleet e chi la amministra può vederli in **Movimenti**. Vedi [Fleet](fleet.md).

## Backup

Una Machine ospitata esegue il backup dei tuoi dati ogni notte. Il backup viene cifrato sulla tua Machine prima di essere trasferito e archiviato in Microsoft Azure nei Paesi Bassi (UE). Conserviamo gli ultimi 7 backup giornalieri, 4 settimanali e 3 mensili, per circa 3 mesi. Vengono eliminati quando elimini la tua Machine.

Possiamo aprirli? Sì, per ripristinare una Machine non funzionante: conserviamo la chiave separatamente dai backup. I messaggi contenuti in un backup sono cifrati un’altra volta con una seconda chiave, che conserviamo anche noi, custodita separatamente e mai inclusa nel backup.

Se vuoi conservare anche una chiave personale, usa **Crea una chiave di recupero** in **Backup**, da **Impostazioni** › **Generale** › **Esporta**. La chiave viene creata sulla tua Machine e mostrata una sola volta, quindi non la vediamo mai. Da quella notte in poi ti permette di aprire il backup e i suoi messaggi senza di noi.

Il ripristino di una Machine ospitata mantiene anche le eliminazioni e le disattivazioni effettuate dopo il backup. La tua Machine conserva un breve registro, senza contenuti, accanto ai backup, e lo applica prima di avviarsi.

Il registro non include gli ultimi 30 minuti prima che un server venga perso, un ripristino limitato (scelto dall’assistenza quando non è possibile usare tutto il registro) o le Connessioni rimosse dopo una modifica della chiave.

I backup sono una rete di sicurezza, quindi conserva una copia personale di ciò che non vuoi perdere: **Tutto**, da **Impostazioni** › **Generale** › **Esporta**. Vedi [Sposta su un altro computer](moving.md).

Sul tuo computer, attiva **Backup** da **Impostazioni** › **Generale** › **Esporta**. Ogni notte viene inviata una copia cifrata a un altro disco o a un server scelto da te, e noi non ne conserviamo una copia. La chiave di recupero viene mostrata una sola volta: stampala o salvala lontano da questo computer. Senza, non potrai aprire il backup.

Le nuove chiavi di recupero hanno 14 gruppi di quattro caratteri. Le chiavi esistenti con nove gruppi continuano a funzionare.

Il ripristino non recupera mai ciò che hai eliminato o disattivato dopo il backup. Se non riesce a capire cosa è cambiato dopo il backup, si interrompe, spiega il motivo e non modifica nulla. Se non riesce o viene interrotto a metà, annulla tutto ciò che ha ripristinato. Dopo un arresto anomalo o un’interruzione di corrente, il ripristino te lo segnala: sposta la cartella dei dati e poi riprova.

Per ripristinare comunque, aggiungi `--restricted`. Verranno applicati i dati ancora attendibili, ma alcuni elementi che hai eliminato da allora potrebbero tornare. Le IA connesse verranno disattivate, i promemoria e gli apprendimenti resteranno in attesa e l’opzione **Sempre** di una Fleet ti chiederà prima il tuo OK (le informazioni sintetiche verranno impostate su **Mai**).

Anche le opzioni di condivisione saranno disattivate: la condivisione di Graph del team, il Network, il lavoro nel secondo cervello, le richieste che altre Machine possono fare, la ricerca di contatti di lavoro e la condivisione delle richieste inviate a Help. Non viene eliminato niente e Fallo resta come l’hai impostato. Ciò che è stato conservato o disattivato è elencato in **Backup**, con il nome di ogni elemento: **Tieni** o **Rimetti**.

Puoi anche esportare **Tutto** con una passphrase: conserva il file su un altro disco e importalo per ripristinare i dati. Vedi [Per iniziare](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Livelli di sicurezza

**Standard** mantiene le impostazioni predefinite di oggi. **Prudente** non mostra testo nelle notifiche, non salva gli accessi e condivide meno dati. Conserva tutta la cronologia, come Standard. Chi amministra una Fleet di lavoro può impostare la Fleet su Prudente. Vedi [Livelli di sicurezza](security-levels.md).

## Accesso

Per accedere alla dashboard ospitata serve una passkey oppure l’accesso con Google o Microsoft e un codice di autenticazione.

Nuovo dispositivo e passkey sul telefono? Premi **Usa la tua passkey**, scegli il telefono nella finestra che si apre e scansiona il codice. Poi puoi aggiungere una passkey per il nuovo dispositivo.

Non hai il telefono con te? Apri **Non hai il telefono con te? Ricevi un link via email** e premi **Inviami un link via email**. Apri il link sul nuovo dispositivo per aggiungere una passkey. Il link si può usare una sola volta, dura 15 minuti ed è valido solo dopo aver effettuato l’accesso con Google o Microsoft su quel dispositivo. Puoi riceverne al massimo 3 all’ora e riceverai un’email ogni volta che aggiungi una passkey in questo modo.

## Connessioni

L’articolo di ogni Connessione spiega cosa legge e cosa può inviare. Puoi disconnetterle in qualsiasi momento: vedi [Connessioni](connections.md).

## Assistenza

L’assistenza funziona sulla tua Machine e non può vedere i tuoi dati. Al team di The Machine viene inviato solo l’argomento di ogni domanda, mai quello che scrivi. Vedi [Chiedi ad Aiuto](help-chat.md#what-the-team-sees).

## Altro

- [Sicurezza](/security): come è stata progettata, cosa può e non può vedere il nostro personale e come cerchiamo eventuali problemi.
- [Informativa sulla privacy](/privacy) e [termini sul trattamento dei dati](/dpa).
- Hai trovato un problema di sicurezza? Consulta la [politica di sicurezza](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
