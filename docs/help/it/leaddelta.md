---
title: LeadDelta
area: connections
summary: Email, numeri di telefono e ruoli dei tuoi contatti LinkedIn, aggiunti alle persone che conosci già. È solo in lettura.
covers: connector:leaddelta
code: connectors/leaddelta.py, machine/people/leaddelta.py, onboarding.py
site: Connect, More sources, Remove
translated: cafb583f1093a78b
---
## Cosa legge

I tuoi contatti LinkedIn, così come LeadDelta li conserva: nome, indirizzi email, numero di telefono, ruolo, azienda e località. Legge l’intero elenco circa una volta al giorno.

Aggiunge queste informazioni alle persone già presenti nel tuo [Graph](graph.md) e non aggiunge mai nuovi contatti. Prima abbina i contatti tramite indirizzo email; se nel tuo Graph e tra i contatti LinkedIn c’è una sola persona con quel nome, li abbina tramite nome. Alla persona abbinata aggiunge ruolo, azienda, località, numero di telefono e indirizzi email. Così, quando in seguito ricevi un’email da uno di quei contatti, sai chi è fin dal primo messaggio.

Quando cambia il ruolo o l’azienda di una persona, la sua pagina lo segnala una volta, con la stessa frase che compare nei contatti LinkedIn. Non importa messaggi e non crea attività.

## Cosa può fare

Niente in LeadDelta. Legge soltanto e non modifica, tagga né elimina mai un contatto.

## Cosa richiede

Una chiave API di LeadDelta, disponibile con i piani a pagamento. LeadDelta non offre l’accesso per le app, ma solo questa chiave. La chiave potrebbe consentire di modificare anche i tuoi dati LeadDelta, quindi The Machine chiede solo l’elenco dei tuoi contatti.

## Collegarlo

1. In LeadDelta: **Integrazioni**, **Chiave API**, **Genera chiave API**. Copiala.
2. Nella dashboard: **Connessioni**, **Clienti**, LeadDelta. Oppure, nella pagina di configurazione di una Machine ospitata, su app.themachine.computer/setup: **Altre fonti**, LeadDelta. Sul tuo computer, anche `assistant connect leaddelta` te la chiede.
3. Incolla la chiave e premi **Collega**.

La chiave viene verificata subito. Se in seguito LeadDelta la rifiuta, LeadDelta in **Connessioni** ti chiederà una nuova chiave.

## Rimuoverlo

- Nella dashboard: **Connessioni**, apri LeadDelta, **Dettagli**, poi **Disconnetti**. Le informazioni già aggiunte restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a LeadDelta nella pagina di configurazione.
- Selezionando **Elimina definitivamente** su una persona, rimuovi anche le informazioni che LeadDelta aveva aggiunto. Non verranno importate di nuovo alla lettura successiva.

## Revocare la chiave in LeadDelta

In LeadDelta: **Integrazioni**, **Chiave API**, poi crea una nuova chiave o rimuovi quella attuale.
