---
title: Sicurezza e privacy
area: security
summary: La tua Machine privata, email conservate in forma crittografata e niente viene inviato senza il tuo OK. Ecco il riepilogo, con i link per saperne di più.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: e86d26184149753c
---
## In breve

- La tua Machine privata: se è ospitata, gira nel cloud dell’UE, solo per te, e non viene mai condivisa. Oppure puoi farla girare sul tuo computer.
- Non leggiamo le tue email: i messaggi sono conservati in forma crittografata e i nostri strumenti di assistenza non possono aprirli.
- Niente viene inviato senza il tuo OK: la tua Machine legge e prepara bozze, ma decidi tu cosa inviare. Vedi [Fallo](do-it.md).
- I dati non vengono usati per addestrare l’IA: non addestriamo modelli di IA. Il provider lavora con il tuo account e secondo i suoi termini. Se scegli l’IA inclusa, viene eseguita su Microsoft Azure OpenAI. Le richieste possono essere elaborate anche al di fuori dell’UE.
- Apprendimenti per il team, a meno che tu non li disattivi: di tanto in tanto, alcuni consigli generali, niente di personale, vengono controllati prima di essere condivisi. Vedi [Condividere gli apprendimenti](share-learnings.md).
- Segnalazioni di errore, a meno che tu non le disattivi: quando qualcosa non funziona, vengono segnalati il tipo di errore e il punto del codice in cui si è verificato. Mai i tuoi messaggi, nomi o indirizzi. Vedi [Segnalazioni di errore](error-reports.md).
- Conteggi di utilizzo su una Machine ospitata: conteggi giornalieri delle tue attività, come le attività aperte o le email inviate, mai il loro contenuto; l’ora dell’ultimo utilizzo di The Machine e dell’ultima attività gestita; la velocità di apertura del dashboard (solo tempi di caricamento, per telefono o computer, app o browser); e la velocità del lavoro svolto dalla tua Machine (alcuni numeri al giorno: quante volte e per quanto tempo, e solo un’indicazione approssimativa del fatto che gestisca pochi o molti messaggi).
- Porta i tuoi dati con te o eliminali: esporta tutto da **Impostazioni** › **Generale** oppure elimina la tua Machine e i suoi backup con un solo pulsante. Vedi [Annullare o eliminare](cancel-and-delete.md).
- Ogni accesso del nostro team viene registrato: ogni volta che qualcuno legge la segnalazione o i log della tua Machine ospitata. Chi possiede una Fleet e gli amministratori possono vederli in **Movimenti**. Vedi [Fleet](fleet.md).

## Backup

Una Machine ospitata esegue il backup dei tuoi dati ogni notte. Il backup viene crittografato sulla tua Machine prima di essere trasferito e conservato in Microsoft Azure nei Paesi Bassi (UE). Vengono conservati gli ultimi 7 backup giornalieri, 4 settimanali e 3 mensili, per un totale di circa 3 mesi. Vengono eliminati quando elimini la tua Machine.

Possiamo aprirli? Sì, per ripristinare una Machine che non funziona: conserviamo la chiave separatamente dai backup. I messaggi contenuti in un backup sono crittografati un’altra volta con una seconda chiave, che conserviamo anche noi, sigillata e mai inclusa nel backup.

Per conservare anche una chiave personale, usa **Crea una chiave di recupero** in **Backup**, in **Impostazioni** › **Generale** › **Esporta**. La chiave viene creata sulla tua Machine e mostrata una sola volta, quindi non la vediamo mai. Da quella notte in poi, ti permette di aprire il backup e i suoi messaggi senza di noi.

Quando ripristini una Machine ospitata, restano eliminate o disattivate anche le cose che hai eliminato o disattivato dopo il backup. La tua Machine ne conserva un breve registro, senza contenuti, accanto ai backup. Prima di avviare la Machine, il ripristino applica questo registro.

Il registro non include gli ultimi 30 minuti prima della perdita di un server, un ripristino limitato (scelto dall’assistenza quando non è possibile usare tutto il registro) o le connessioni rimosse dopo una modifica della chiave.

I backup sono una rete di sicurezza, quindi conserva una copia personale di ciò che non vuoi perdere: **Tutto**, in **Impostazioni** › **Generale** › **Esporta**. Vedi [Sposta su un altro computer](moving.md).

