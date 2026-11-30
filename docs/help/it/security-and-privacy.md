---
title: Sicurezza e privacy
area: security
summary: La tua Machine privata, email archiviate in modo cifrato e nulla viene inviato senza il tuo OK. In breve, con link.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 05bbc8a2f16d036d
---
## In breve

- La tua Machine: se è ospitata, funziona nel cloud UE solo per te e non viene mai condivisa. Oppure puoi usarla sul tuo computer.
- Non leggiamo le tue email: i messaggi sono archiviati in modo cifrato e i nostri strumenti di assistenza non possono aprirli.
- Nulla viene inviato senza il tuo OK: l’assistente legge e prepara bozze, ma decidi tu cosa inviare. Vedi [Fallo](do-it.md).
- I tuoi dati non vengono usati per addestrare l’IA: non abbiamo una nostra IA. Il tuo provider opera con il tuo account e secondo i propri termini.
- Apprendimenti per il team, a meno che tu non li disattivi: di tanto in tanto vengono condivisi alcuni consigli generali, non personali, verificati prima dell’invio. Vedi [Condividi gli apprendimenti](share-learnings.md).
- Segnalazioni di errore, a meno che tu non le disattivi: quando qualcosa non funziona, indicano il tipo di errore e il punto del codice in cui si è verificato. Mai i tuoi messaggi, nomi o indirizzi. Vedi [Segnalazioni di errore](error-reports.md).
- Conteggi di utilizzo su una Machine ospitata: conteggi giornalieri di ciò che hai fatto, come le attività aperte o le email inviate, mai il loro contenuto, e la velocità di apertura del dashboard (solo tempi di caricamento, da telefono o computer, con app o browser).
- Puoi portare via i tuoi dati o eliminarli: esporta tutto da **Impostazioni** › **Generale** oppure elimina la tua Machine e i relativi backup con un solo pulsante. Vedi [Disdici o elimina](cancel-and-delete.md).
- I nostri accessi vengono registrati: ogni volta che il team consulta il report o i log della tua Machine ospitata. Chi possiede una Fleet e gli amministratori possono vederli in **Movimenti**. Vedi [Fleet](fleet.md).

## Backup

Una Machine ospitata crea ogni notte un backup dei tuoi dati. Il backup viene cifrato sulla tua Machine prima di essere trasferito e archiviato in Microsoft Azure nei Paesi Bassi (UE). Vengono conservati gli ultimi 7 backup giornalieri, 4 settimanali e 3 mensili, per circa 3 mesi. Vengono eliminati insieme alla tua Machine.

Possiamo aprirli? Sì, per ripristinare una Machine che non funziona: conserviamo la chiave separatamente dai backup. I messaggi contenuti in un backup vengono cifrati una seconda volta con un’altra chiave, che conserviamo anche noi, custodita in modo sicuro e mai inclusa nel backup.

Per conservare anche una chiave tua, usa **Crea una chiave di recupero** in **Backup**, da **Impostazioni** › **Generale** › **Esporta**. Viene creata sulla tua Machine e mostrata una sola volta, quindi non la vediamo mai. Da quella notte potrai usarla per aprire il backup e i suoi messaggi senza di noi.

I backup sono una rete di sicurezza: conserva una copia personale di ciò che non vuoi perdere con **Tutto**, da **Impostazioni** › **Generale** › **Esporta**. Vedi [Passa a un altro computer](moving.md).

Sul tuo computer, attiva **Backup** in **Impostazioni** › **Generale** › **Esporta**. Ogni notte una copia cifrata viene salvata su un altro disco o su un server che scegli tu, e noi non ne conserviamo una copia. La chiave di recupero viene mostrata una sola volta: stampala o salvala lontano da questo computer. Senza di essa non potrai aprire il backup.

Un ripristino non riattiva ciò che era stato disattivato dopo il backup. Gli elementi inclusi nel backup sono elencati per nome in **Backup**: scegli **Tieni** o **Rimetti** per ciascuno.

Puoi anche esportare **Tutto** con una passphrase: conserva il file su un altro disco e importalo per ripristinare i dati. Vedi [Per iniziare](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Livelli di sicurezza

**Standard** mantiene le impostazioni predefinite di oggi. **Prudente** non mostra testo nelle notifiche, non salva gli accessi e condivide meno dati. Conserva tutta la cronologia, come Standard. L’amministratore di una Fleet di lavoro può impostare la Fleet come Prudente. Vedi [Livelli di sicurezza](security-levels.md).

## Accesso

Per accedere al dashboard di una Machine ospitata serve una passkey oppure l’accesso con Google o Microsoft e un codice di autenticazione.

## Connessioni

L’articolo di ogni connessione spiega cosa legge e cosa può inviare. Puoi disconnetterla in qualsiasi momento: vedi [Connessioni](connections.md).

## Assistenza

L’assistenza funziona sulla tua Machine e non può vedere i tuoi dati. Al team di The Machine viene inviato solo l’argomento di ogni domanda, mai le tue parole. Vedi [Chiedi aiuto](help-chat.md#what-the-team-sees).

## Altro

- [Sicurezza](/security): come è stata progettata, cosa può e non può vedere il nostro team e come cerchiamo eventuali problemi.
- [Informativa sulla privacy](/privacy) e [termini sul trattamento dei dati](/dpa).
- Hai trovato un problema di sicurezza? Consulta la [politica di sicurezza](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
