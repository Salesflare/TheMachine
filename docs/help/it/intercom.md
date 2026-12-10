---
title: Intercom
area: connections
summary: Conversazioni con i clienti nel tuo spazio di lavoro Intercom. Risponde solo dopo che invii il messaggio, a tuo nome.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 820cee3d0cd1a5e6
---
## Cosa legge

Le conversazioni con i clienti nel tuo spazio di lavoro Intercom: quelle degli ultimi 7 giorni al momento della connessione e, da lì in poi, quelle nuove. Legge anche a quale spazio di lavoro e a quale collega è associato l’accesso. Se una conversazione è stata avviata dal tuo team, legge anche a quale cliente è stata inviata, così può mostrarne il nome.

## Cosa può fare

Con il tuo **Accedi con Intercom**, può rispondere a una conversazione a tuo nome, ma solo dopo che premi **Invia** su quel testo preciso. Non assegna, chiude, etichetta le conversazioni né aggiunge note. Se condividi la tua connessione Intercom con la tua Fleet, puoi continuare a rispondere. Una connessione Intercom condivisa con te tramite la tua Fleet può solo leggere.

## Attività da Intercom

Un’attività da Intercom mostra il cliente. **Leggi il messaggio** apre la conversazione, con **Apri in Intercom** nel menu **⋮**. I messaggi sono raggruppati in base a chi li ha scritti: da una parte il cliente, dall’altra il tuo team e il suo bot, anche se la conversazione è stata avviata da un collega o da una campagna. La risposta viene inviata nella conversazione, a meno che tu non chieda di inviarla via email.

Solo le conversazioni assegnate a te o ancora non assegnate diventano attività. Quando un collega se ne occupa in Intercom, l’attività si chiude da sola e puoi usare **Annulla**. In una connessione Intercom condivisa con te, le conversazioni che vedi sono quelle assegnate al collega con cui scrivi.

Un’attività di Intercom si chiude da sola anche quando qualcuno del team chiude la conversazione in Intercom, oppure risponde e il cliente non scrive più, se l’attività richiedeva solo una risposta. Vale anche se hai risposto poco prima che arrivasse l’attività, prima che The Machine leggesse la tua risposta. Una nota, un posticipo o una risposta del bot non contano.

Se la tua Machine non può rispondere in Intercom (perché la connessione è di sola lettura, le risposte non sono attive o non è collegata), la bozza viene inviata via email. L’attività spiega il motivo e ti chiede **Inviare via email invece?** Per rispondere in Intercom, tocca **Collega il tuo Intercom** nell’attività e accedi. L’attività viene quindi ricreata come risposta in Intercom. Non viene inviato nulla prima che tu lo invii.

Se nel tuo spazio di lavoro sono collegate sia la tua connessione Intercom sia una connessione condivisa con te, non leggono entrambe: quella condivisa resta inattiva e le sue conversazioni vengono spostate nella tua, una sola volta ciascuna.

## Collega Intercom

1. Nella dashboard: **Connessioni**, **Clienti**, Intercom. Oppure, nella pagina di configurazione di una Machine ospitata su app.themachine.computer/setup: **Altre fonti**, Intercom. Sul tuo computer, abbina prima la Machine al tuo account.
2. Premi **Accedi con Intercom**.
3. In Intercom, autorizza The Machine (creata da Salesflare). Tornerai al punto di partenza.

Se accedi a un altro spazio di lavoro, aggiungi un secondo account Intercom.

Hai effettuato la connessione prima di dicembre 2026? Intercom potrebbe non consentire ancora a The Machine di leggere i contatti. In questo caso, una conversazione avviata dal tuo team mostra Mittente sconosciuto. Se succede, un’attività ti chiede di **Riconnetti** una volta. Dopodiché, il nome del cliente apparirà anche nelle conversazioni già importate, alcune alla volta.

Il problema persiste dopo la riconnessione? Allora non puoi autorizzare app in quello spazio di lavoro. Chiedi a un amministratore Intercom che può installare app di accedere al posto tuo.

Intercom viene sempre considerato lavoro e associato all’azienda indicata nel nome del suo spazio di lavoro.

## Condividi con la tua Fleet di lavoro

In **Fleet**, apri la tua Fleet di lavoro, vai in **Connessioni condivise** e scegli **Condividi Intercom**. Controlla i nomi e gli indirizzi email per scegliere chi può accedere. Premi **Accedi per condividere**, accedi allo stesso spazio di lavoro e autorizza **The Machine (sola lettura)**. I colleghi avranno un accesso separato che consente solo di leggere. La tua connessione continuerà a consentire le risposte. Se l’accesso di sola lettura non è ancora disponibile, la condivisione dovrà attendere.

Stai già condividendo il tuo accesso personale? In **Connessioni**, apri Intercom e scegli **Passa alla sola lettura**. I colleghi potranno continuare a leggere mentre accedi. Le loro Machine sostituiranno la vecchia copia al successivo aggiornamento. Per revocare una vecchia copia al di fuori di The Machine, disinstalla **The Machine** in Intercom e riconnetti la tua connessione per ripristinare le risposte.

Quando qualcuno lascia il team o interrompi la condivisione, la sua Machine elimina la copia condivisa. Per revocare un accesso di sola lettura in Intercom, vai in **Impostazioni**, **App**, **App installate** e disinstalla **The Machine (sola lettura)**. Potrai continuare a rispondere dalla tua connessione. Se la condivisione è ancora attiva, accedi di nuovo per permettere ai colleghi di continuare a leggere.

Se hai condiviso un token incollandolo nell’interfaccia a riga di comando, quando qualcuno lascia il team sostituiscilo con un token di un’app dedicata di sola lettura. Revoca il vecchio token in Intercom.

## Rimuovi Intercom

- Nella dashboard: **Connessioni**, apri Intercom, **Dettagli**, poi **Disconnetti**. La lettura si interrompe, ma i contenuti già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Intercom nella pagina di configurazione.

## Disinstalla da Intercom

In Intercom, apri **Impostazioni**, **App**, **App installate** e rimuovi **The Machine**.
