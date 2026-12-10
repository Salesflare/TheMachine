---
title: Intercom
area: connections
summary: Conversazioni con i clienti nel tuo workspace Intercom. Risponde solo dopo che invii il messaggio, a tuo nome.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 1d52ea0388eb30f0
---
## Cosa legge

Legge le conversazioni con i clienti nel tuo workspace Intercom: quelle degli ultimi 7 giorni quando colleghi l’account, poi le nuove man mano che arrivano. Legge anche a quale workspace e collega appartiene l’accesso e, se la conversazione è stata avviata dal tuo team, a quale cliente è stata inviata, così può mostrarne il nome.

## Cosa può fare

Se colleghi il tuo Intercom con **Accedi con Intercom**, può rispondere a tuo nome in una conversazione, ma solo dopo che premi **Invia** su quel testo specifico. Non assegna, chiude o etichetta le conversazioni e non aggiunge note. Un Intercom condiviso con te tramite la tua Fleet può solo leggere.

## Attività da Intercom

Un’attività da Intercom mostra il cliente e **Leggi il messaggio** apre la conversazione, con un link per visualizzarla in Intercom. Ogni messaggio è indicato con il nome di chi l’ha scritto: da una parte il cliente, dall’altra il tuo team e il suo bot. Vale anche quando la conversazione è stata avviata da un collega o da una campagna. La risposta viene inviata in quella conversazione, a meno che tu non chieda di inviarla via email.

Solo le conversazioni assegnate a te o ancora non assegnate diventano attività. Quando un collega ne prende una in Intercom, la relativa attività si chiude da sola e puoi usare **Annulla**. In un Intercom condiviso con te, le tue conversazioni sono quelle assegnate al collega con cui scrivi.

Un’attività da Intercom si chiude automaticamente anche quando qualcuno del team chiude la conversazione in Intercom o risponde al cliente, se il cliente non ha scritto di nuovo e l’attività chiedeva solo una risposta. Vale anche se hai risposto appena prima che arrivasse l’attività, prima che The Machine leggesse la tua risposta. Una nota, un posticipo o una risposta del bot non contano.

Quando la tua Machine non può rispondere in Intercom, perché è condiviso con te in sola lettura, le risposte non sono attive o non è collegata, la bozza viene preparata per l’invio via email. L’attività spiega il motivo e ti chiede **Inviare via email invece?** Per rispondere in Intercom, tocca **Collega il tuo Intercom** nell’attività e accedi. L’attività viene quindi riscritta come risposta in Intercom. Non viene inviato nulla prima che tu lo invii.

Il tuo Intercom personale e uno condiviso con te per lo stesso workspace non leggono entrambi: quello condiviso resta inattivo e le sue conversazioni passano al tuo, una sola volta ciascuna.

## Collegare Intercom

1. Nella dashboard: **Connessioni**, **Clienti**, Intercom. Oppure, nella pagina di configurazione di una Machine ospitata, su app.themachine.computer/setup: **Altre fonti**, Intercom. Se usi il tuo computer, abbinalo prima al tuo account.
2. Premi **Accedi con Intercom**.
3. Autorizza The Machine (creata da Salesflare) in Intercom. Tornerai alla pagina da cui eri partito.

Se accedi a un altro workspace, aggiungi un secondo account Intercom.

Hai effettuato la connessione prima di dicembre 2026? Intercom potrebbe non consentire ancora a The Machine di leggere i contatti, quindi una conversazione avviata dal tuo team mostra «Mittente sconosciuto». In tal caso, un’attività te lo segnala e ti chiede di **Riconnetti** una volta. Vale anche se condividi la connessione con il tuo team. Dopo la riconnessione, anche le conversazioni già importate mostrano il nome del cliente, alcune alla volta.

Lo vedi ancora dopo la riconnessione? Non puoi autorizzare le app in quel workspace. Chiedi a un amministratore Intercom che può installare app di accedere al posto tuo.

Intercom viene sempre considerato lavoro e associato all’azienda indicata nel nome del suo workspace.

## Rimuovere Intercom

- Nella dashboard: **Connessioni**, apri Intercom, **Dettagli**, poi **Disconnetti**. Intercom smette di leggere i dati. Quelli già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Intercom nella pagina di configurazione.

## Disinstallare Intercom

In Intercom, apri **Impostazioni**, **App**, **App installate** e rimuovi The Machine.
