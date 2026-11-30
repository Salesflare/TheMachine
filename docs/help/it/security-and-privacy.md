---
title: Sicurezza e privacy
area: security
summary: La tua Machine privata, le email archiviate in modo criptato e niente viene inviato senza il tuo OK. In breve, con link di approfondimento.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 6698377d777a5338
---
## In breve

- La tua Machine: se è ospitata, funziona nel cloud dell’UE, solo per te e mai condivisa. Oppure puoi usarla sul tuo computer.
- Non leggiamo le tue email: i messaggi sono archiviati in modo criptato e i nostri strumenti di assistenza non possono aprirli.
- Niente viene inviato senza il tuo OK: legge e prepara bozze, ma decidi tu cosa inviare. Scopri [Fallo](do-it.md).
- I tuoi dati non vengono usati per addestrare l’IA: non abbiamo un’IA nostra. Il tuo provider opera con il tuo account e secondo i suoi termini.
- Gli apprendimenti per il team, a meno che tu non li disattivi: ogni tanto qualche consiglio generale, niente di personale, controllato prima di essere inviato. Scopri [Condividi gli apprendimenti](share-learnings.md).
- Le segnalazioni di errore, a meno che tu non le disattivi: quando qualcosa non funziona, vengono inviati il tipo di errore e il punto del codice in cui si è verificato. Mai i tuoi messaggi, nomi o indirizzi. Scopri [Segnalazioni di errore](error-reports.md).
- Statistiche di utilizzo su una Machine ospitata: conteggi giornalieri delle tue attività, come le attività aperte o le email inviate, mai il loro contenuto. Viene anche misurato quanto impiega la tua dashboard ad aprirsi, solo i tempi di caricamento, da telefono o computer, nell’app o nel browser.
- Puoi portare i tuoi dati con te o eliminarli: esporta tutto da **Impostazioni** › **Generale** oppure elimina la tua Machine e i suoi backup con un solo pulsante. Scopri [Disdici o elimina](cancel-and-delete.md).
- I nostri accessi vengono registrati: ogni volta che il nostro team legge il report o i log della tua Machine ospitata. I proprietari e gli amministratori della Fleet possono vederli in **Movimenti**. Scopri [Fleet](fleet.md).

## Backup

Una Machine ospitata crea ogni notte una copia di backup dei tuoi dati. Prima di uscire dalla tua Machine, la copia viene criptata e poi archiviata in Microsoft Azure nei Paesi Bassi (UE). Vengono conservate le ultime 7 copie giornaliere, 4 settimanali e 3 mensili, per circa 3 mesi. Vengono eliminate quando elimini la tua Machine.

Possiamo aprirle? Sì, per ripristinare una Machine che non funziona: conserviamo la chiave separatamente dalle copie di backup. I messaggi contenuti in una copia di backup sono criptati una seconda volta con un’altra chiave che conserviamo anche noi, custodita separatamente e mai inclusa nella copia di backup.

Per conservare anche una tua chiave, usa **Crea una chiave di recupero** in **Backup**, in **Impostazioni** › **Generale** › **Esporta**. La chiave viene creata sulla tua Machine e mostrata una sola volta, quindi non la vediamo mai. Da quella notte in poi, ti permette di aprire la copia di backup e i suoi messaggi senza di noi.

Le copie di backup sono una rete di sicurezza, quindi conserva una copia personale di ciò che non vuoi perdere: **Tutto**, in **Impostazioni** › **Generale** › **Esporta**. Scopri [Passa a un altro computer](moving.md).

Sul tuo computer, attiva **Backup** in **Impostazioni** › **Generale** › **Esporta**. Ogni notte una copia criptata viene salvata su un altro disco o su un server che scegli tu. Noi non ne conserviamo una copia. La chiave di recupero ti viene mostrata una sola volta: stampala o salvala lontano da questo computer. Senza la chiave non puoi aprire la copia di backup.

Il ripristino non riattiva mai ciò che è stato disattivato dopo la copia di backup. Se non è possibile capire cosa è cambiato dopo il backup, le IA collegate restano disattivate, i promemoria e gli apprendimenti restano in attesa e la **Fleet di lavoro** ti chiede conferma per **Sempre** (le informazioni brevi passano a **Mai**).

Anche le condivisioni sono disattivate: la condivisione di Graph del team, il Network, il lavoro nel secondo cervello, le informazioni che le altre Machine possono chiedere, la ricerca dei contatti di lavoro e la condivisione delle domande rivolte all’assistenza. Non viene eliminato niente e Fallo resta come l’avevi impostato. Puoi vedere cosa è stato mantenuto o disattivato in **Backup**, con il nome di ciascuna voce: scegli **Tieni** o **Rimetti**.

Puoi anche esportare **Tutto** con una passphrase, conservarlo su un altro disco e importarlo per ripristinare i dati. Scopri [Per iniziare](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Livelli di sicurezza

**Standard** mantiene le impostazioni predefinite attuali. **Prudente** non mostra testo nelle notifiche, non salva gli accessi e condivide meno dati. Conserva comunque tutta la cronologia, come Standard. L’amministratore di una Fleet di lavoro può impostare la Fleet su Prudente. Scopri [Livelli di sicurezza](security-levels.md).

## Accesso

Per accedere a una dashboard ospitata serve una passkey oppure l’accesso con Google o Microsoft e un codice di autenticazione.

## Connessioni

L’articolo di ogni connessione spiega cosa legge e cosa può inviare. Puoi disconnettere qualsiasi connessione in qualunque momento: scopri [Connessioni](connections.md).

## Assistenza

L’assistenza funziona sulla tua Machine e non può vedere i tuoi dati. Al team di The Machine viene inviato solo l’argomento di ogni domanda, mai le tue parole. Scopri [Chiedi aiuto](help-chat.md#what-the-team-sees).

## Altro

- [Sicurezza](/security): come è stata realizzata, cosa il nostro personale può e non può vedere e come cerchiamo eventuali problemi.
- [Informativa sulla privacy](/privacy) e [termini sul trattamento dei dati](/dpa).
- Hai trovato un problema di sicurezza? Consulta la [policy di sicurezza](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
