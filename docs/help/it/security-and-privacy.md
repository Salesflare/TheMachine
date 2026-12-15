---
title: Sicurezza e privacy
area: security
summary: La tua Machine privata, la posta archiviata in modo cifrato e niente viene inviato senza il tuo OK. Ecco una sintesi, con i link per saperne di più.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 6d80872ee32156bc
---
## In breve

- La tua Machine, solo per te: se è ospitata, funziona nel cloud dell’UE e non è mai condivisa. Oppure puoi eseguirla sul tuo computer.
- Non leggiamo le tue email: i messaggi sono archiviati in modo cifrato e i nostri strumenti di assistenza non possono aprirli.
- Niente viene inviato senza il tuo OK: la tua Machine legge e prepara bozze, ma sei tu a decidere cosa inviare. Scopri [Fallo](do-it.md).
- I tuoi dati non vengono usati per addestrare l’IA: non abbiamo una nostra IA. Il tuo provider opera con il tuo account e secondo i suoi termini.
- Gli apprendimenti per il team, a meno che tu non li disattivi: di tanto in tanto vengono condivisi alcuni suggerimenti generali, niente di personale, dopo una verifica. Scopri [Condividere gli apprendimenti](share-learnings.md).
- Le segnalazioni di errore, a meno che tu non le disattivi: quando qualcosa non funziona, vengono condivisi il tipo di errore e il punto del codice in cui si è verificato. Mai i tuoi messaggi, nomi o indirizzi. Scopri [Segnalazioni di errore](error-reports.md).
- Conteggi di utilizzo su una Machine ospitata: conteggi giornalieri delle tue attività, come le attività aperte o le email inviate, mai il loro contenuto; l’ora dell’ultimo utilizzo di The Machine e dell’ultima attività gestita; e il tempo necessario per aprire la dashboard, solo i tempi di caricamento, da telefono o computer, app o browser.
- Porta i tuoi dati con te o cancellali: esporta tutto da **Impostazioni** › **Generale**, oppure elimina la tua Machine e i relativi backup con un solo pulsante. Scopri [Annullare o eliminare](cancel-and-delete.md).
- I nostri accessi vengono registrati: ogni volta che il nostro team consulta il report della tua Machine ospitata o i suoi log. Chi possiede una Fleet e gli amministratori possono vederli in **Movimenti**. Scopri [Fleet](fleet.md).

## Backup

Una Machine ospitata esegue ogni notte il backup dei tuoi dati. Il backup viene cifrato sulla tua Machine prima di essere trasferito e archiviato in Microsoft Azure nei Paesi Bassi, nell’UE. Conserviamo gli ultimi 7 backup giornalieri, 4 settimanali e 3 mensili, per un totale di circa 3 mesi. I backup vengono eliminati insieme alla tua Machine.

Possiamo aprirli? Sì, per ripristinare una Machine che non funziona: conserviamo la chiave separatamente dai backup. I messaggi inclusi in un backup sono cifrati un’altra volta con una seconda chiave, che conserviamo anche noi, custodita separatamente e mai inclusa nel backup.

Per avere anche una chiave tua, usa **Crea una chiave di recupero** in **Backup**, da **Impostazioni** › **Generale** › **Esporta**. Viene generata sulla tua Machine e mostrata una sola volta, quindi non la vediamo mai. Da quella notte in poi, puoi usarla per aprire il backup e i suoi messaggi senza di noi.

Quando ripristini una Machine ospitata, restano eliminate o disattivate anche le cose che hai eliminato o disattivato dopo il backup. La tua Machine ne conserva un breve registro, senza contenuti, accanto ai backup; durante il ripristino, il registro viene applicato prima dell’avvio della Machine.

Il registro non copre gli ultimi 30 minuti prima della perdita di un server, un ripristino limitato, scelto dall’assistenza quando il registro non può essere applicato del tutto, né le connessioni rimosse dopo una modifica della chiave.

I backup sono una rete di sicurezza, quindi conserva una copia personale di ciò che non vuoi perdere: **Tutto**, da **Impostazioni** › **Generale** › **Esporta**. Scopri [Sposta su un altro computer](moving.md).

