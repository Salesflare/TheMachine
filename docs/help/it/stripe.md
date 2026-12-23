---
title: Stripe
area: connections
summary: Pagamenti non riusciti, contestazioni, annullamenti e nuovi abbonamenti di importo elevato. Può solo leggere i dati.
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 60538f290ede889c
---
## Cosa legge

Gli eventi del tuo account Stripe che potrebbero richiedere il tuo intervento: pagamenti non riusciti, contestazioni, annullamenti e nuovi abbonamenti di importo elevato, con il cliente a cui si riferiscono. L’indirizzo email del cliente collega l’evento alla persona e alla sua organizzazione nel [Graph](graph.md).

Un pagamento non riuscito indica a cosa si riferiva, per esempio a un primo pagamento o a un rinnovo, e quando Stripe riproverà. Non indica perché la carta è stata rifiutata: l’evento di Stripe non include questa informazione, quindi aprilo in Stripe per scoprirlo.

Se hai collegato tu l’account Stripe, un pagamento non riuscito diventa un’attività quando Stripe non farà altri tentativi, e una contestazione diventa un’attività quando serve una risposta. Più pagamenti di piccolo importo possono essere raggruppati in un’unica attività. Se Stripe sta ancora riprovando o un membro del team se ne sta già occupando, non dovrebbe comparire alcuna attività. Un pagamento non riuscito o una contestazione non contrassegna mai un’attività come completata. In un account condiviso da un membro del team, spetta a quella persona intervenire.

La tua Machine controlla gli eventi ogni 15 minuti. Per leggerli subito, premi **Controlla ora** in **Attività**.

## Cosa può fare

Non può fare nulla in Stripe. Non emette mai rimborsi, non riprova i pagamenti e non modifica nulla. Richiede solo l’accesso in lettura, e Stripe te lo mostra prima dell’installazione.

## Collega Stripe

Accedi con Stripe, è il modo più semplice:

1. Nella dashboard: **Connessioni**, **Clienti**, Stripe. Oppure, nella pagina di configurazione di una Machine ospitata, su app.themachine.computer/setup: **Altre fonti**, Stripe. Sul tuo computer, prima devi associarla al tuo account.
2. Premi **Accedi con Stripe**. Stripe ti chiede quale account usare e mostra cosa può leggere The Machine.
3. Premi **Installa**. Tornerai alla pagina da cui eri partito e Stripe sarà collegato.

Sul tuo computer puoi anche incollare una chiave limitata:

1. In Stripe, crea una chiave limitata con accesso in lettura a Events, Customers e Account, e nessun accesso a tutto il resto. Aggiungi l’accesso in lettura a Charges per vedere a quale cliente si riferisce una contestazione.
2. Trova l’ID del tuo account (acct_...) in Settings, Business details.
3. Apri Stripe come descritto sopra (oppure esegui `assistant connect stripe`), apri **Oppure incolla una chiave limitata**, incolla l’ID dell’account e la chiave, poi premi **Collega**.

Sul tuo computer, se l’opzione Accedi con Stripe non è ancora disponibile, Connessioni te lo segnala e apre direttamente questo modulo.

## Collega Stripe una volta per il team

In una Fleet di lavoro, una persona proprietaria o amministratrice collega Stripe una volta e lo condivide con il team:

1. Collega Stripe sulla tua Machine (sopra). Nel riquadro **Connessioni condivise** della scheda Fleet trovi anche **Collega Stripe**.
2. Nella scheda Fleet, apri **Condividi Stripe**. Il team è selezionato per intero; deseleziona chi non deve averlo. Premi **Condividi**.

Anche le Machines dei membri del team potranno leggere i dati. In Connessioni puoi vedere chi ha condiviso l’accesso. Solo le persone amministratrici della Fleet possono modificarlo o interromperlo. La tua Machine rinnova l’accesso ogni ora, quindi se è spenta, l’accesso a Stripe del team viene sospeso. Nessuno riceve le tue credenziali di accesso. Se accedi di nuovo con Stripe, l’accesso resta condiviso. Per saperne di più: [Fleet](fleet.md).

Hai condiviso una chiave incollata? I membri del team potrebbero averla ancora, quindi accedendo con Stripe aggiungi l’accesso accanto alla chiave, che resta condivisa. Per cambiare metodo, premi **Interrompi condivisione**, revoca la chiave in Stripe e poi condividi l’accesso con Stripe.

Se un membro del team collega anche lo stesso account Stripe per conto proprio, i dati vengono letti una sola volta: la connessione condivisa resta inattiva.

Non è possibile condividere Stripe se è collegato tramite un servizio che usa un’unica chiave per accedere anche ad altre app. Collega Stripe direttamente per il team.

## Rimuovi Stripe

- Nella dashboard: **Connessioni**, apri Stripe, **Dettagli**, poi **Disconnetti**. I dati già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Stripe nella pagina di configurazione.
- Se è condiviso con una Fleet, prima premi **Interrompi condivisione** nella scheda Fleet.

## Revoca l’accesso in Stripe

- Se hai effettuato l’accesso con Stripe: in Stripe, apri Settings, Installed apps e disinstalla The Machine. L’accesso termina subito. Su una Machine ospitata, Stripe si disconnette automaticamente, di solito entro pochi minuti. Sul tuo computer, oppure se lo condividi con una Fleet, Stripe resta nell’elenco e ti chiede di accedere di nuovo finché non lo disconnetti.
- Se usi una chiave limitata: in Stripe, apri Developers, API keys ed elimina la chiave o ruotala.
