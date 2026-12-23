---
title: Intercom
area: connections
summary: Le conversazioni con i clienti nel tuo spazio di lavoro Intercom. Risponde a tuo nome solo dopo che invii il messaggio.
covers: connector:intercom
code: connectors/intercom.py, machine/sending/intercom_send.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 38d3034b60dcf990
---
## Cosa legge

Legge le conversazioni con i clienti nel tuo spazio di lavoro Intercom: quelle degli ultimi 7 giorni al momento della connessione e poi le nuove conversazioni man mano che arrivano. Legge anche a quale spazio di lavoro e a quale collega è associato l’accesso e, per le conversazioni avviate dal tuo team, a quale cliente sono state inviate, così può mostrarne il nome.

La Posta in arrivo e il visualizzatore dei messaggi mantengono lo spazio tra i paragrafi di ogni fumetto, anche quando la connessione in sola lettura è condivisa con te. Le interruzioni di riga singole restano singole. Le conversazioni meno recenti recuperano la spaziatura quando vengono sincronizzate normalmente.

## Cosa può fare

Con **Accedi con Intercom** sul tuo account, può rispondere a tuo nome in una conversazione solo dopo che premi **Invia** sul testo esatto. Non assegna, chiude o etichetta conversazioni, né aggiunge note. Se condividi il tuo Intercom con la tua Fleet, puoi continuare a rispondere. Un Intercom condiviso con te tramite la tua Fleet permette solo di leggere.

Gli allegati della bozza vengono inviati insieme alla risposta, nella stessa conversazione: massimo 10 file, per un totale di 18 MB. Aprili dall’attività prima di inviare. Se Intercom rifiuta un file, l’attività te lo segnala e non viene inviato nulla.

Questa connessione non supporta le reazioni ai messaggi.

## Attività da Intercom

Un’attività di Intercom mostra il cliente. **Leggi il messaggio** apre la conversazione, con **Apri in Intercom** nel menu **⋮**. Ogni messaggio è attribuito a chi l’ha scritto: il cliente da una parte, il tuo team e il suo bot dall’altra, anche quando la conversazione è stata avviata da un collega o da una campagna. La risposta viene inviata in quella conversazione insieme ai relativi allegati, a meno che tu non chieda chiaramente di usare un altro canale.

Una conversazione in una casella di supporto condivisa resta al team, a meno che non ti sia assegnata, non sia indirizzata a te o un collega non te la passi. Quando un collega prende in carico una conversazione in Intercom, la relativa attività si chiude automaticamente e puoi **Annulla**re l’azione. Su un Intercom condiviso con te, le tue conversazioni sono quelle assegnate al collega a cui rispondi.

Un’attività di Intercom si chiude automaticamente anche quando qualcuno del team chiude la conversazione in Intercom o le risponde e il cliente non scrive più, se l’attività chiedeva solo una risposta. Vale anche se hai risposto appena prima che arrivasse l’attività, prima che The Machine leggesse la tua risposta. Una nota, un posticipo o la risposta di un bot non valgono.

Quando la tua Machine non può rispondere in Intercom (perché è condiviso con te in sola lettura, le risposte non sono attive o non è connesso), la bozza viene inviata via email. L’attività spiega il motivo e chiede **Inviare via email invece?** Per rispondere in Intercom, tocca **Collega il tuo Intercom** nell’attività e accedi. A quel punto, l’attività viene riscritta come risposta in Intercom. Non viene inviato nulla prima che tu lo invii.

Il tuo Intercom e un Intercom condiviso con te per lo stesso spazio di lavoro non leggono entrambi: quello condiviso resta inattivo e le sue conversazioni vengono trasferite al tuo, una sola volta ciascuna.

## Collegalo

1. Nella dashboard: **Connessioni**, **Clienti**, Intercom. Oppure, nella pagina di configurazione di una Machine ospitata, all’indirizzo app.themachine.computer/setup: **Altre fonti**, Intercom. Sul tuo computer, prima abbinala al tuo account.
2. Premi **Accedi con Intercom**.
3. Autorizza The Machine (creata da Salesflare) in Intercom. Tornerai alla pagina da cui eri partito.

Accedendo a un altro spazio di lavoro, aggiungi un secondo account Intercom.

Hai effettuato la connessione prima di dicembre 2026? Intercom potrebbe non consentire ancora a The Machine di leggere i contatti, quindi una conversazione avviata dal tuo team mostra Mittente sconosciuto. In tal caso, un’attività ti chiede di **Riconnetti** una volta. Dopo, anche le conversazioni già importate mostreranno il nome del cliente, qualche conversazione alla volta.

Il problema persiste dopo la riconnessione? Non puoi autorizzare app in quello spazio di lavoro. Chiedi a un amministratore Intercom autorizzato a installare app di accedere al posto tuo.

Intercom viene sempre considerato lavoro, per l’azienda indicata dal nome del suo spazio di lavoro.

## Condividilo con la tua Fleet di lavoro

In **Fleet**, apri la tua Fleet di lavoro, vai a **Connessioni condivise** e scegli **Condividi Intercom**. Controlla nomi e indirizzi email per scegliere chi può accedere. Premi **Accedi per condividere**, accedi allo stesso spazio di lavoro e autorizza **The Machine (Read Only)**. Ogni collega avrà un accesso separato che permette solo di leggere. La tua connessione continuerà a consentirti di rispondere. Se l’accesso in sola lettura non è ancora disponibile, la condivisione resta in attesa.

Stai già condividendo il tuo accesso? In **Connessioni**, apri Intercom e scegli **Passa alla sola lettura**. I colleghi potranno continuare a leggere mentre accedi. Le loro Machine sostituiranno la vecchia copia alla sincronizzazione successiva. Per revocare qualsiasi vecchia copia al di fuori di The Machine, disinstalla **The Machine** in Intercom e riconnetti la tua connessione per ripristinare la possibilità di rispondere.

Quando una persona se ne va o interrompi la condivisione, la sua Machine elimina la copia condivisa. Per revocare un accesso in sola lettura in Intercom, vai a **Impostazioni**, **App**, **App installate** e disinstalla **The Machine (Read Only)**. Potrai continuare a rispondere dal tuo account. Se la condivisione è ancora attiva, accedi di nuovo così i colleghi possono continuare a leggere.

Se hai condiviso un token incollandolo nella CLI, quando qualcuno se ne va sostituiscilo con un token creato da un’app dedicata in sola lettura. Revoca il vecchio token in Intercom.

## Rimuovilo

- Nella dashboard: **Connessioni**, apri Intercom, **Dettagli**, poi **Disconnetti**. Intercom smette di essere letto. I contenuti già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Intercom nella pagina di configurazione.

## Disinstallalo da Intercom

In Intercom, apri **Impostazioni**, **App**, **App installate** e rimuovi The Machine.
