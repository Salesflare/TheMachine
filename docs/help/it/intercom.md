---
title: Intercom
area: connections
summary: Conversazioni con i clienti nel tuo spazio di lavoro Intercom. Risponde a tuo nome solo dopo che invii il messaggio.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: c7f4718f3633acbf
---
## Cosa legge

Le conversazioni con i clienti nel tuo spazio di lavoro Intercom: quelle degli ultimi 7 giorni al momento della connessione, poi le nuove man mano che arrivano. Legge anche a quale spazio di lavoro e a quale collega è associato l’accesso e, per una conversazione avviata dal tuo team, a quale cliente è stata inviata, così può mostrarne il nome.

La Posta in arrivo e il visualizzatore dei messaggi mantengono uno spazio tra i paragrafi in ogni fumetto, anche con una connessione in sola lettura condivisa con te. Le interruzioni di riga singole restano singole. Le conversazioni meno recenti recuperano la spaziatura quando vengono sincronizzate normalmente.

## Cosa può fare

Con il tuo accesso a Intercom, può rispondere a tuo nome in una conversazione, ma solo dopo che premi **Invia** su quel testo esatto. Non assegna, chiude o etichetta mai le conversazioni e non aggiunge note. Se condividi il tuo Intercom con la tua Fleet, le tue risposte restano attive. Un Intercom condiviso con te tramite la tua Fleet è solo in lettura.

Questa connessione non supporta le reazioni ai messaggi.

## Attività da Intercom

Un’attività da Intercom mostra il cliente. **Leggi il messaggio** apre la conversazione, con **Apri in Intercom** nel menu **⋮**. Ogni messaggio è associato a chi l’ha scritto: da una parte il cliente, dall’altra il tuo team e il suo bot, anche se la conversazione è stata avviata da un collega o da una campagna. La risposta viene inviata in quella conversazione, a meno che tu non chieda di inviarla via email.

Solo le conversazioni assegnate a te, o ancora non assegnate, diventano attività. Quando un collega se ne occupa in Intercom, l’attività si chiude automaticamente e puoi usare **Annulla**. In un Intercom condiviso con te, le tue conversazioni sono quelle assegnate al collega a cui scrivi.

Un’attività di Intercom si chiude automaticamente anche quando qualcuno del team chiude la conversazione in Intercom oppure risponde e il cliente non scrive più, se l’attività chiedeva solo una risposta. Vale anche se hai risposto appena prima che arrivasse l’attività, prima che The Machine leggesse la tua risposta. Una nota, un posticipo o una risposta del bot non contano.

Se la tua Machine non può rispondere in Intercom, perché è condivisa con te in sola lettura, le risposte non sono attive o non è connessa, la bozza viene inviata via email. L’attività spiega il motivo e chiede **Inviare via email invece?** Per rispondere in Intercom, tocca **Collega il tuo Intercom** nell’attività e accedi. L’attività viene quindi riscritta come risposta in Intercom. Non viene inviato nulla prima che tu lo invii.

Se hai un tuo Intercom e un altro condiviso con te per lo stesso spazio di lavoro, non vengono letti entrambi: quello condiviso resta inattivo e le sue conversazioni passano al tuo, una sola volta ciascuna.

## Connetti Intercom

1. Nella dashboard: **Connessioni**, **Clienti**, Intercom. Oppure, nella pagina di configurazione di una Machine ospitata, su app.themachine.computer/setup: **Altre fonti**, Intercom. Sul tuo computer, prima associala al tuo account.
2. Premi **Accedi con Intercom**.
3. Autorizza The Machine, sviluppata da Salesflare, in Intercom. Tornerai alla pagina da cui hai iniziato.

Accedi a un altro spazio di lavoro per aggiungere un secondo account Intercom.

Hai effettuato la connessione prima di dicembre 2026? Intercom potrebbe non consentire ancora a The Machine di leggere i contatti, quindi una conversazione avviata dal tuo team mostra «Mittente sconosciuto». In tal caso, un’attività ti chiede di **Riconnetti** una volta. Dopo, anche le conversazioni già importate mostreranno il nome del cliente, un po’ alla volta.

Il problema persiste dopo la riconnessione? Non puoi autorizzare app in quello spazio di lavoro. Chiedi a un amministratore Intercom che può installare app di accedere al posto tuo.

Intercom viene sempre considerato lavoro, per l’azienda indicata nel nome dello spazio di lavoro.

## Condividi con la tua Fleet di lavoro

In **Fleet**, apri la tua Fleet di lavoro, vai su **Connessioni condivise** e scegli **Condividi Intercom**. Controlla i nomi e gli indirizzi email per scegliere chi può accedere. Premi **Accedi per condividere**, accedi allo stesso spazio di lavoro e autorizza **The Machine (sola lettura)**. I colleghi avranno un accesso separato, che consente solo di leggere. La tua connessione personale continuerà a inviare risposte. Se l’accesso in sola lettura non è ancora disponibile, la condivisione resta in sospeso.

Stai già condividendo il tuo accesso personale? In **Connessioni**, apri Intercom e scegli **Passa alla sola lettura**. I colleghi possono continuare a leggere mentre accedi. Le loro Machine sostituiranno la vecchia copia alla sincronizzazione successiva. Per revocare eventuali vecchie copie al di fuori di The Machine, disinstalla **The Machine** in Intercom e riconnetti la tua connessione personale per riattivare le risposte.

Quando una persona lascia il team o smetti di condividere, la sua Machine elimina la copia condivisa. Per revocare un accesso in sola lettura in Intercom, vai su **Impostazioni**, **App**, **App installate** e disinstalla **The Machine (sola lettura)**. Le tue risposte personali continueranno a funzionare. Se la condivisione è ancora attiva, accedi di nuovo per permettere ai colleghi di continuare a leggere.

Se hai condiviso un token incollato nella CLI, quando qualcuno lascia il team sostituiscilo con un token di un’app dedicata in sola lettura. Revoca il vecchio token in Intercom.

## Rimuovi Intercom

- Nella dashboard: **Connessioni**, apri Intercom, **Dettagli**, poi **Disconnetti**. La lettura si interrompe. I contenuti già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Intercom nella pagina di configurazione.

## Disinstalla Intercom

In Intercom, vai su Impostazioni, App, App installate e rimuovi The Machine.
