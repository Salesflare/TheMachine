---
title: Sicurezza e privacy
area: security
summary: La tua Machine privata, email archiviate in forma cifrata e nulla viene inviato senza il tuo OK. In breve, con link.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 22b1bb1dad73d878
---
## In breve

- La tua Machine: se ospitata, funziona nel cloud dell’UE, solo per te e mai condivisa. Oppure puoi usarla sul tuo computer.
- Non leggiamo le tue email: i messaggi sono archiviati in forma cifrata e i nostri strumenti di assistenza non possono aprirli.
- Nulla viene inviato senza il tuo OK: la tua Machine legge e prepara bozze, ma decidi tu cosa inviare. Vedi [Fallo](do-it.md).
- I tuoi dati non vengono usati per addestrare l’IA: non abbiamo una nostra IA. Il tuo provider opera con il tuo account e in base ai suoi termini.
- Apprendimenti per il team, a meno che tu non li disattivi: ogni tanto vengono raccolti alcuni consigli generali, mai informazioni personali, e li controlliamo prima di condividerli. Vedi [Condividi gli apprendimenti](share-learnings.md).
- Segnalazioni di errore, a meno che tu non le disattivi: quando qualcosa non funziona, inviamo il tipo di errore e il punto del codice in cui si è verificato. Mai i tuoi messaggi, nomi o indirizzi. Vedi [Segnalazioni di errore](error-reports.md).
- Conteggi di utilizzo su una Machine ospitata: conteggi giornalieri delle tue attività, per esempio le attività aperte o le email inviate, mai il loro contenuto. Raccogliamo anche il tempo di caricamento della dashboard, solo per sapere quanto è veloce, su telefono o computer, app o browser.
- Puoi portare via i tuoi dati o eliminarli: esporta tutto da **Impostazioni** › **Generale** oppure elimina la tua Machine e i relativi backup con un solo pulsante. Vedi [Disdici o elimina](cancel-and-delete.md).
- I nostri accessi vengono registrati: ogni volta che il team legge il report o i log della tua Machine ospitata. I proprietari e gli amministratori di una Fleet possono consultarli in **Movimenti**. Vedi [Fleet](fleet.md).

## Backup

Una Machine ospitata crea ogni notte un backup dei tuoi dati. Prima di uscire dalla tua Machine, il backup viene cifrato e poi archiviato in Microsoft Azure nei Paesi Bassi (UE). Conserviamo gli ultimi 7 backup giornalieri, 4 settimanali e 3 mensili, per circa 3 mesi. Vengono eliminati insieme alla tua Machine.

Possiamo aprirli? Sì, per ripristinare una Machine non funzionante: conserviamo la chiave separatamente dai backup. I messaggi inclusi nel backup sono cifrati una seconda volta con un’altra chiave, che conserviamo anche noi, custodita separatamente e mai inclusa nel backup.

Se vuoi avere anche una chiave tua, usa **Crea una chiave di recupero** in **Backup**, in **Impostazioni** › **Generale** › **Esporta**. Viene creata sulla tua Machine e mostrata una sola volta, quindi non la vediamo mai. Da quella notte in poi, ti permette di aprire il backup e i relativi messaggi senza di noi.

Quando ripristini una Machine ospitata, restano eliminati anche i dati che avevi eliminato o disattivato dopo il backup. La tua Machine conserva un breve registro di queste modifiche, senza includere contenuti, accanto ai backup. Prima di avviarsi, la Machine applica il registro.

Il registro non include le modifiche degli ultimi 30 minuti prima della perdita di un server, un ripristino limitato (scelto dal team di assistenza quando non è possibile usare tutto il registro) o le Connessioni rimosse dopo una modifica della chiave.

I backup sono una rete di sicurezza. Conserva quindi una copia personale di ciò che non vuoi perdere: **Tutto**, in **Impostazioni** › **Generale** › **Esporta**. Vedi [Passa a un altro computer](moving.md).

Se usi la tua Machine sul tuo computer, attiva **Backup** in **Impostazioni** › **Generale** › **Esporta**. Ogni notte, una copia cifrata viene salvata su un altro disco o server a tua scelta. Noi non ne conserviamo una copia. La chiave di recupero viene mostrata una sola volta: stampala o salvala lontano da questo computer. Senza la chiave non puoi aprire il backup.

Il ripristino non recupera mai ciò che hai eliminato o disattivato dopo il backup. Se non riesce a stabilire cosa è cambiato dopo il backup, si interrompe, spiega il motivo e non modifica nulla. Se non riesce o si interrompe a metà, annulla tutte le modifiche già applicate. Dopo un arresto anomalo o un’interruzione di corrente, il ripristino te lo segnala: sposta la cartella dei dati e riprova.

Per ripristinare comunque, aggiungi `--restricted`. Verranno applicate le modifiche di cui è ancora possibile fidarsi, ma alcuni dati che hai eliminato da allora potrebbero tornare. Per questo le IA collegate vengono disattivate, le azioni successive e gli apprendimenti restano in attesa e **Sempre** per una Fleet chiede prima la tua conferma (i fatti essenziali passano a **Mai**).

Anche la condivisione dei tuoi dati viene disattivata: la condivisione del Graph del team, il Network, il lavoro nel secondo cervello, le richieste che altre Machine possono inviarti, la ricerca di contatti di lavoro e la condivisione delle domande inviate ad Help. Non viene eliminato nulla e Do it resta come l’avevi configurato. In **Backup** trovi l’elenco di ciò che è stato mantenuto o disattivato, con il nome di ciascun elemento: **Tieni** o **Rimetti**.

Puoi anche usare un’esportazione di **Tutto** protetta da una passphrase: conservala su un altro disco e importala per ripristinare i dati. Vedi [Per iniziare](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Livelli di sicurezza

**Standard** mantiene le impostazioni predefinite di oggi. **Prudente** nasconde il testo nelle notifiche, non salva gli accessi e condivide meno dati. Conserva comunque tutta la cronologia, come **Standard**. L’amministratore di una Fleet di lavoro può impostare la modalità Prudente per tutta la Fleet. Vedi [Livelli di sicurezza](security-levels.md).

## Accesso

Per accedere alla dashboard di una Machine ospitata serve una passkey oppure l’accesso con Google o Microsoft e un codice di autenticazione.

## Connessioni

L’articolo di ciascuna Connessione spiega cosa legge e cosa può inviare. Puoi disconnettere qualsiasi Connessione in qualsiasi momento: vedi [Connessioni](connections.md).

## Assistenza

L’assistenza funziona sulla tua Machine e non può vedere i tuoi dati. Al team di The Machine viene inviato solo l’argomento di ogni domanda, mai il testo che scrivi. Vedi [Chiedi aiuto](help-chat.md#what-the-team-sees).

## Altro

- [Sicurezza](/security): come è stata realizzata, cosa il nostro personale può e non può vedere e come cerchiamo eventuali problemi.
- [Informativa sulla privacy](/privacy) e [termini sul trattamento dei dati](/dpa).
- Hai trovato un problema di sicurezza? Consulta le [norme di sicurezza](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
