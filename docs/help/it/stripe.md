---
title: Stripe
area: connections
summary: Pagamenti non riusciti, contestazioni, cancellazioni e nuovi abbonamenti importanti. Legge soltanto.
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: cc1d97a4e09c2569
---
## Cosa legge

Gli eventi del tuo account Stripe che potrebbero richiedere il tuo intervento: pagamenti non riusciti, contestazioni, cancellazioni e nuovi abbonamenti importanti, con il cliente a cui si riferiscono. L’email del cliente collega l’evento alla persona e alla sua organizzazione nel [Graph](graph.md).

Un pagamento non riuscito indica a cosa si riferiva (un primo pagamento, un rinnovo) e quando Stripe riproverà. Non indica perché la carta è stata rifiutata: l’evento di Stripe non include questa informazione, quindi aprilo in Stripe per scoprirne il motivo.

In un account Stripe che hai collegato tu, un pagamento non riuscito diventa un’attività quando Stripe non riproverà, e una contestazione quando richiede una risposta. Più eventi di importo ridotto possono diventare un’unica attività. Se Stripe sta ancora riprovando o se una persona del team se ne sta già occupando, non dovrebbe comparire nulla. Un pagamento non riuscito o una contestazione non segna mai un’attività come completata. In un account condiviso con te da una persona del team, spetta a quella persona occuparsene.

La tua Machine legge i nuovi eventi ogni 15 minuti. Per leggerli subito, premi **Controlla ora** in **Attività**.

## Cosa può fare

Non può fare nulla in Stripe. Non emette mai rimborsi, non riprova i pagamenti e non modifica nulla. Richiede solo l’accesso in lettura, come indicato da Stripe prima di installarla.

## Collegala

Accedi con Stripe, il modo più semplice:

1. Nella dashboard: **Connessioni**, **Clienti**, Stripe. Oppure, nella pagina di configurazione di una Machine ospitata, su app.themachine.computer/setup: **Altre fonti**, Stripe. Sul tuo computer, prima collega il computer al tuo account.
2. Premi **Accedi con Stripe**. Stripe ti chiede quale account usare e mostra a cosa può accedere The Machine.
3. Premi **Installa**. Torni alla pagina da cui eri partito e Stripe è collegato.

Sul tuo computer, puoi invece incollare una chiave limitata:

1. In Stripe, crea una chiave limitata con accesso in lettura a Events, Customers e Account, e nessun accesso a tutto il resto. Aggiungi l’accesso in lettura a Charges per vedere a quale cliente si riferisce una contestazione.
2. Trova l’ID del tuo account (acct_...) in Impostazioni, Dettagli dell’attività.
3. Apri Stripe come descritto sopra (oppure esegui `assistant connect stripe`), apri **Oppure incolla una chiave limitata**, incolla l’ID dell’account e la chiave, poi premi **Collega**.

Sul tuo computer, se l’opzione Accedi con Stripe non è ancora disponibile, Connessioni te lo segnala e apre subito questo modulo.

## Collegala una sola volta per il team

In una Fleet di lavoro, una persona proprietaria o amministratrice collega Stripe una sola volta e lo condivide con il team:

1. Collega Stripe sulla tua Machine (vedi sopra). Nel riquadro **Connessioni condivise** della scheda **Fleet** trovi anche **Collega Stripe**.
2. Nella scheda Fleet, apri **Condividi Stripe**. Tutte le persone sono selezionate: deseleziona chi non deve avervi accesso. Premi **Condividi**.

Anche le Machine delle persone del team potranno leggerlo. Connessioni mostra chi lo ha condiviso; solo le persone amministratrici della Fleet possono modificarlo o interromperne la condivisione. La tua Machine rinnova ogni ora il loro accesso, quindi se è disattivata, l’accesso a Stripe viene sospeso. Nessuno riceve le tue credenziali di accesso. Se accedi di nuovo con Stripe, la condivisione rimane attiva. Per i dettagli, consulta [Fleet](fleet.md).

Hai condiviso una chiave incollata? Le persone del team potrebbero averla ancora, quindi accedere con Stripe aggiunge l’accesso accanto alla chiave, che resta condivisa. Per passare all’accesso con Stripe, premi **Interrompi condivisione**, revoca la chiave in Stripe, poi condividi l’accesso con Stripe.

Se una persona del team collega anche autonomamente lo stesso account Stripe, l’account viene letto una sola volta: quello condiviso rimane inattivo.

Non puoi condividere Stripe se è collegato tramite un servizio la cui chiave consente di accedere anche ad altre app. Collega invece Stripe direttamente per il team.

## Rimuovila

- Nella dashboard: **Connessioni**, apri Stripe, **Dettagli**, poi **Disconnetti**. I dati già importati restano.
  Se ricolleghi lo stesso account, la sincronizzazione riprende da dove si era interrotta: non viene importato nulla due volte.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Stripe nella pagina di configurazione.
- Se è condivisa con una Fleet, prima premi **Interrompi condivisione** nella scheda Fleet.

## Revoca l’accesso in Stripe

- Se hai effettuato l’accesso con Stripe: in Stripe, apri Impostazioni, App installate e disinstalla The Machine. L’accesso termina subito. Su una Machine ospitata, Stripe si disconnette automaticamente, di solito entro pochi minuti. Sul tuo computer, o se la condividi con una Fleet, Stripe resta nell’elenco e ti chiede di accedere di nuovo finché non la disconnetti.
- Se usi una chiave limitata: in Stripe, apri Developers, API keys ed elimina o ruota la chiave.
