---
title: Sicurezza e privacy
area: security
summary: La tua Machine privata, le email archiviate in modo cifrato e niente viene inviato senza il tuo OK. Ecco i punti essenziali, con i link per saperne di più.
covers:
code: machine/message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link, Lost your authenticator app?, Remove authenticator app
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 9de80724663bf7ae
---
## In breve

- La tua Machine: se è ospitata, funziona nel cloud UE, solo per te e mai condivisa. Oppure puoi usarla sul tuo computer.
- Non leggiamo le tue email: i messaggi sono archiviati in modo cifrato e i nostri strumenti di assistenza non possono aprirli.
- Niente viene inviato senza il tuo OK: la tua Machine legge e prepara bozze, ma decidi tu cosa inviare. Vedi [Fallo](do-it.md).
- I tuoi dati non vengono usati per addestrare l’IA: non addestriamo modelli di IA. Il tuo provider lavora con il tuo account e secondo le sue condizioni. Se scegli l’IA inclusa, funziona su Microsoft Azure OpenAI. Le richieste possono essere elaborate anche al di fuori dell’UE.
- Apprendimenti per il team, a meno che tu non li disattivi: ogni tanto, alcuni consigli generali e voti sui consigli. Nomi, indirizzi, numeri e date vengono rimossi prima, per quanto possibile. Vedi [Condividi gli apprendimenti](share-learnings.md).
- Le segnalazioni di errore, a meno che tu non le disattivi: quando qualcosa non funziona, includono il tipo di errore e il punto del codice in cui si è verificato. Mai i tuoi messaggi, nomi o indirizzi. Vedi [Segnalazioni di errore](error-reports.md).
- Dati sull’utilizzo di una Machine ospitata: conteggi giornalieri delle attività svolte, come le attività aperte o le email inviate, mai il loro contenuto; l’ora dell’ultimo utilizzo di The Machine e dell’ultima attività gestita; il tempo necessario per aprire la dashboard, solo i tempi di caricamento, da telefono o computer e tramite app o browser; e la velocità del lavoro svolto dalla tua Machine, rilevata con pochi dati al giorno: quanto spesso e per quanto tempo, e solo a grandi linee se contiene pochi o molti messaggi. Vengono inviati anche i nomi delle impostazioni diverse da quelle predefinite, mai ciò che hai scritto o selezionato. Per un interruttore, il nome indica se è attivo o disattivato. Conserviamo solo l’elenco più recente.
- Porta i tuoi dati con te o eliminali: esporta tutto da **Impostazioni** › **Generale** oppure elimina la tua Machine e i suoi backup con un solo pulsante. Vedi [Disdici o elimina](cancel-and-delete.md).
- I nostri accessi vengono registrati: ogni volta che il nostro team legge il report o i log della tua Machine ospitata. Chi possiede una Fleet e gli amministratori possono consultare il registro in **Movimenti**. Vedi [Fleet](fleet.md).

## Backup

Una Machine ospitata esegue il backup dei tuoi dati ogni notte. Il backup viene cifrato sulla tua Machine prima di essere trasferito e archiviato in Microsoft Azure nei Paesi Bassi (UE). Conserviamo gli ultimi 7 backup giornalieri, 4 settimanali e 3 mensili, quindi circa 3 mesi di backup. Vengono eliminati quando elimini la tua Machine.

Possiamo aprirli? Sì, per ripristinare una Machine che non funziona: conserviamo noi la chiave, separata dai backup. I messaggi inclusi in un backup sono cifrati una seconda volta con un’altra chiave, che conserviamo anche noi e teniamo sigillata. Questa chiave non è mai inclusa nel backup.

Se vuoi conservare anche una chiave tua, usa **Crea una chiave di recupero** in **Backup**, da **Impostazioni** › **Generale** › **Esporta**. La chiave viene creata sulla tua Machine e mostrata una sola volta, quindi non la vediamo mai. Da quella notte in poi, ti permette di aprire il backup e i suoi messaggi senza di noi.

Quando ripristini una Machine ospitata, restano eliminate o disattivate anche le cose che hai eliminato o disattivato dopo il backup. La tua Machine conserva un breve registro di queste modifiche, senza contenuti, accanto ai backup, e lo applica prima di avviarsi.

Questo registro non comprende gli ultimi 30 minuti prima della perdita di un server, un ripristino limitato (scelto dall’assistenza quando non è possibile usare il registro completamente) o le connessioni rimosse dopo una modifica della chiave.

I backup sono una rete di sicurezza: conserva una tua copia di ciò che non vuoi perdere usando **Tutto**, da **Impostazioni** › **Generale** › **Esporta**. Vedi [Trasferire su un altro computer](moving.md).

