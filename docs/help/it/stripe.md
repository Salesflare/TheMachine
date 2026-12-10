---
title: Stripe
area: connections
summary: Pagamenti non riusciti, contestazioni, cancellazioni e nuovi abbonamenti di importo elevato. Può solo leggere.
covers: connector:stripe
code: connectors/stripe.py, shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 6fa85b970e8685b0
---
## Cosa legge

Gli eventi del tuo account Stripe che potrebbero richiedere il tuo intervento: pagamenti non riusciti, contestazioni, cancellazioni e nuovi abbonamenti di importo elevato, con il cliente a cui si riferiscono. L’email del cliente collega l’evento a quella persona e alla sua organizzazione nel [Graph](graph.md).

Un pagamento non riuscito indica a cosa si riferiva (un primo pagamento, un rinnovo) e quando Stripe riproverà. Non indica perché la carta è stata rifiutata: l’evento di Stripe non include questo dato, quindi aprilo in Stripe per scoprirne il motivo.

## Cosa può fare

Non può fare nulla su Stripe. Non emette mai rimborsi, non riprova i pagamenti e non modifica nulla. Richiede solo l’accesso in lettura, come indicato da Stripe prima dell’installazione.

## Collegala

Accedi con Stripe, è il modo più semplice:

1. Nella dashboard: **Connessioni**, **Clienti**, Stripe. Oppure, nella pagina di configurazione di una Machine ospitata, su app.themachine.computer/setup: **Altre fonti**, Stripe. Sul tuo computer, prima associala al tuo account.
2. Premi **Accedi con Stripe**. Stripe ti chiederà quale account usare e ti mostrerà cosa può leggere The Machine.
3. Premi **Installa**. Tornerai alla pagina da cui eri partito e Stripe sarà collegato.

Sul tuo computer, puoi anche incollare una chiave limitata:

1. In Stripe, crea una chiave limitata con accesso in lettura a Events, Customers e Account, e nessun accesso a tutto il resto.
2. Trova l’ID del tuo account (acct_...) in Settings, Business details.
3. Apri Stripe come indicato sopra (oppure esegui `assistant connect stripe`), apri **Oppure incolla una chiave limitata**, incolla l’ID dell’account e la chiave, poi premi **Collega**.

Sul tuo computer, se Accedi con Stripe non è ancora disponibile, Connessioni te lo segnala e apre subito questo modulo.

## Collegala una volta per il tuo team

In una Fleet di lavoro, una persona proprietaria o amministratrice collega Stripe una volta e lo condivide con il team:

1. Collega Stripe alla tua Machine (sopra). Nel riquadro **Connessioni condivise** della scheda Fleet trovi anche **Collega Stripe**.
2. Nella scheda Fleet, apri **Condividi Stripe**. Tutti sono selezionati: deseleziona chi non deve riceverlo. Premi **Condividi**.

Anche le Machine delle altre persone del team potranno leggerlo. In Connessioni puoi vedere chi l’ha condiviso; solo le persone amministratrici della Fleet possono modificarlo o interromperne la condivisione. La tua Machine rinnova l’accesso ogni ora, quindi quando è spenta, l’accesso a Stripe del team viene sospeso. Nessuno ottiene le tue credenziali di accesso. Accedendo di nuovo con Stripe, la condivisione rimane attiva. Per i dettagli, consulta [Fleet](fleet.md).

Hai condiviso una chiave incollata? Le altre persone del team potrebbero averla ancora, quindi accedere con Stripe aggiunge l’accesso e mantiene condivisa la chiave. Per passare all’accesso con Stripe, **Interrompi condivisione**, revoca la chiave in Stripe e poi condividi l’accesso con Stripe.

Se una persona del team collega anche lo stesso account Stripe per conto proprio, l’account viene letto una sola volta: la connessione condivisa resta inattiva.

Non è possibile condividere Stripe se è collegato tramite un servizio la cui chiave consente di accedere anche ad altre app. Collega Stripe direttamente per il team.

## Rimuovila

- Nella dashboard: **Connessioni**, apri Stripe, **Dettagli**, poi **Disconnetti**. I dati già importati rimangono.
- Su una Machine ospitata, se hai effettuato l’accesso a Stripe, vedrai **Disconnetti ↗**, che apre la pagina di configurazione: premi **Rimuovi** accanto a Stripe.
- Se l’hai condivisa con una Fleet, prima seleziona **Interrompi condivisione** nella scheda Fleet.

## Revoca l’accesso in Stripe

- Se hai effettuato l’accesso con Stripe: in Stripe, apri Settings, Installed apps e rimuovi The Machine.
- Per una chiave limitata: in Stripe, apri Developers, API keys ed elimina o ruota la chiave.