Sul tuo computer, attiva **Backup** in **Impostazioni** › **Generale** › **Esporta**. Ogni notte, una copia crittografata viene inviata a un altro disco o server che scegli tu, e noi non ne conserviamo nessuna. La chiave di recupero viene mostrata una sola volta: stampala o salvala lontano da questo computer. Senza di essa, non è possibile aprire il backup.

Se un backup non riesce, per esempio perché il disco è scollegato, il tentativo viene ripetuto qualche ora dopo. Dopo tre giorni senza backup, ricevi un’attività, **Il tuo backup richiede attenzione**, con il motivo.

Le nuove chiavi di recupero hanno 14 gruppi di quattro caratteri. Le chiavi esistenti con nove gruppi continuano a funzionare.

Un ripristino non recupera mai ciò che hai eliminato o disattivato dopo il backup. Se non riesce a stabilire cosa è cambiato dopo il backup, si interrompe, spiega il motivo e non modifica nulla. Se il ripristino non riesce o viene interrotto a metà, annulla tutto ciò che ha applicato. Dopo un arresto anomalo o un’interruzione di corrente, il ripristino te lo segnala: sposta la cartella dei dati, poi riprova a ripristinare.

Per ripristinare comunque, aggiungi `--restricted`. Vengono applicati i dati di cui ci si può ancora fidare, ma alcuni elementi che hai eliminato da allora potrebbero tornare. Le IA collegate vengono quindi disattivate, i promemoria e gli apprendimenti restano in attesa e una Fleet ti chiede prima di applicare **Sempre** (i fatti brevi passano a **Mai**).

Anche la condivisione è disattivata: la condivisione di Team Graph, Network, Work nel secondo cervello, ciò che possono chiedere altre Machine, la ricerca dei contatti di lavoro e la condivisione delle richieste inviate ad Help. Non viene eliminato nulla e le impostazioni di Fallo restano come le avevi configurate. Ciò che il ripristino ha mantenuto o disattivato è elencato in **Backup**, con il nome di ogni elemento: **Tieni** o **Rimetti**.

Puoi ripristinare anche un’esportazione di **Tutto** protetta da una passphrase: conservala su un altro disco e importala per ripristinare i dati. Vedi [Per iniziare](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Livelli di sicurezza

**Standard** mantiene le impostazioni predefinite di oggi. **Prudente** non mostra testo nelle notifiche, non salva gli accessi e condivide meno dati. Conserva tutta la cronologia, come Standard. Chi amministra una Fleet di lavoro può impostare la Fleet su Prudente. Vedi [Livelli di sicurezza](security-levels.md).

## Accesso

Per aprire un dashboard ospitato serve una passkey oppure l’accesso con Google o Microsoft e un codice dell’app di autenticazione.

Nuovo dispositivo e passkey sul telefono? Premi **Usa la tua passkey**, scegli il telefono nella finestra che si apre e scansiona il codice. Poi puoi aggiungere una passkey per il nuovo dispositivo.

Non hai il telefono con te? Apri **Non hai il telefono con te? Ricevi un link via email** e premi **Mandami un link via email**. Apri il link sul nuovo dispositivo per aggiungere una passkey. Il link funziona una sola volta, per 15 minuti, e solo dopo aver effettuato l’accesso con Google o Microsoft su quel dispositivo. Puoi riceverne al massimo 3 all’ora. Ricevi un’email ogni volta che aggiungi una passkey in questo modo.

## Connessioni

L’articolo di ogni connessione spiega cosa legge e cosa può inviare. Puoi disconnettere qualsiasi connessione in qualunque momento: vedi [Connessioni](connections.md).

## Assistenza

L’assistenza gira sulla tua Machine e non può vedere i tuoi dati. Al team di The Machine arriva solo l’argomento di ogni domanda, mai ciò che scrivi. Vedi [Chiedi ad Aiuto](help-chat.md#what-the-team-sees).

## Altro

- [Sicurezza](/security): come è stato realizzato il prodotto, cosa può e non può vedere il nostro personale e come cerchiamo eventuali problemi.
- [Informativa sulla privacy](/privacy) e [termini sul trattamento dei dati](/dpa).
- Hai trovato un problema di sicurezza? Vedi le [regole per la segnalazione di problemi di sicurezza](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
