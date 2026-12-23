---
title: LeadDelta
area: connections
summary: Email, numeri di telefono e ruoli delle tue connessioni LinkedIn, aggiunti alle persone che già conosci. È solo in lettura.
covers: connector:leaddelta
code: connectors/leaddelta.py, leaddelta_people.py, onboarding.py
site: Connect, More sources, Remove
translated: 035b7772da8d22e2
---
## Cosa legge

Le tue connessioni LinkedIn, così come le conserva LeadDelta: nome, indirizzi email, numero di telefono, qualifica, azienda e località. Legge l’intero elenco circa una volta al giorno.

Aggiunge queste informazioni alle persone già presenti nel tuo [Graph](graph.md), senza mai aggiungerne di nuove. Cerca prima una corrispondenza tramite indirizzo email, oppure tramite nome quando nel tuo Graph e tra le connessioni c’è una sola persona con quel nome. Alla persona corrispondente vengono aggiunti qualifica, azienda, località, numero di telefono e indirizzi email. Così, se in seguito arriva un’email da quella persona, viene riconosciuta fin dal primo messaggio.

Quando cambia la qualifica o l’azienda di una persona, la sua pagina lo segnala una sola volta, con la stessa riga che LinkedIn mostra per le connessioni. Non importa messaggi e non crea attività.

## Cosa può fare

LeadDelta non può fare nulla. Si limita a leggere e non modifica, non aggiunge tag e non elimina alcun contatto.

## Di cosa ha bisogno

Una chiave API di LeadDelta, inclusa nei piani a pagamento. LeadDelta non permette alle app di accedere con un account, solo con questa chiave. La chiave potrebbe anche modificare i tuoi dati su LeadDelta, quindi The Machine chiede sempre soltanto l’elenco dei tuoi contatti.

## Collega

1. In LeadDelta: **Integrazioni**, **Chiave API**, **Genera chiave API**. Copiala.
2. Nella dashboard: **Connessioni**, **Clienti**, LeadDelta. Oppure, nella pagina di configurazione di una Machine ospitata, su app.themachine.computer/setup: **Altre fonti**, LeadDelta. Sul tuo computer, anche `assistant connect leaddelta` te la chiede.
3. Incolla la chiave e premi **Collega**.

La chiave viene verificata subito. Se in seguito LeadDelta non la accetta più, LeadDelta in **Connessioni** ti chiederà una nuova chiave.

## Rimuovila

- Nella dashboard: **Connessioni**, apri LeadDelta, **Dettagli**, poi **Disconnetti**. I dati già aggiunti restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a LeadDelta nella pagina di configurazione.
- **Elimina definitivamente** su una persona rimuove anche i dati che LeadDelta aveva aggiunto. Non verranno reimportati alla lettura successiva.

## Revoca la chiave in LeadDelta

In LeadDelta: **Integrazioni**, **Chiave API**, poi crea una nuova chiave o rimuovila.
