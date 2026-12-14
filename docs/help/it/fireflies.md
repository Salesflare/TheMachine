---
title: Fireflies
area: connections
summary: Riepiloghi e trascrizioni delle riunioni registrate da Fireflies. Può solo leggere.
covers: connector:fireflies
code: connectors/fireflies.py, meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: d44f7eeec8bf92ce
---
## Cosa legge

I riepiloghi e le trascrizioni delle riunioni a cui hai partecipato che Fireflies ha creato: quelli degli ultimi 7 giorni quando ti connetti, poi i nuovi man mano che arrivano. Una riunione che Fireflies sta ancora riepilogando viene aggiunta solo quando ha finito.

Ogni elemento viene associato alla riunione corrispondente nel tuo Calendario: quella indicata da Fireflies, altrimenti la riunione con lo stesso link Zoom o Google Meet, oppure quella che si è svolta allo stesso orario. Il riepilogo, le attività da svolgere e le parole chiave di Fireflies vengono aggiunti in Note, mentre la trascrizione con chi ha parlato va in Trascrizione. Sono contrassegnati con **Da Fireflies**. Ciò che hai aggiunto tu resta invariato.

Dopo la riunione, The Machine legge questi contenuti per individuare promesse, decisioni e impegni ancora in sospeso, come «Manderò le slide», e crea attività solo per i passaggi successivi ben definiti. Le persone che partecipano alla riunione vengono collegate al tuo [Graph](graph.md) tramite il loro indirizzo email.

## Cosa può fare

Niente in Fireflies. Può solo leggere e non modifica, condivide o elimina mai una riunione.

## Cosa richiede

La tua chiave API di Fireflies. Legge le riunioni che puoi vedere in Fireflies, ma importa solo quelle a cui hai partecipato. Il piano gratuito di Fireflies consente 500 richieste API al giorno, sufficienti: The Machine controlla ogni 15 minuti e legge ogni riunione una sola volta.

## Collegalo

1. In Fireflies: **Integrazioni**, **Fireflies API**. Copia la tua chiave API.
2. Nella dashboard: **Connessioni**, **Riunioni**, Fireflies. Oppure, nella pagina di configurazione di una Machine ospitata su app.themachine.computer/setup: **Altre fonti**, Fireflies. Sul tuo computer, anche `assistant connect fireflies` te la chiede.
3. Incolla la chiave, scegli **Lavoro** o **Personale** e premi **Collega**.

La chiave viene verificata subito e la connessione prende il nome del tuo indirizzo email Fireflies. Se in seguito Fireflies non accetta più la chiave, in **Connessioni** ti verrà chiesto di inserirne una nuova. Se Fireflies è occupato o non è disponibile per un po’, la connessione riprova automaticamente.

## Rimuovilo

- Nella dashboard: **Connessioni**, apri Fireflies, **Dettagli**, poi **Disconnetti**. I contenuti già importati restano.
- Su una Machine ospitata puoi anche premere **Rimuovi** accanto a Fireflies nella pagina di configurazione.
