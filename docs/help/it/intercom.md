---
title: Intercom
area: connections
summary: Conversazioni con i clienti nel tuo spazio di lavoro Intercom. Risponde a tuo nome solo dopo che invii il messaggio.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 5d948a157a78c1b0
---
## Cosa legge

Legge le conversazioni con i clienti nel tuo spazio di lavoro Intercom: quelle degli ultimi 7 giorni al momento della connessione, poi le nuove man mano che arrivano. Legge anche a quale spazio di lavoro e a quale collega è associato l’accesso e, per le conversazioni avviate dal tuo team, a quale cliente sono state inviate, così può mostrarne il nome.

La Posta in arrivo e il visualizzatore dei messaggi mantengono uno spazio tra i paragrafi in ogni fumetto, anche con una connessione di sola lettura condivisa con te. Le interruzioni di riga singole restano tali. Le conversazioni meno recenti recuperano la spaziatura quando vengono sincronizzate normalmente.

## Cosa può fare

Con il tuo accesso tramite **Accedi con Intercom**, può rispondere a una conversazione a tuo nome, ma solo dopo che premi **Invia** su quel testo preciso. Non assegna, chiude o tagga mai le conversazioni e non aggiunge note. Se condividi il tuo Intercom con la tua Fleet, le tue risposte vengono mantenute. Un Intercom condiviso con te tramite la tua Fleet è solo in lettura.

## Attività da Intercom

Un’attività da Intercom mostra il cliente. **Leggi il messaggio** apre la conversazione, con **Apri in Intercom** nel menu **⋮**. Ogni messaggio è raggruppato in base a chi l’ha scritto: da una parte il cliente, dall’altra il tuo team e il suo bot, anche quando la conversazione è stata avviata da un collega o da una campagna. La risposta viene inviata in quella conversazione, a meno che tu non chieda di inviarla via email.

Le attività vengono create solo per le conversazioni assegnate a te o non ancora assegnate. Quando un collega se ne occupa in Intercom, l’attività si chiude automaticamente e puoi usare **Annulla**. In un Intercom condiviso con te, le tue conversazioni sono quelle assegnate al collega con cui scrivi.

Un’attività da Intercom si chiude automaticamente anche quando qualcuno del team chiude la conversazione in Intercom oppure risponde e il cliente non ha scritto da allora, se l’unica richiesta dell’attività era rispondere. Vale anche se hai risposto appena prima che arrivasse l’attività, prima che The Machine leggesse la tua risposta. Una nota, un posticipo o una risposta del bot non contano.

Se la tua Machine non può rispondere in Intercom, perché la connessione è condivisa con te in sola lettura, le risposte non sono attive o non è connessa, la bozza viene inviata via email. L’attività spiega il motivo e chiede **Inviare via email invece?** Per rispondere in Intercom, tocca **Collega il tuo Intercom** nell’attività e accedi. L’attività viene quindi riscritta come risposta in Intercom. Non viene inviato nulla prima che tu lo invii.

Il tuo Intercom e uno condiviso con te per lo stesso spazio di lavoro non leggono entrambi le conversazioni: quello condiviso resta inattivo e le sue conversazioni passano al tuo, una sola volta ciascuna.

## Connetti Intercom

1. Nella dashboard: **Connessioni**, **Clienti**, Intercom. Oppure, nella pagina di configurazione di una Machine ospitata, su app.themachine.computer/setup: **Altre fonti**, Intercom. Sul tuo computer, prima abbina la Machine al tuo account.
2. Premi **Accedi con Intercom**.
3. In Intercom, autorizza The Machine (creata da Salesflare). Tornerai alla pagina da cui eri partito.

Se accedi a un altro spazio di lavoro, viene aggiunto un secondo account Intercom.

Hai effettuato la connessione prima di dicembre 2026? Intercom potrebbe non consentire ancora a The Machine di leggere i contatti. In tal caso, le conversazioni avviate dal tuo team mostrano «Mittente sconosciuto». L’attività ti chiederà di **Riconnetti** una volta. In seguito, anche le conversazioni già importate mostreranno il nome del cliente, man mano, poche alla volta.

Il problema persiste dopo la riconnessione? In tal caso non puoi autorizzare app in quello spazio di lavoro. Chiedi a un amministratore Intercom che può installare app di accedere al posto tuo.

Intercom viene sempre considerato lavoro, per l’azienda indicata nel nome del suo spazio di lavoro.

## Condividi con la tua Fleet di lavoro

In **Fleet**, apri la tua Fleet di lavoro, vai a **Connessioni condivise** e scegli **Condividi Intercom**. Controlla i nomi e gli indirizzi email per scegliere chi può accedere. Premi **Accedi per condividere**, accedi allo stesso spazio di lavoro e autorizza **The Machine (sola lettura)**. I colleghi avranno un accesso separato, solo in lettura. La tua connessione personale continuerà a poter rispondere. Se l’accesso in sola lettura non è ancora disponibile, la condivisione resta in attesa.

Hai già condiviso il tuo accesso personale? In **Connessioni**, apri Intercom e scegli **Passa alla sola lettura**. I colleghi potranno continuare a leggere mentre accedi. Le loro Machine sostituiranno la vecchia copia alla prossima sincronizzazione. Per revocare una copia precedente al di fuori di The Machine, disinstalla **The Machine** in Intercom e riconnetti la tua connessione personale per ripristinare la possibilità di rispondere.

Quando qualcuno lascia il team o interrompi la condivisione, la sua Machine elimina la copia condivisa. Per revocare un accesso di sola lettura in Intercom, vai a **Impostazioni**, **App**, **App installate** e disinstalla **The Machine (sola lettura)**. Le tue risposte personali continueranno a funzionare. Se la condivisione è ancora attiva, accedi di nuovo perché i colleghi possano continuare a leggere.

Se hai condiviso un token incollandolo nella CLI, quando qualcuno lascia il team sostituiscilo con un token di un’app dedicata di sola lettura. Revoca il vecchio token in Intercom.

## Rimuovi Intercom

- Nella dashboard: **Connessioni**, apri Intercom, **Dettagli**, poi **Disconnetti**. Intercom smetterà di leggere. I contenuti già importati resteranno.
- Su una Machine ospitata puoi anche premere **Rimuovi** accanto a Intercom nella pagina di configurazione.

## Disinstalla Intercom

In Intercom, apri Impostazioni, App, App installate e rimuovi The Machine.
