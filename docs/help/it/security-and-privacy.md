---
title: Sicurezza e privacy
area: security
summary: La tua Machine privata, email archiviate in modo cifrato e niente viene inviato senza il tuo OK. In breve, con link.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: d9b5b42e4b951fdb
---
## In breve

- La tua Machine: se è ospitata, gira nel cloud dell’UE ed è solo tua, mai condivisa. Oppure puoi usarla sul tuo computer.
- Non leggiamo le tue email: i messaggi sono archiviati in modo cifrato e i nostri strumenti di assistenza non possono aprirli.
- Niente viene inviato senza il tuo OK: la tua assistente legge e prepara bozze, poi decidi tu cosa inviare. Vedi [Fallo](do-it.md).
- I tuoi dati non vengono usati per addestrare l’IA: non abbiamo una nostra IA. Il tuo provider lavora con il tuo account e secondo i suoi termini.
- Gli apprendimenti del team, a meno che tu non li disattivi: ogni tanto vengono condivisi alcuni consigli generali, niente di personale, e li controlliamo prima di inviarli. Vedi [Condividere gli apprendimenti](share-learnings.md).
- Le segnalazioni di errore, a meno che tu non le disattivi: quando qualcosa si rompe, includono il tipo di errore e il punto del codice in cui si è verificato. Mai i tuoi messaggi, nomi o indirizzi. Vedi [Segnalazioni di errore](error-reports.md).
- Conteggi di utilizzo su una Machine ospitata: conteggi giornalieri delle tue attività, come le attività aperte o le email inviate, mai i loro contenuti, e la velocità di apertura della dashboard, solo tempi di caricamento, da telefono o computer, app o browser.
- Puoi portare i tuoi dati con te o eliminarli: esporta tutto da **Impostazioni** › **Generale** oppure elimina la tua Machine e i relativi backup con un solo pulsante. Vedi [Disdici o elimina](cancel-and-delete.md).
- I nostri accessi vengono registrati: ogni volta che il team legge il report o i log della tua Machine ospitata. I proprietari e gli admin di una Fleet li vedono in **Movimenti**. Vedi [Fleet](fleet.md).

## Backup

Una Machine ospitata esegue il backup dei tuoi dati ogni notte. Prima di uscire dalla Machine, il backup viene cifrato e poi archiviato in Microsoft Azure nei Paesi Bassi (UE). Conserviamo gli ultimi 7 backup giornalieri, 4 settimanali e 3 mensili, quindi circa 3 mesi. Vengono eliminati quando elimini la tua Machine.

Possiamo aprirli? Sì, per ripristinare una Machine che non funziona: conserviamo la chiave separatamente dai backup. I messaggi contenuti in un backup vengono cifrati una seconda volta con un’altra chiave, che conserviamo anche noi, sigillata e mai inclusa nel backup.

Se vuoi avere anche una chiave tutta tua, usa **Crea una chiave di recupero** in **Backup**, da **Impostazioni** › **Generale** › **Esporta**. Viene creata sulla tua Machine e mostrata una sola volta, quindi non la vediamo mai. Da quella notte in poi ti permette di aprire il backup e i suoi messaggi senza di noi.

I backup sono una rete di sicurezza, quindi conserva una copia personale di ciò che non vuoi perdere: **Tutto**, da **Impostazioni** › **Generale** › **Esporta**. Vedi [Passa a un altro computer](moving.md).

Sul tuo computer, attiva **Backup** da **Impostazioni** › **Generale** › **Esporta**. Ogni notte una copia cifrata viene salvata su un altro disco o su un server a tua scelta. Noi non ne conserviamo una copia. La chiave di recupero viene mostrata una sola volta: stampala o salvala lontano da questo computer. Senza la chiave, non puoi aprire il backup.

Puoi anche esportare **Tutto** con una passphrase: conserva il file su un altro disco e importalo per ripristinare i tuoi dati. Vedi [Per iniziare](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Livelli di sicurezza

**Standard** mantiene le impostazioni predefinite di oggi. **Prudente** non mostra testo nelle notifiche, non salva gli accessi e condivide meno dati. Conserva tutta la cronologia, come Standard. L’admin di una Fleet di lavoro può impostare la Fleet su Prudente. Vedi [Livelli di sicurezza](security-levels.md).

## Accesso

Per accedere alla dashboard di una Machine ospitata serve una passkey, oppure l’accesso con Google o Microsoft e un codice di autenticazione.

## Connessioni

L’articolo di ogni connessione spiega cosa legge e cosa può inviare. Puoi disconnettere qualsiasi connessione in qualsiasi momento: vedi [Connessioni](connections.md).

## Aiuto

L’assistenza funziona sulla tua Machine e non può vedere i tuoi dati. Al team di The Machine viene inviato solo l’argomento di ogni domanda, mai le tue parole. Vedi [Chiedi aiuto](help-chat.md#what-the-team-sees).

## Altro

- [Sicurezza](/security): come è stata realizzata, cosa può e non può vedere il nostro personale e come cerchiamo eventuali problemi.
- [Informativa sulla privacy](/privacy) e [termini sul trattamento dei dati](/dpa).
- Hai trovato un problema di sicurezza? Consulta la [politica di sicurezza](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
