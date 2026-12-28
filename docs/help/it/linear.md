---
title: Linear
area: connections
summary: I tuoi ticket, le menzioni, i commenti, le revisioni e le scadenze su Linear. Commenti, cambi di stato o assegnatario e nuovi ticket aspettano la tua conferma.
covers: connector:linear
code: connectors/linear.py, machine/sending/linear_writes.py
site: Sign in with Linear, Connect, More sources, Remove
translated: f8c3218a0db69def
---
## Cosa legge

La tua posta in arrivo di Linear e i ticket assegnati a te. Include:

- Ticket assegnati a te: quelli nuovi e quelli il cui stato, la scadenza o il titolo è cambiato. Quando un ticket viene completato o annullato in Linear, la relativa attività viene chiusa automaticamente. **Annulla** la riapre.
- Menzioni che ti riguardano, commenti e risposte sui ticket che segui.
- Richieste di revisione e ticket aggiunti al triage.
- Promemoria delle scadenze.

Ogni elemento diventa un’attività solo quando richiede il tuo intervento, in base al suo contenuto. Le modifiche che fai tu non vengono importate. La prima sincronizzazione copre gli ultimi 7 giorni. Le persone vengono associate al tuo [Graph](graph.md) tramite l’indirizzo email che Linear mostra per loro.

Per usare la connessione solo per eseguire azioni, disattiva **Leggere i ticket** in **Dettagli**.

## Cosa può fare

Ognuna di queste azioni aspetta la tua conferma nell’attività corrispondente:

- Commentare un ticket a cui si riferisce l’attività o rispondere nella discussione di un commento. Il commento viene pubblicato a tuo nome.
- Cambiare lo stato del ticket, scegliendo uno degli stati previsti dal suo team.
- Assegnarlo a una persona del team o a te.
- Creare un nuovo ticket in uno dei tuoi team.

Non elimina, archivia né sposta mai un ticket in un altro team.

## Collega Linear

1. Nella dashboard: **Connessioni**, **+ Aggiungi**, Linear. Oppure, nella pagina di configurazione di una Machine ospitata, all’indirizzo app.themachine.computer/setup: **Altre fonti**, Linear. Se usi il tuo computer, prima abbinalo al tuo account.
2. Premi **Accedi con Linear**, scegli il workspace e consenti l’accesso.
3. Tornando a The Machine, la connessione verifica subito l’accesso e mostra il nome del workspace.

Per un altro workspace, aggiungi di nuovo Linear. Scegli **Lavoro** o **Personale**, come per qualsiasi connessione.

## Incolla una chiave API

In **Oppure incolla una chiave API**, premi **Recupera il tuo token**. Linear apre **Impostazioni**, **Sicurezza e accesso**: crea una chiave API personale, copiala, incollala e premi **Collega**. Se usi il tuo computer, anche `assistant connect linear` te la chiede.

## Rimuovi la connessione

- Nella dashboard: **Connessioni**, apri Linear, **Dettagli**, poi **Disconnetti**. I contenuti già importati restano.
- Se usi una Machine ospitata, puoi anche premere **Rimuovi** accanto alla connessione nella pagina di configurazione.

## Revoca l’accesso in Linear

In Linear: **Impostazioni**, **Sicurezza e accesso**, poi revoca l’accesso di The Machine tra le applicazioni autorizzate. Se hai incollato una chiave, revocala nella stessa pagina.
