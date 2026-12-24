---
title: Fireflies
area: connections
summary: Riassunti e trascrizioni delle riunioni registrate da Fireflies. È in sola lettura.
covers: connector:fireflies
code: connectors/fireflies.py, machine/meetings/meeting_notes.py, onboarding.py
site: Connect, More sources, Remove
translated: 61f94ffe984c5aa2
---
## Cosa legge

I riassunti e le trascrizioni delle riunioni a cui hai partecipato e che Fireflies ha registrato: gli ultimi 7 giorni al momento della connessione, poi le nuove riunioni man mano che arrivano. Una riunione che Fireflies sta ancora riassumendo viene importata quando ha finito.

Ogni riunione viene aggiunta a quella corrispondente nel Calendario: prima a quella indicata da Fireflies, altrimenti a quella con lo stesso link Zoom o Google Meet, oppure a quella allo stesso orario. La panoramica di Fireflies, le attività da svolgere e le parole chiave vengono aggiunte in Note, la trascrizione con i nomi di chi parla in Trascrizione, contrassegnate con **Da Fireflies**. Quello che hai aggiunto tu resta invariato.

Dopo la riunione, The Machine cerca ciò che è stato promesso, deciso o è ancora in sospeso, per esempio «Invierò la presentazione», e crea attività solo per i prossimi passi chiari. Le persone presenti alla riunione vengono collegate al tuo [Graph](graph.md) tramite il loro indirizzo email.

## Cosa può fare

Non può fare nulla in Fireflies. Legge soltanto e non modifica, condivide o elimina mai una riunione.

## Di cosa ha bisogno

La tua chiave API di Fireflies. Legge le riunioni che puoi vedere in Fireflies, ma importa solo quelle a cui hai partecipato. Il piano gratuito di Fireflies consente 500 richieste API al giorno, sufficienti: The Machine controlla ogni 15 minuti e legge ogni riunione una sola volta.

## Connettilo

1. In Fireflies: **Integrazioni**, **API Fireflies**. Copia la tua chiave API.
2. Nella dashboard: **Connessioni**, **Riunioni**, Fireflies. Oppure, nella pagina di configurazione di una Machine ospitata su app.themachine.computer/setup: **Altre fonti**, Fireflies. Sul tuo computer, te la chiede anche `assistant connect fireflies`.
3. Incolla la chiave, scegli **Lavoro** o **Personale** e premi **Collega**.

La chiave viene verificata subito e la connessione prende il nome del tuo indirizzo Fireflies. Se in seguito Fireflies non accetta più la chiave, Fireflies in **Connessioni** ti chiede di inserirne una nuova. Se Fireflies è occupato o non è disponibile per un po’, il sistema riprova automaticamente.

## Rimuovila

- Nella dashboard: **Connessioni**, apri Fireflies, **Dettagli**, poi **Disconnetti**. I contenuti già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Fireflies nella pagina di configurazione.
