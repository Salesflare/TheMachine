---
title: Linear
area: connections
summary: Le tue segnalazioni, menzioni, commenti, richieste di revisione e scadenze su Linear. Commenti, modifiche dello stato e dell’assegnatario e nuove segnalazioni attendono la tua conferma.
covers: connector:linear
code: connectors/linear.py, linear_writes.py
site: Sign in with Linear, Connect, More sources, Remove
translated: 6176859bb522b662
---
## Cosa legge

La tua casella di posta di Linear e le segnalazioni assegnate a te. Importa:

- Le segnalazioni assegnate a te: quelle nuove e quelle con stato, scadenza o titolo modificato. Quando una segnalazione viene completata o annullata in Linear, la relativa attività si chiude automaticamente. **Annulla** la riapre.
- Le menzioni che ti riguardano e i commenti e le risposte sulle segnalazioni che segui.
- Le richieste di revisione e le segnalazioni aggiunte al triage.
- I promemoria delle scadenze.

Ogni elemento diventa un’attività solo quando richiede il tuo intervento, in base al suo contenuto. Le modifiche che fai tu non vengono importate. La prima sincronizzazione risale a 7 giorni prima. Le persone vengono collegate al tuo [Graph](graph.md) usando l’indirizzo email che Linear mostra per loro.

Per usarlo solo per svolgere attività, disattiva **Leggere le segnalazioni** in **Dettagli**.

## Cosa può fare

Per ognuna di queste azioni, l’attività attende la tua conferma:

- Commentare una segnalazione a cui si riferisce l’attività o rispondere nella discussione di un commento. Il commento viene pubblicato a tuo nome.
- Modificare lo stato della segnalazione, scegliendone uno tra quelli del team.
- Assegnarla a una persona del team o a te.
- Creare una nuova segnalazione in uno dei tuoi team.

Non elimina, archivia né sposta mai una segnalazione in un altro team.

## Collegalo

1. Nella dashboard: **Connessioni**, **+ Aggiungi**, Linear. Oppure, nella pagina di configurazione di una Machine ospitata, all’indirizzo app.themachine.computer/setup: **Altre fonti**, Linear. Sul tuo computer, prima associala al tuo account.
2. Premi **Accedi con Linear**, scegli il tuo spazio di lavoro e autorizza l’accesso.
3. Tornato su The Machine, verifica subito l’accesso e mostra il nome dello spazio di lavoro.

Per aggiungere un altro spazio di lavoro, aggiungi di nuovo Linear. Scegli **Lavoro** o **Personale**, come per qualsiasi connessione.

## Incolla una chiave API

In **Oppure incolla una chiave API**, premi **Recupera il tuo token**. Linear apre **Impostazioni**, **Sicurezza e accesso**: crea una chiave API personale, copiala, incollala e premi **Collega**. Sul tuo computer, anche `assistant connect linear` te la chiede.

## Rimuovilo

- Nella dashboard: **Connessioni**, apri Linear, **Dettagli**, poi **Disconnetti**. Gli elementi già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Linear nella pagina di configurazione.

## Revoca l’accesso in Linear

In Linear: **Impostazioni**, **Sicurezza e accesso**, poi revoca l’accesso di The Machine tra le applicazioni autorizzate. Se hai incollato una chiave, revocala nella stessa pagina.