Se usi la tua Machine sul tuo computer, attiva **Backup** in **Impostazioni** › **Generale** › **Esporta**. Ogni notte una copia cifrata viene salvata su un altro disco o server a tua scelta, senza che noi ne conserviamo una copia. La chiave di recupero viene mostrata una sola volta: stampala o salvala lontano da questo computer. Senza di essa non potrai aprire il backup.

Se un backup non riesce, per esempio perché il disco è scollegato, verrà ritentato qualche ora dopo. Se passano tre giorni senza un backup, riceverai un’attività, **Il tuo backup richiede attenzione**, con il motivo.

Le nuove chiavi di recupero hanno 14 gruppi di quattro caratteri. Le chiavi esistenti con nove gruppi continuano a funzionare.

Un ripristino non recupera mai ciò che hai eliminato o disattivato dopo il backup. Se non riesce a capire cosa è cambiato dopo il backup, si interrompe, ti spiega il motivo e non modifica nulla. Se non riesce o si interrompe a metà, annulla tutto ciò che ha ripristinato. Dopo un arresto anomalo o un’interruzione di corrente, il ripristino te lo segnala: sposta la cartella dei dati e poi riprova.

Per procedere comunque con il ripristino, aggiungi `--restricted`. Vengono applicate le modifiche di cui può ancora fidarsi, ma alcune cose che hai eliminato da allora potrebbero ricomparire. Per questo, le IA collegate vengono disattivate, i ricontatti restano in attesa del tuo intervento e, in una Fleet, l’impostazione **Sempre** richiede prima la tua conferma (i fatti del brief vengono impostati su **Mai**).

Anche le funzioni di condivisione per te vengono disattivate: la condivisione del Graph del team, Network, l’area Lavoro nel secondo cervello, ciò che le altre Machine possono chiedere, la ricerca dei contatti di lavoro e tutto quello che include **Aiuta a migliorare The Machine**. Non viene eliminato nulla e Fallo resta come l’hai impostato. In **Backup** trovi, con il nome di ogni elemento, cosa è stato mantenuto o disattivato. Puoi scegliere **Tieni** o **Rimetti** per ciascuno.

Puoi anche usare un’esportazione di **Tutto** con una passphrase: conservala su un altro disco e importala per ripristinare i dati. Vedi [Per iniziare](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Livelli di sicurezza

**Standard** mantiene le impostazioni predefinite di oggi. **Prudente** non mostra testo nelle notifiche, non salva gli accessi e condivide meno dati. Conserva tutta la cronologia, come Standard. Chi amministra una Fleet di lavoro può impostare la Fleet su Prudente. Vedi [Livelli di sicurezza](security-levels.md).

## Accesso

Per accedere alla dashboard di una Machine ospitata serve una passkey oppure l’accesso con Google o Microsoft e un codice di autenticazione.

Nuovo dispositivo e passkey sul telefono? Premi **Usa la tua passkey**, scegli il telefono nella finestra che si apre e scansiona il codice. Poi puoi aggiungere una passkey per il nuovo dispositivo.

Non hai il telefono con te? Apri **Non hai il telefono con te? Ricevi un link via email** e premi **Inviami un link via email**. Apri il link sul nuovo dispositivo per aggiungere una passkey. Il link è valido una sola volta per 15 minuti e funziona solo dopo aver effettuato l’accesso con Google o Microsoft da quel dispositivo. Puoi riceverne al massimo 3 all’ora e riceverai un’email ogni volta che aggiungi una passkey in questo modo.

Hai perso l’app di autenticazione? Accedi con Google o Microsoft. Nella pagina che chiede il codice, apri **Hai perso l’app di autenticazione?** e premi **Inviami un link via email**. Funziona allo stesso modo. La tua vecchia app di autenticazione continua a funzionare finché non premi **Rimuovi l’app di autenticazione** nella pagina del tuo account, sotto **Sicurezza**.

## Connessioni

L’articolo di ogni connessione spiega cosa può leggere e cosa può inviare. Puoi disconnettere qualsiasi connessione in qualunque momento: vedi [Connessioni](connections.md).

## Assistenza

L’assistenza funziona sulla tua Machine e non può vedere i tuoi dati. Al team di The Machine viene inviato solo l’argomento di ogni domanda, mai le tue parole. Vedi [Chiedi aiuto](help-chat.md#what-the-team-sees).

## Altro

- [Sicurezza](/security): come è stata progettata, cosa può e non può vedere il nostro team e come cerchiamo eventuali problemi.
- [Informativa sulla privacy](/privacy) e [termini sul trattamento dei dati](/dpa).
- Hai trovato un problema di sicurezza? Consulta la [policy di sicurezza](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
