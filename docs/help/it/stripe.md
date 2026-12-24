---
title: Stripe
area: connections
summary: Pagamenti non riusciti, contestazioni, annullamenti e nuovi abbonamenti di importo elevato. Legge soltanto.
covers: connector:stripe
code: connectors/stripe.py, machine/fleet/shared_connectors.py
site: Sign in with Stripe, Connect, More sources, Share Stripe, Connect Stripe, Remove
translated: 7380af1e4ab5a608
---
## Cosa legge

Gli eventi del tuo account Stripe che potrebbero richiedere il tuo intervento: pagamenti non riusciti, contestazioni, annullamenti e nuovi abbonamenti di importo elevato, con il cliente a cui si riferiscono. L’email del cliente collega l’evento a quella persona e alla sua organizzazione nel [Graph](graph.md).

Un pagamento non riuscito indica a cosa si riferiva (un primo pagamento, un rinnovo) e quando Stripe riproverà. Non indica perché la carta è stata rifiutata: l’evento di Stripe non include questa informazione, quindi aprilo in Stripe per scoprirne il motivo.

In un account Stripe che hai collegato tu, un pagamento non riuscito diventa un’attività quando Stripe non riproverà, e una contestazione quando serve una risposta. Più pagamenti di piccolo importo possono diventare un’unica attività. Se Stripe sta ancora riprovando o se un collega se ne sta già occupando, non dovrebbe comparire nulla. Un pagamento non riuscito o una contestazione non segna mai un’attività come completata. In un account che un collega ha condiviso con te, spetta a lui occuparsene.

La tua Machine legge i nuovi eventi ogni 15 minuti. Per leggerli subito, premi **Controlla ora** in **Attività**.

## Cosa può fare

Non può fare nulla in Stripe. Non emette mai rimborsi, non riprova i pagamenti e non modifica nulla. Richiede solo l’accesso in lettura, come mostra Stripe prima dell’installazione.

## Collegarlo

Accedi con Stripe, è il modo più semplice:

1. Nella dashboard: **Connessioni**, **Clienti**, Stripe. Oppure, nella pagina di configurazione di una Machine ospitata su app.themachine.computer/setup: **Altre fonti**, Stripe. Sul tuo computer, prima devi associarla al tuo account.
2. Premi **Accedi con Stripe**. Stripe ti chiede quale account usare e mostra cosa può leggere The Machine.
3. Premi **Installa**. Tornerai alla pagina da cui sei partito e Stripe sarà collegato.

Sul tuo computer, puoi invece incollare una chiave limitata:

1. In Stripe, crea una chiave limitata con accesso in lettura a Events, Customers e Account e nessun accesso a tutto il resto. Aggiungi l’accesso in lettura a Charges per vedere a quale cliente si riferisce una contestazione.
2. Trova l’ID del tuo account (acct_...) in Impostazioni, Dettagli dell’attività.
3. Apri Stripe come sopra (oppure esegui `assistant connect stripe`), apri **Oppure incolla una chiave limitata**, incolla l’ID dell’account e la chiave, poi premi **Collega**.

Sul tuo computer, se Accedi con Stripe non è ancora disponibile, Connessioni te lo segnala e apre subito questo modulo.

## Collegarlo una volta per il team

In una Fleet di lavoro, un proprietario o un amministratore collega Stripe una volta e lo condivide con il team:

1. Collega Stripe sulla tua Machine (vedi sopra). Anche il riquadro **Connessioni condivise** nella scheda Fleet contiene **Collega Stripe**.
2. Nella scheda Fleet, apri **Condividi Stripe**. Tutte le persone sono selezionate; deseleziona chi non deve accedervi. Premi **Condividi**.

Anche le Machine dei colleghi potranno leggerlo. Connessioni mostra chi l’ha condiviso e solo gli amministratori della Fleet possono modificarlo o interromperne la condivisione. La tua Machine rinnova l’accesso ogni ora, quindi se è spenta, Stripe non sarà disponibile per loro. Nessuno ottiene le tue credenziali di accesso. Se accedi di nuovo con Stripe, la condivisione resta attiva. Dettagli: [Fleet](fleet.md).

Hai condiviso una chiave incollata? I colleghi potrebbero averla ancora, quindi accedere con Stripe aggiunge l’accesso accanto alla chiave, che resta condivisa. Per passare all’accesso con Stripe, premi **Interrompi condivisione**, revoca la chiave in Stripe, poi condividi l’accesso con Stripe.

Se un collega collega personalmente lo stesso account Stripe, i dati vengono letti una sola volta: la connessione condivisa resta inattiva.

Non puoi condividere una connessione Stripe tramite un servizio la cui chiave permette di accedere anche ad altre app. Collega Stripe direttamente per il team.

## Rimuoverlo

- Nella dashboard: **Connessioni**, apri Stripe, **Dettagli**, poi **Disconnetti**. I dati già importati restano.
  Se colleghi di nuovo lo stesso account, riprende da dove si era interrotta: non importa nulla due volte.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Stripe nella pagina di configurazione.
- Se Stripe è condiviso con una Fleet, prima premi **Interrompi condivisione** nella scheda Fleet.

## Revocare l’accesso in Stripe

- Se hai effettuato l’accesso con Stripe: in Stripe, apri Impostazioni, App installate e disinstalla The Machine. L’accesso termina subito. Su una Machine ospitata, Stripe si disconnette automaticamente, di solito entro pochi minuti. Sul tuo computer, o se condividi Stripe con una Fleet, la connessione resta nell’elenco e ti chiede di accedere di nuovo finché non la disconnetti.
- Se hai usato una chiave limitata: in Stripe, apri Developers, API keys ed elimina la chiave o generane una nuova.
