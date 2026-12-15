---
title: Intercom
area: connections
summary: Le conversazioni con i clienti nel tuo spazio di lavoro Intercom. Risponde solo dopo che hai inviato il messaggio, a tuo nome.
covers: connector:intercom
code: connectors/intercom.py, intercom_send.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: f20834e97e4f9f49
---
## Cosa legge

Le conversazioni con i clienti nel tuo spazio di lavoro Intercom: quelle degli ultimi 7 giorni al momento della connessione, poi le nuove man mano che arrivano. Legge anche a quale spazio di lavoro e a quale membro del team è associato l’accesso. Se la conversazione è stata avviata dal tuo team, legge anche a quale cliente è stata inviata, così può mostrarne il nome.

Inbox e visualizzatore dei messaggi mantengono lo spazio tra i paragrafi in ogni fumetto, anche con una connessione in sola lettura condivisa con te. Le interruzioni di riga singole restano singole. La spaziatura delle conversazioni meno recenti viene ripristinata quando vengono sincronizzate di nuovo normalmente.

## Cosa può fare

Con il tuo **Accedi con Intercom**, può rispondere a una conversazione a tuo nome, ma solo dopo che hai premuto **Invia** sul testo esatto. Non assegna, chiude o etichetta le conversazioni, né aggiunge note. Se condividi il tuo Intercom con la tua Fleet, le tue risposte restano disponibili. Un Intercom condiviso con te tramite la tua Fleet è solo in lettura.

I file allegati alla bozza vengono inviati insieme alla risposta, nella stessa conversazione: fino a 10 file, per un totale massimo di 18 MB. Aprili dall’attività prima di inviarla. Se Intercom rifiuta un file, l’attività te lo segnala e non viene inviato nulla.

Questa connessione non supporta le reazioni ai messaggi.

## Attività da Intercom

Un’attività da Intercom mostra il cliente. **Leggi il messaggio** apre la conversazione, con **Apri in Intercom** nel menu **⋮**. Ogni messaggio è associato a chi l’ha scritto: da una parte il cliente, dall’altra il tuo team e il suo bot, anche quando la conversazione è stata avviata da un membro del team o da una campagna. La risposta viene inviata in quella conversazione, insieme ai relativi file, a meno che tu non chieda chiaramente un altro canale.

Una conversazione in una casella di posta di assistenza condivisa resta al team, a meno che non sia assegnata a te, non richieda il tuo intervento o un membro del team non te la affidi. Quando un membro del team se ne occupa in Intercom, la relativa attività si chiude automaticamente e puoi **Annulla**. Se Intercom è condiviso con te, le conversazioni che ti riguardano sono quelle assegnate al membro del team con cui scrivi.

Un’attività di Intercom si chiude automaticamente anche quando qualcuno del team chiude la conversazione in Intercom o le risponde e il cliente non scrive più, se l’attività richiedeva solo una risposta. Vale anche se hai risposto appena prima che arrivasse l’attività, prima che The Machine leggesse la tua risposta. Una nota, un posticipo o la risposta di un bot non contano.

Quando la tua Machine non può rispondere in Intercom (perché la connessione condivisa con te è in sola lettura, le risposte non sono abilitate o la connessione non è attiva), la bozza viene inviata via email. L’attività spiega il motivo e chiede **Inviare via email invece?** Per rispondere in Intercom, tocca **Collega il tuo Intercom** nell’attività e accedi. L’attività viene quindi riscritta come risposta in Intercom. Non viene inviato nulla prima che tu lo invii.

Il tuo Intercom e un Intercom condiviso con te per lo stesso spazio di lavoro non leggono entrambi le conversazioni: quello condiviso resta inattivo e le sue conversazioni vengono trasferite al tuo, una sola volta ciascuna.

## Connetti Intercom

1. Nella dashboard: **Connessioni**, **Clienti**, Intercom. Oppure, nella pagina di configurazione di una Machine ospitata, su app.themachine.computer/setup: **Altre fonti**, Intercom. Sul tuo computer, prima associala al tuo account.
2. Premi **Accedi con Intercom**.
3. Autorizza The Machine (creata da Salesflare) in Intercom. Tornerai alla pagina da cui eri partito.

Se accedi a un altro spazio di lavoro, viene aggiunto un secondo account Intercom.

Hai effettuato la connessione prima di dicembre 2026? Intercom potrebbe non consentire ancora a The Machine di leggere i contatti. In tal caso, le conversazioni avviate dal tuo team mostreranno Mittente sconosciuto. Se succede, un’attività ti chiederà di **Riconnetti** una volta. Dopodiché, anche le conversazioni già importate mostreranno il nome del cliente, alcune alla volta.

Il problema persiste dopo la riconnessione? Non puoi autorizzare app in quello spazio di lavoro. Chiedi a un amministratore Intercom che può installare app di accedere al tuo posto.

Intercom viene sempre considerato lavoro, per l’azienda indicata dal nome del suo spazio di lavoro.

## Condividi con la tua Fleet di lavoro

In **Fleet**, apri la tua Fleet di lavoro, vai su **Connessioni condivise** e scegli **Condividi Intercom**. Controlla i nomi e gli indirizzi email per scegliere chi può accedere. Premi **Accedi per condividere**, accedi allo stesso spazio di lavoro e autorizza **The Machine (sola lettura)**. Ogni membro del team avrà un accesso separato, solo in lettura. La tua connessione personale continuerà a poter rispondere. Se l’accesso in sola lettura non è ancora disponibile, la condivisione resta in sospeso.

Hai già condiviso il tuo accesso personale? In **Connessioni**, apri Intercom e scegli **Passa alla sola lettura**. I membri del team potranno continuare a leggere mentre accedi. Le loro Machine sostituiranno la vecchia copia alla sincronizzazione successiva. Per revocare qualsiasi vecchia copia fuori da The Machine, disinstalla **The Machine** in Intercom e riconnetti la tua connessione personale per ripristinare la possibilità di rispondere.

Quando qualcuno lascia il team o interrompi la condivisione, la sua Machine elimina la copia condivisa. Per revocare un accesso in sola lettura in Intercom, vai su **Impostazioni**, **App**, **App installate** e disinstalla **The Machine (sola lettura)**. Le tue risposte continueranno a funzionare. Se la condivisione è ancora attiva, accedi di nuovo così i membri del team potranno continuare a leggere.

Se hai condiviso un token incollato nella CLI, quando qualcuno lascia il team sostituiscilo con un token creato da un’app dedicata in sola lettura. Revoca il vecchio token in Intercom.

## Rimuovi Intercom

- Nella dashboard: **Connessioni**, apri Intercom, **Dettagli**, poi **Disconnetti**. Intercom smetterà di leggere le conversazioni. Quello che è già stato importato resterà.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Intercom nella pagina di configurazione.

## Disinstalla da Intercom

In Intercom, apri **Impostazioni**, **App**, **App installate** e rimuovi The Machine.
