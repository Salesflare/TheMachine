---
title: Intercom
area: connections
summary: Conversazioni con i clienti nel tuo spazio di lavoro Intercom. Risponde a tuo nome solo dopo che invii il messaggio.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 32c0d9170bd3d466
---
## Cosa legge

Le conversazioni con i clienti nel tuo spazio di lavoro Intercom: quelle degli ultimi 7 giorni al momento della connessione, poi le nuove man mano che arrivano. Legge anche a quale spazio di lavoro e collega corrisponde l’accesso e, per una conversazione avviata dal tuo team, a quale cliente è stata inviata, così può mostrarne il nome.

Posta in arrivo e visualizzatore dei messaggi mantengono uno spazio tra i paragrafi in ogni fumetto, anche con una connessione di sola lettura condivisa con te. Le interruzioni di riga singole restano singole. Le conversazioni meno recenti recuperano la spaziatura quando arrivano con una sincronizzazione normale.

## Cosa può fare

Con il tuo accesso tramite **Accedi con Intercom**, può rispondere a una conversazione a tuo nome, ma solo dopo che premi **Invia** su quel testo preciso. Non assegna, chiude o tagga mai le conversazioni e non aggiunge note. Se condividi il tuo Intercom con la tua Fleet, le tue risposte restano attive. Un Intercom condiviso con te tramite la tua Fleet consente solo la lettura.

Questa connessione non supporta le reazioni ai messaggi.

## Attività da Intercom

Un’attività da Intercom mostra il cliente. **Leggi il messaggio** apre la conversazione, con **Apri in Intercom** nel menu **⋮**. Ogni messaggio è associato a chi l’ha scritto: il cliente da una parte, il tuo team e il suo bot dall’altra, anche quando la conversazione è stata avviata da un collega o da una campagna. La risposta viene inviata in quella conversazione, a meno che tu non chieda di inviare un’email.

Una conversazione in una casella di posta condivisa con l’assistenza resta al team, a meno che non venga assegnata a te, sia indirizzata a te o un collega te la passi. Quando un collega se ne occupa in Intercom, la relativa attività si chiude automaticamente e puoi usare **Annulla**. In un Intercom condiviso con te, le conversazioni che ti riguardano sono quelle assegnate al collega con cui scrivi.

Un’attività di Intercom si chiude automaticamente anche quando qualcuno del team chiude la conversazione in Intercom o risponde senza che il cliente abbia scritto di nuovo, se l’attività chiedeva solo una risposta. Questo vale anche se hai risposto appena prima che arrivasse l’attività, prima che The Machine leggesse la tua risposta. Una nota, un posticipo o una risposta del bot non valgono.

Quando la tua Machine non può rispondere in Intercom (l’accesso condiviso è di sola lettura, le risposte non sono attive o la connessione non è stabilita), la bozza viene preparata per l’invio via email. L’attività spiega il motivo e chiede **Inviare via email invece?** Per rispondere in Intercom, tocca **Collega il tuo Intercom** nell’attività e accedi. L’attività viene quindi riscritta come risposta in Intercom. Non viene inviato nulla prima che tu prema Invia.

Il tuo Intercom e quello condiviso con te per lo stesso spazio di lavoro non leggono entrambi le conversazioni: quello condiviso resta inattivo e le sue conversazioni passano al tuo, una sola volta ciascuna.

## Connettilo

1. Nella dashboard: **Connessioni**, **Clienti**, Intercom. Oppure, nella pagina di configurazione di una Machine ospitata, all’indirizzo app.themachine.computer/setup: **Altre fonti**, Intercom. Sul tuo computer, prima associala al tuo account.
2. Premi **Accedi con Intercom**.
3. Autorizza The Machine (creata da Salesflare) in Intercom. Tornerai alla pagina da cui eri partito.

Se accedi a un altro spazio di lavoro, aggiungi un secondo account Intercom.

Ti eri connesso prima di dicembre 2026? Intercom potrebbe non consentire ancora a The Machine di leggere i contatti, quindi una conversazione avviata dal tuo team mostra «Mittente sconosciuto». In tal caso, un’attività ti chiede di **Riconnetti** una volta. Dopodiché, anche le conversazioni già importate mostreranno il nome del cliente, alcune alla volta.

Il problema persiste anche dopo la riconnessione? Non puoi autorizzare app in quello spazio di lavoro. Chiedi a un amministratore Intercom che può installare app di accedere al posto tuo.

Intercom viene sempre considerato lavoro, per l’azienda indicata dal nome del suo spazio di lavoro.

## Condividilo con la tua Fleet di lavoro

In **Fleet**, apri la tua Fleet di lavoro, vai a **Connessioni condivise** e scegli **Condividi Intercom**. Controlla nomi e indirizzi email per scegliere chi può accedere. Premi **Accedi per condividere**, accedi allo stesso spazio di lavoro e autorizza **The Machine (Sola lettura)**. I colleghi ottengono un accesso separato che consente solo di leggere. La tua connessione continua a inviare risposte. Se l’accesso di sola lettura non è ancora disponibile, la condivisione resta in sospeso.

Stai già condividendo il tuo accesso? In **Connessioni**, apri Intercom e scegli **Passa alla sola lettura**. I colleghi possono continuare a leggere mentre accedi. Le loro Machine sostituiscono la vecchia copia alla sincronizzazione successiva. Per revocare eventuali copie al di fuori di The Machine, disinstalla **The Machine** in Intercom e riconnetti la tua connessione per riattivare le risposte.

Quando qualcuno se ne va o interrompi la condivisione, la sua Machine elimina la copia condivisa. Per revocare un accesso di sola lettura in Intercom, vai a **Impostazioni**, **App**, **App installate** e disinstalla **The Machine (Sola lettura)**. Le tue risposte continuano a funzionare. Se la condivisione è ancora attiva, accedi di nuovo per consentire ai colleghi di continuare a leggere.

Se hai condiviso un token incollato nella CLI, quando qualcuno se ne va sostituiscilo con un token creato da un’app dedicata di sola lettura. Revoca il vecchio token in Intercom.

## Rimuovilo

- Nella dashboard: **Connessioni**, apri Intercom, **Dettagli**, poi **Disconnetti**. La connessione smette di leggere. I contenuti già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Intercom nella pagina di configurazione.

## Disinstallalo da Intercom

In Intercom, apri Settings, Apps, Installed apps e rimuovi The Machine.
