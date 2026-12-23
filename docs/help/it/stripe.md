---
title: Stripe
area: connections
summary: Pagamenti non riusciti, contestazioni, cancellazioni e nuovi abbonamenti importanti. Accesso in sola lettura.
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 73bfc4b90c338b08
---
## Cosa legge

Gli eventi del tuo account Stripe per cui potrebbe servire il tuo intervento: pagamenti non riusciti, contestazioni, cancellazioni e nuovi abbonamenti importanti, con il relativo cliente. L’indirizzo email del cliente collega l’evento alla persona e alla sua organizzazione nel [Graph](graph.md).

Un pagamento non riuscito indica a cosa si riferiva (un primo pagamento, un rinnovo) e quando Stripe riproverà. Non indica perché la carta è stata rifiutata: l’evento di Stripe non include questa informazione, quindi aprilo in Stripe per scoprire il motivo.

La tua Machine legge i nuovi eventi ogni 15 minuti. Per leggerli subito, premi **Controlla ora** in **Attività**.

## Cosa può fare

Niente su Stripe. Non emette mai rimborsi, non riprova i pagamenti e non modifica nulla. Richiede solo l’accesso in lettura, come Stripe mostra prima dell’installazione.

## Collegala

Accedi con Stripe, è il modo più semplice:

1. Nella dashboard: **Connessioni**, **Clienti**, Stripe. Oppure, nella pagina di configurazione di una Machine ospitata, su app.themachine.computer/setup: **Altre fonti**, Stripe. Sul tuo computer, prima abbinala al tuo account.
2. Premi **Accedi con Stripe**. Stripe ti chiederà quale account usare e ti mostrerà cosa può leggere The Machine.
3. Premi **Installa**. Tornerai alla pagina da cui eri partito e Stripe sarà collegato.

Sul tuo computer, puoi anche incollare una chiave limitata:

1. In Stripe, crea una chiave limitata con accesso in lettura a Events, Customers e Account, e nessun accesso a tutto il resto.
2. Trova l’ID del tuo account (acct_...) in Settings, Business details.
3. Apri Stripe come descritto sopra (oppure esegui `assistant connect stripe`), apri **Oppure incolla una chiave limitata**, incolla l’ID dell’account e la chiave, poi premi **Collega**.

Sul tuo computer, se Accedi con Stripe non è ancora disponibile, Connessioni te lo indica e apre subito questo modulo.

## Collegala una volta per il team

In una Fleet di lavoro, chi la possiede o chi l’amministra collega Stripe una volta e lo condivide con il team:

1. Collega Stripe alla tua Machine (sopra). Anche il riquadro **Connessioni condivise** nella scheda Fleet include **Collega Stripe**.
2. Nella scheda Fleet, apri **Condividi Stripe**. Tutti sono selezionati: deseleziona chi non deve avere accesso. Premi **Condividi**.

Anche le Machines dei tuoi colleghi potranno leggerlo. In Connessioni è indicato chi l’ha condiviso; solo chi amministra la Fleet può modificarlo o interromperlo. La tua Machine rinnova il loro accesso ogni ora, quindi se è spenta, l’accesso a Stripe viene sospeso. Nessuno riceve le tue credenziali. Se accedi di nuovo con Stripe, la condivisione resta attiva. Scopri di più: [Fleet](fleet.md).

Hai condiviso una chiave incollata? I tuoi colleghi potrebbero averla ancora, quindi accedere con Stripe aggiunge l’accesso accanto alla chiave, che resta condivisa. Per passare all’accesso con Stripe, **Interrompi condivisione**, revoca la chiave in Stripe e poi condividi l’accesso.

Se un collega collega anche lo stesso account Stripe per conto suo, gli eventi vengono letti una sola volta: la connessione condivisa resta inattiva.

Non è possibile condividere Stripe se è collegato tramite un servizio la cui unica chiave dà accesso anche ad altre app. Collega Stripe direttamente per il team.

## Rimuovila

- Nella dashboard: **Connessioni**, apri Stripe, **Dettagli**, poi **Disconnetti**. I dati già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Stripe nella pagina di configurazione.
- Se l’hai condiviso con una Fleet: prima premi **Interrompi condivisione** nella scheda Fleet.

## Revoca l’accesso da Stripe

- Se hai effettuato l’accesso con Stripe: in Stripe, apri Settings, Installed apps e disinstalla The Machine. L’accesso termina subito. Su una Machine ospitata, Stripe si disconnette automaticamente, di solito entro pochi minuti. Sul tuo computer, o se condividi la connessione con una Fleet, resta nell’elenco e ti chiede di accedere di nuovo finché non la disconnetti.
- Se hai usato una chiave limitata: in Stripe, apri Developers, API keys e cancella la chiave o ruotala.
