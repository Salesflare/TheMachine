---
title: Linear
area: connections
summary: Le tue segnalazioni, menzioni, commenti, revisioni e scadenze su Linear. Commenti, cambi di stato o assegnatario e nuove segnalazioni aspettano la tua conferma.
covers: connector:linear
code: connectors/linear.py, machine/sending/linear_writes.py
site: Sign in with Linear, Connect, More sources, Remove
translated: f8c3218a0db69def
---
## Cosa legge

La tua casella di posta di Linear e le segnalazioni assegnate a te. Include:

- Segnalazioni assegnate a te: quelle nuove e quelle il cui stato, la scadenza o il titolo è cambiato. Quando una segnalazione viene completata o annullata in Linear, la relativa attività viene chiusa automaticamente. **Annulla** la riapre.
- Menzioni che ti riguardano, commenti e risposte sulle segnalazioni che segui.
- Richieste di revisione e segnalazioni aggiunte al triage.
- Promemoria delle scadenze.

Ogni elemento diventa un’attività solo quando richiede il tuo intervento, in base al suo contenuto. Le modifiche che fai tu non vengono importate. La prima sincronizzazione copre gli ultimi 7 giorni. Le persone vengono associate al tuo [Graph](graph.md) tramite l’indirizzo email che Linear mostra per loro.

Per usare la connessione solo per eseguire azioni, disattiva **Leggere le segnalazioni** in **Dettagli**.

## Cosa può fare

Ognuna di queste azioni aspetta la tua conferma nell’attività corrispondente:

- Commentare una segnalazione a cui si riferisce l’attività o rispondere nella discussione di un commento. Il commento viene pubblicato a tuo nome.
- Cambiare lo stato della segnalazione, scegliendo uno degli stati previsti dal suo team.
- Assegnarla a una persona del team o a te.
- Creare una nuova segnalazione in uno dei tuoi team.

Non elimina, archivia né sposta mai una segnalazione in un altro team.

## Collega la connessione

1. Nella dashboard: **Connessioni**, **+ Aggiungi**, Linear. Oppure, nella pagina di configurazione di una Machine ospitata, all’indirizzo app.themachine.computer/setup: **Altre fonti**, Linear. Se usi il tuo computer, prima collega il tuo account.
2. Premi **Accedi con Linear**, scegli l’area di lavoro e consenti l’accesso.
3. Tornando a The Machine, la connessione verifica subito l’accesso e mostra il nome dell’area di lavoro.

Per un’altra area di lavoro, aggiungi di nuovo Linear. Scegli **Lavoro** o **Personale**, come per qualsiasi connessione.

## Incolla una chiave API

In **Oppure incolla una chiave API**, premi **Recupera il tuo token**. Linear apre **Impostazioni**, **Sicurezza e accesso**: crea una chiave API personale, copiala, incollala e premi **Collega**. Se usi il tuo computer, anche `assistant connect linear` te la chiede.

## Rimuovi la connessione

- Nella dashboard: **Connessioni**, apri Linear, **Dettagli**, poi **Disconnetti**. I contenuti già importati restano.
- Se usi una Machine ospitata, puoi anche premere **Rimuovi** accanto alla connessione nella pagina di configurazione.

## Revoca l’accesso in Linear

In Linear: **Impostazioni**, **Sicurezza e accesso**, poi revoca l’accesso di The Machine tra le applicazioni autorizzate. Se hai incollato una chiave, revocala nella stessa pagina.
