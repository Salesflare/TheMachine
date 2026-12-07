---
title: Sicurezza e privacy
area: security
summary: La tua Machine privata, la posta archiviata in forma crittografata e niente viene inviato senza il tuo consenso. In breve, con i link di approfondimento.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 10533321a0215d3b
---
## In breve

- La tua Machine: se è ospitata, gira nel cloud dell’UE, solo per te e mai condivisa. Oppure puoi usarla sul tuo computer.
- Non leggiamo le tue email: i messaggi sono archiviati in forma crittografata e i nostri strumenti di assistenza non possono aprirli.
- Niente viene inviato senza il tuo consenso: la tua Machine legge e prepara bozze, ma decidi tu cosa inviare. Vedi [Fallo](do-it.md).
- I tuoi dati non vengono usati per addestrare l’IA: non abbiamo una nostra IA. Il tuo provider opera con il tuo account e secondo i suoi termini.
- Apprendimenti per il team, a meno che tu non li disattivi: ogni tanto vengono condivisi alcuni consigli generali, senza dati personali, dopo averli controllati. Vedi [Condividere gli apprendimenti](share-learnings.md).
- Segnalazioni di errore, a meno che tu non le disattivi: quando qualcosa non funziona, vengono segnalati il tipo di errore e il punto del codice in cui si è verificato. Mai i tuoi messaggi, nomi o indirizzi. Vedi [Segnalazioni di errore](error-reports.md).
- Conteggi di utilizzo su una Machine ospitata: conteggi giornalieri delle tue attività, come le attività aperte o le email inviate, mai il loro contenuto. Viene anche registrato il tempo di apertura della dashboard, solo in base al dispositivo, telefono o computer, e all’app o al browser.
- Puoi portare i tuoi dati con te o eliminarli: esporta tutto da **Impostazioni** › **Generale**, oppure elimina la tua Machine e i suoi backup con un solo pulsante. Vedi [Disdici o elimina](cancel-and-delete.md).
- I nostri accessi vengono registrati: ogni volta che il nostro team legge il report o i log della tua Machine ospitata. I proprietari e gli amministratori di Fleet possono consultarli in **Movimenti**. Vedi [Fleet](fleet.md).

## Backup

Una Machine ospitata esegue il backup dei tuoi dati ogni notte. Il backup viene crittografato sulla tua Machine prima di essere trasferito e archiviato in Microsoft Azure nei Paesi Bassi (UE). Vengono conservati gli ultimi 7 backup giornalieri, 4 settimanali e 3 mensili, per circa 3 mesi. Vengono eliminati quando elimini la tua Machine.

Possiamo aprirli? Sì, per ripristinare una Machine che non funziona: conserviamo la chiave separatamente dai backup. I messaggi nel backup vengono crittografati una seconda volta, con un’altra chiave che conserviamo anche noi, sigillata e mai inclusa nel backup.

Per conservare anche una chiave tua, usa **Crea una chiave di recupero** in **Backup**, sotto **Impostazioni** › **Generale** › **Esporta**. La chiave viene creata sulla tua Machine e mostrata una sola volta, quindi non la vediamo mai. Da quella notte in poi, ti permette di aprire il backup e i suoi messaggi senza di noi.

Quando ripristini una Machine ospitata, restano eliminate o disattivate anche le cose che hai eliminato o disattivato dopo il backup. La tua Machine conserva un breve registro, senza contenuti, insieme ai backup e lo applica prima di avviarsi.

Il registro non include gli ultimi 30 minuti prima della perdita di un server, un ripristino limitato, scelto dall’assistenza quando non è possibile usare il registro per intero, né le connessioni rimosse dopo una modifica della chiave.

I backup sono una rete di sicurezza, quindi conserva una copia di ciò che non vuoi perdere: **Tutto**, da **Impostazioni** › **Generale** › **Esporta**. Vedi [Passa a un altro computer](moving.md).

