---
title: Sicurezza e privacy
area: security
summary: Una Machine tutta tua, email archiviate in modo crittografato e nulla viene inviato senza il tuo consenso. In breve, con link di approfondimento.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 87c49f7da0fd43db
---
## In breve

- La tua Machine: se ospitata, è nel cloud UE, solo per te e mai condivisa. Oppure puoi eseguirla sul tuo computer.
- Non leggiamo le tue email: i messaggi sono archiviati in modo crittografato e i nostri strumenti di assistenza non possono aprirli.
- Nulla viene inviato senza il tuo consenso: legge e prepara bozze, ma decidi tu cosa inviare. Vedi [Fallo](do-it.md).
- I tuoi dati non vengono usati per addestrare l'IA: non abbiamo una nostra IA. Il tuo provider opera con il tuo account e secondo i suoi termini.
- Apprendimenti per il team, a meno che non li disattivi: ogni tanto condividiamo alcuni suggerimenti generali, mai informazioni personali, e li controlliamo prima di inviarli. Vedi [Condividi gli apprendimenti](share-learnings.md).
- Segnalazioni di errore, a meno che non le disattivi: quando qualcosa non funziona, vengono condivisi il tipo di errore e il punto del codice in cui si è verificato. Mai i tuoi messaggi, nomi o indirizzi. Vedi [Segnalazioni di errore](error-reports.md).
- Conteggi di utilizzo su una Machine ospitata: conteggi giornalieri delle tue attività, come le attività aperte o le email inviate, mai il loro contenuto. Misuriamo anche la velocità di caricamento della dashboard, solo i tempi di caricamento, da telefono o computer, nell'app o nel browser.
- Portala con te o eliminala: esporta tutto da **Impostazioni** › **Generale** oppure elimina la tua Machine e i relativi backup con un solo pulsante. Vedi [Disdici o elimina](cancel-and-delete.md).
- I nostri accessi vengono registrati: ogni volta che il team legge il report o i log della tua Machine ospitata. I proprietari e gli amministratori della Fleet possono consultarli in **Movimenti**. Vedi [Fleet](fleet.md).

## Backup

Una Machine ospitata crea un backup dei tuoi dati ogni notte. Prima di uscire dalla tua Machine, il backup viene crittografato e poi archiviato in Microsoft Azure nei Paesi Bassi (UE). Conserviamo gli ultimi 7 backup giornalieri, 4 settimanali e 3 mensili, per circa 3 mesi. Vengono eliminati quando elimini la tua Machine.

Possiamo aprirli? Sì, per ripristinare una Machine che non funziona: custodiamo la chiave separatamente dai backup. I messaggi contenuti in un backup vengono crittografati una seconda volta con una seconda chiave, che custodiamo anch'essa sigillata e che non viene mai inclusa nel backup.

Sono una rete di sicurezza, quindi conserva una copia di ciò che non vuoi perdere: **Tutto**, in **Impostazioni** › **Generale** › **Esporta**. Vedi [Passa a un altro computer](moving.md).

Sul tuo computer non vengono creati backup automaticamente e noi non ne conserviamo una copia. Il tuo backup è un'esportazione di **Tutto** protetta da una passphrase: conservala su un altro disco e importala per ripristinare i dati. Puoi anche creare ogni notte un backup crittografato della cartella home: vedi [Per iniziare](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Livelli di sicurezza

**Standard** mantiene le impostazioni predefinite di oggi. **Prudente** non mostra testo nelle notifiche, non salva gli accessi e condivide meno informazioni. Conserva tutta la cronologia, come Standard. L'amministratore di una Fleet di lavoro può impostare la Fleet su Prudente. Vedi [Livelli di sicurezza](security-levels.md).

## Accesso

Per accedere alla dashboard ospitata serve una passkey oppure l'accesso con Google o Microsoft e un codice di autenticazione.

## Connessioni

L'articolo di ciascuna connessione spiega quali dati legge e cosa può inviare. Puoi disconnetterle in qualsiasi momento: vedi [Connessioni](connections.md).

## Assistenza

L'assistenza funziona sulla tua Machine e non può vedere i tuoi dati. Al team di The Machine viene inviato solo l'argomento di ogni domanda, mai quello che scrivi. Vedi [Chiedi aiuto](help-chat.md#what-the-team-sees).

## Altro

- [Sicurezza](/security): come è stata progettata, cosa il nostro personale può e non può vedere e come cerchiamo eventuali problemi.
- [Informativa sulla privacy](/privacy) e [condizioni sul trattamento dei dati](/dpa).
- Hai trovato un problema di sicurezza? Consulta la [policy di sicurezza](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
