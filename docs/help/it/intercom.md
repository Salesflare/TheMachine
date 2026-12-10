---
title: Intercom
area: connections
summary: Conversazioni con i clienti nel tuo workspace Intercom. Risponde a tuo nome solo dopo che invii il messaggio.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 9a2a6697452ff12d
---
## Cosa legge

Le conversazioni con i clienti nel tuo workspace Intercom: quelle degli ultimi 7 giorni quando ti connetti, poi le nuove man mano che arrivano. Legge anche a quale workspace e membro del team è associato l’accesso e, per le conversazioni avviate dal tuo team, l’unico cliente a cui sono state inviate, così può mostrarne il nome.

## Cosa può fare

Se accedi con il tuo **Accedi con Intercom**, può rispondere a una conversazione a tuo nome, ma solo dopo che premi **Invia** su quel testo preciso. Non assegna, chiude o aggiunge tag alle conversazioni, né scrive note. Se condividi il tuo Intercom con la tua Fleet, puoi continuare a rispondere. Un Intercom condiviso con te tramite la tua Fleet serve solo per leggere.

## Attività da Intercom

Un’attività da Intercom mostra il cliente. **Leggi il messaggio** apre la conversazione, con **Apri in Intercom** nel menu **⋮**. Ogni messaggio è indicato sotto il nome di chi l’ha scritto: il cliente da una parte, il tuo team e il suo bot dall’altra, anche se la conversazione è stata avviata da un membro del team o da una campagna. La risposta viene inviata in quella conversazione, a meno che tu non chieda di inviarla via email.

Solo le conversazioni assegnate a te, o ancora non assegnate, diventano attività. Quando un membro del team se ne occupa in Intercom, l’attività si chiude da sola e puoi **Annulla**. Su un Intercom condiviso con te, le conversazioni che ti riguardano sono quelle assegnate al membro del team con cui scrivi.

Un’attività di Intercom si chiude da sola anche quando qualcuno del team chiude la conversazione in Intercom, oppure risponde e il cliente non scrive più, se l’unica cosa richiesta dall’attività era una risposta. Vale anche se hai risposto poco prima che arrivasse l’attività, prima che The Machine leggesse la tua risposta. Una nota, un posticipo o una risposta del bot non contano.

Se la tua Machine non può rispondere in Intercom (perché è condiviso con te in sola lettura, le risposte non sono abilitate o non è connesso), la bozza viene inviata via email. L’attività spiega il motivo e chiede **Inviare via email invece?** Per rispondere in Intercom, tocca **Collega il tuo Intercom** nell’attività e accedi. A quel punto l’attività viene riscritta come risposta in Intercom. Non viene inviato nulla prima che tu lo invii.

Il tuo Intercom e quello condiviso con te per lo stesso workspace non leggono entrambi le conversazioni: quello condiviso resta inattivo e le sue conversazioni passano al tuo, una sola volta ciascuna.

## Collegalo

1. Nella dashboard: **Connessioni**, **Clienti**, Intercom. Oppure, nella pagina di configurazione di una Machine ospitata su app.themachine.computer/setup: **Altre fonti**, Intercom. Se usi un computer tuo, prima abbinalo al tuo account.
2. Premi **Accedi con Intercom**.
3. Autorizza The Machine (creato da Salesflare) in Intercom. Tornerai alla pagina da cui eri partito.

Se accedi a un altro workspace, viene aggiunto un secondo account Intercom.

Ti sei connesso prima di dicembre 2026? Intercom potrebbe non consentire ancora a The Machine di leggere i contatti, quindi le conversazioni avviate dal tuo team mostrano Mittente sconosciuto. In questo caso, un’attività te lo segnala e ti chiede di **Riconnetti** una volta, anche se condividi la connessione con il tuo team. Poi anche le conversazioni già importate mostreranno il nome del cliente, alcune alla volta.

Il problema persiste dopo la riconnessione? Non puoi autorizzare app in quel workspace. Chiedi a un amministratore Intercom che può installare app di accedere al posto tuo.

Intercom è sempre considerato lavoro, per l’azienda indicata nel nome del suo workspace.

## Rimuovilo

- Nella dashboard: **Connessioni**, apri Intercom, **Dettagli**, poi **Disconnetti**. Intercom smette di leggere le conversazioni. Quelle già importate restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Intercom nella pagina di configurazione.

## Disinstallalo su Intercom

In Intercom, apri **Impostazioni**, **App**, **App installate** e rimuovi The Machine.