Sul tuo computer, attiva **Backup** in **Impostazioni** › **Generale** › **Esporta**. Ogni notte viene inviata una copia crittografata a un altro disco o server a tua scelta, e noi non ne conserviamo una copia. La chiave di recupero viene mostrata una sola volta: stampala o salvala lontano da questo computer. Senza la chiave non è possibile aprire il backup.

Un ripristino non recupera mai ciò che hai eliminato o disattivato dopo il backup. Se non riesce a capire cosa è cambiato dopo il backup, si interrompe, spiega il motivo e non modifica nulla. Se non riesce o viene interrotto a metà, annulla tutto ciò che aveva ripristinato. Dopo un arresto anomalo o un’interruzione di corrente, il ripristino te lo segnala: sposta la cartella dei dati e poi riprova.

Per ripristinare comunque, aggiungi `--restricted`. Verranno applicati i dati di cui è ancora possibile fidarsi, ma potrebbero ricomparire alcune cose che hai eliminato da allora. Per questo le IA collegate vengono disattivate, i promemoria successivi e gli apprendimenti aspettano il tuo intervento, e **Sempre** in una Fleet ti chiede prima il consenso. I fatti brevi vengono impostati su **Mai**.

Anche la condivisione di ciò che la tua Machine sa fare viene disattivata: la condivisione del Graph del team, il Network, il lavoro nel secondo cervello, ciò che altre Machine possono chiedere, la ricerca dei contatti di lavoro e la condivisione delle richieste di aiuto. Non viene eliminato nulla e Fallo resta come l’avevi impostato. Le impostazioni mantenute o disattivate sono elencate in **Backup**, con il nome corrispondente: **Tieni** o **Rimetti** ciascuna.

Puoi anche usare un’esportazione di **Tutto** con una passphrase: conservala su un altro disco e importala per ripristinare i dati. Vedi [Per iniziare](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Livelli di sicurezza

**Standard** mantiene le impostazioni predefinite attuali. **Prudente** non mostra testo nelle notifiche, non salva gli accessi e condivide meno dati. Conserva tutta la cronologia, come **Standard**. L’amministratore di una Fleet di lavoro può impostare la Fleet su Prudente. Vedi [Livelli di sicurezza](security-levels.md).

## Accesso

Per accedere alla dashboard di una Machine ospitata serve una passkey oppure l’accesso con Google o Microsoft e un codice dell’app di autenticazione.

Nuovo dispositivo e passkey sul telefono? Premi **Usa la passkey**, scegli il telefono nella finestra che si apre e scansiona il codice. Poi potrai aggiungere una passkey per il nuovo dispositivo.

Non hai il telefono con te? Apri **Non hai il telefono con te? Ricevi un link via email** e premi **Inviami un link via email**. Apri il link sul nuovo dispositivo per aggiungervi una passkey. Il link funziona una sola volta, per 15 minuti e solo dopo aver effettuato l’accesso con Google o Microsoft su quel dispositivo. Puoi riceverne al massimo 3 all’ora e riceverai un’email ogni volta che aggiungi una passkey in questo modo.

## Connessioni

L’articolo di ogni connessione spiega cosa legge e cosa può inviare. Puoi disconnetterla in qualsiasi momento: vedi [Connessioni](connections.md).

## Aiuto

L’aiuto funziona sulla tua Machine e non può vedere i tuoi dati. Al team di The Machine viene inviato solo l’argomento di ogni domanda, mai le tue parole. Vedi [Chiedi aiuto](help-chat.md#what-the-team-sees).

## Altro

- [Sicurezza](/security): come è stata realizzata, cosa può e non può vedere il nostro personale e come cerchiamo eventuali problemi.
- [Informativa sulla privacy](/privacy) e [termini sul trattamento dei dati](/dpa).
- Hai trovato un problema di sicurezza? Consulta le [norme di sicurezza](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
