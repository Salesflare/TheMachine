---
title: Intercom
area: connections
summary: Le conversazioni con i clienti nel tuo spazio di lavoro Intercom. Risponde come te solo dopo che invii il messaggio.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 964a0a9b33dd3561
---
## Cosa legge

Le conversazioni con i clienti nel tuo spazio di lavoro Intercom: quelle degli ultimi 7 giorni al momento della connessione, poi le nuove man mano che arrivano. Legge anche a quale spazio di lavoro e collega appartiene l’accesso e, per le conversazioni avviate dal tuo team, a quale cliente sono state inviate, così può mostrarne il nome.

## Cosa può fare

Se colleghi il tuo account con **Accedi con Intercom**, può rispondere a una conversazione come te, ma solo dopo che premi **Invia** su quel preciso testo. Non assegna, chiude o tagga le conversazioni e non scrive note. Un Intercom condiviso con te tramite la tua Fleet può solo leggere.

## Attività da Intercom

Un’attività di Intercom mostra il cliente. **Leggi il messaggio** apre la conversazione, con **Apri in Intercom** nel menu **⋮**. Ogni messaggio è mostrato sotto il nome di chi l’ha scritto: da una parte il cliente, dall’altra il tuo team e il suo bot. Vale anche quando la conversazione è stata avviata da un collega o da una campagna. La risposta viene inviata in quella conversazione, a meno che tu non chieda di inviarla via email.

Solo le conversazioni assegnate a te, o non ancora assegnate, diventano attività. Quando un collega se ne occupa in Intercom, l’attività si chiude da sola e puoi usare **Annulla**. In un Intercom condiviso con te, le tue conversazioni sono quelle assegnate al collega con cui scrivi.

Un’attività di Intercom si chiude da sola anche quando qualcuno del team chiude la conversazione in Intercom, oppure risponde e il cliente non ha scritto altro, se l’attività richiedeva solo una risposta. Vale anche se hai risposto appena prima che arrivasse l’attività, prima che The Machine leggesse la tua risposta. Una nota, un posticipo o una risposta del bot non contano.

Quando la tua Machine non può rispondere in Intercom (perché è condiviso in sola lettura, le risposte non sono abilitate o non è connesso), la bozza viene preparata per l’invio via email. L’attività spiega perché e ti chiede **Inviare via email invece?** Per rispondere in Intercom, tocca **Collega il tuo Intercom** nell’attività e accedi. L’attività viene quindi riscritta come risposta in Intercom. Non viene inviato nulla prima che tu lo invii.

La tua connessione Intercom e una condivisa con te per lo stesso spazio di lavoro non leggono entrambe: quella condivisa si ferma e le sue conversazioni passano alla tua, una sola volta ciascuna.

## Connetti Intercom

1. Nella dashboard: **Connessioni**, **Clienti**, Intercom. Oppure, nella pagina di configurazione di una Machine ospitata, su app.themachine.computer/setup: **Altre fonti**, Intercom. Se usi il tuo computer, prima abbina la Machine al tuo account.
2. Premi **Accedi con Intercom**.
3. Autorizza The Machine (creata da Salesflare) in Intercom. Tornerai alla pagina da cui hai iniziato.

Se accedi a un altro spazio di lavoro, aggiungi un secondo account Intercom.

Hai effettuato la connessione prima di dicembre 2026? Intercom potrebbe non consentire ancora a The Machine di leggere i contatti, quindi una conversazione avviata dal tuo team mostra Mittente sconosciuto. In questo caso, un’attività te lo segnala e ti chiede di **Riconnetti** una volta, anche se condividi la connessione con il team. In seguito, anche le conversazioni già importate mostreranno il nome del cliente, alcune alla volta.

Il problema si presenta ancora dopo la riconnessione? Non puoi autorizzare app in quello spazio di lavoro. Chiedi a un amministratore Intercom che può installare app di accedere al posto tuo.

Intercom viene sempre considerato lavoro, per l’azienda indicata nel nome del suo spazio di lavoro.

## Rimuovi Intercom

- Nella dashboard: **Connessioni**, apri Intercom, **Dettagli**, poi **Disconnetti**. Intercom smette di leggere le conversazioni. Quelle già importate rimangono.
- Su una Machine ospitata puoi anche premere **Rimuovi** accanto a Intercom nella pagina di configurazione.

## Disinstalla l’app da Intercom

In Intercom, apri Impostazioni, App, App installate e rimuovi The Machine.