Su un computer personale, attiva **Backup** da **Impostazioni** › **Generale** › **Esporta**. Ogni notte, una copia cifrata viene salvata su un altro disco o server che scegli tu; noi non ne conserviamo una copia. La chiave di recupero viene mostrata una sola volta: stampala o salvala lontano da questo computer. Senza di essa non puoi aprire il backup.

Le nuove chiavi di recupero hanno 14 gruppi di quattro caratteri. Le chiavi esistenti con nove gruppi continuano a funzionare.

Un ripristino non recupera mai ciò che hai eliminato o disattivato dopo il backup. Se non riesce a capire cosa è cambiato dopo il backup, si ferma, spiega il motivo e non modifica nulla. Se non va a buon fine o viene interrotto a metà, annulla tutto ciò che aveva ripristinato. Dopo un arresto anomalo o un’interruzione di corrente, il ripristino te lo segnala: sposta la cartella dei dati e poi riprova.

Per procedere comunque con il ripristino, aggiungi `--restricted`. Verrà applicato ciò di cui ci si può ancora fidare, ma potrebbero ricomparire alcune cose che hai eliminato nel frattempo. Per questo le IA collegate vengono disattivate, i promemoria e gli apprendimenti restano in attesa del tuo intervento, e l’impostazione **Sempre** di una Fleet ti chiede prima il permesso. I fatti brevi vengono impostati su **Mai**.

Vengono disattivate anche le condivisioni a tuo nome: la condivisione del Graph del team, il Network, il lavoro nel secondo cervello, le richieste che altre Machine possono fare, la ricerca dei contatti di lavoro e la condivisione delle richieste inviate all’assistenza. Non viene eliminato nulla e **Fallo** resta come l’avevi impostato. Puoi vedere ciò che è stato mantenuto o disattivato in **Backup**, con il nome di ogni elemento e l’opzione **Tieni** o **Rimetti**.

Puoi anche esportare **Tutto** con una passphrase: conservalo su un altro disco e importalo per ripristinare i dati. Scopri [Per iniziare](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Livelli di sicurezza

**Standard** mantiene le impostazioni predefinite attuali. **Prudente** non mostra testo nelle notifiche, non salva gli accessi e condivide meno dati. Conserva tutta la cronologia, come **Standard**. Chi amministra una Fleet di lavoro può impostarla su Prudente. Scopri [Livelli di sicurezza](security-levels.md).

## Accesso

Per aprire una dashboard ospitata serve una passkey, oppure l’accesso con Google o Microsoft e un codice dell’app di autenticazione.

Nuovo dispositivo e passkey sul telefono? Premi **Usa la tua passkey**, scegli il telefono nella finestra che si apre e scansiona il codice. Poi puoi aggiungere una passkey per il nuovo dispositivo.

Non hai il telefono con te? Apri **Non hai il telefono con te? Ricevi un link via email** e premi **Inviami un link via email**. Apri il link sul nuovo dispositivo per aggiungervi una passkey. Puoi usarlo una sola volta, entro 15 minuti e solo dopo aver effettuato l’accesso con Google o Microsoft su quel dispositivo. Puoi ricevere al massimo 3 link all’ora e riceverai un’email ogni volta che aggiungi una passkey in questo modo.

## Connessioni

L’articolo di ogni connessione spiega cosa legge e cosa può inviare. Puoi scollegare qualsiasi connessione in qualsiasi momento: scopri [Connessioni](connections.md).

## Assistenza

L’assistenza funziona sulla tua Machine e non può vedere i tuoi dati. Al team di The Machine viene inviato solo l’argomento di ogni domanda, mai le tue parole. Scopri [Chiedi aiuto](help-chat.md#what-the-team-sees).

## Altro

- [Sicurezza](/security): come è stata progettata, cosa può e non può vedere il nostro personale e come cerchiamo eventuali problemi.
- [Informativa sulla privacy](/privacy) e [termini sul trattamento dei dati](/dpa).
- Hai trovato un problema di sicurezza? Consulta la [politica di sicurezza](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
