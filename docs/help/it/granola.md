---
title: Granola
area: connections
summary: Note e trascrizioni delle riunioni che hai avuto su Granola. Può solo leggerle.
covers: connector:granola
code: connectors/granola.py, machine/meetings/meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: 418adf8d0c15c712
---
## Cosa legge

Le note e le trascrizioni delle riunioni a cui hai partecipato su Granola: quelle degli ultimi 7 giorni al momento della connessione, poi le nuove man mano che arrivano. Le note ancora in fase di scrittura vengono importate quando Granola le ha completate.

Ogni nota viene associata alla riunione corrispondente nel tuo Calendario, se Granola la identifica; altrimenti, alla riunione che si è tenuta allo stesso orario. Le note di Granola vengono inserite in Note e la trascrizione in Trascrizione, con l’etichetta **Da Granola**. Quello che hai aggiunto tu resta.

Dopo la riunione, The Machine le legge per capire cosa è stato promesso o deciso e cosa è ancora da fare, per esempio «Ti mando la presentazione», e crea attività solo per i prossimi passi ben definiti. Le persone presenti alla riunione vengono collegate al tuo [Graph](graph.md) tramite il loro indirizzo email.

## Cosa può fare

Non può fare nulla su Granola. Legge soltanto e non modifica, condivide o elimina mai una nota.

## Cosa serve

Una chiave API personale di Granola. Granola offre le chiavi API con i piani Business ed Enterprise. La chiave consente di leggere le tue note e quelle condivise con te, così come le visualizzi su Granola.

## Connetti Granola

1. Nell’app desktop di Granola: **Impostazioni**, **Connettori**, **Chiavi API**. Crea una chiave con accesso alle note personali e copiala.
2. Nella dashboard: **Connessioni**, **Riunioni**, Granola. Oppure, nella pagina di configurazione di una Machine ospitata, all’indirizzo app.themachine.computer/setup: **Altre fonti**, Granola. Sul tuo computer, te la chiede anche `assistant connect granola`.
3. Incolla la chiave, scegli **Lavoro** o **Personale** e premi **Collega**.

La chiave viene verificata subito. Se in seguito Granola non la accetta più, in **Connessioni** ti verrà chiesto di inserirne una nuova.

## Rimuovi Granola

- Nella dashboard: **Connessioni**, apri Granola, **Dettagli**, poi **Disconnetti**. I dati già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Granola nella pagina di configurazione.

## Revoca la chiave su Granola

Nell’app desktop di Granola: **Impostazioni**, **Connettori**, **Chiavi API**, poi elimina la chiave.
