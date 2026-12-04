---
title: Obsidian
area: connections
summary: Le tue note di Obsidian, lette dal vault dall’app desktop di The Machine. Solo lettura.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/app/obsidian.py, desktop/src/vault.rs
keywords: obsidian, vault, notes, markdown, desktop app
translated: fc7199f792987282
---
## Cosa legge

Le note Markdown di un vault di Obsidian sul tuo computer: il nome di ogni nota, la cartella, il testo e la data dell’ultima modifica. L’app desktop di The Machine le legge direttamente, quindi non serve che Obsidian abbia un plug-in o sia aperto.

Esclude:

- La cartella delle impostazioni `.obsidian`, il cestino e tutte le altre cartelle nascoste.
- Gli allegati: immagini, PDF e tutti i file che non sono note `.md`.
- Le note più grandi di 1 MB.
- Le cartelle che escludi nelle **Impostazioni** dell’app desktop.

## Cosa ne fa

Le note sono disponibili nella ricerca, in Chiedi e in Parla, e forniscono alla tua Machine contesto sulle persone e sui progetti che contengono. Quando la tua Machine lavora a un’attività, legge le note pertinenti e può cercarne altre, ma solo nell’area dell’attività. Una nota che hai modificato negli ultimi 2 giorni viene letta come un nuovo messaggio: un compito ancora aperto al suo interno può diventare un’attività. La tua Machine stabilisce se l’attività è di Lavoro o Personale in base all’argomento.

Quando colleghi un vault per la prima volta, le sue note vengono aggiunte solo come contesto, così un vault di grandi dimensioni non riempie le tue attività.

Le note sono conservate sulla tua Machine e, se la protezione dei messaggi è attiva, vengono cifrate insieme agli altri messaggi. Se elimini o rinomini una nota, o escludi la cartella che la contiene, la nota viene rimossa anche dalla tua Machine. Su una Machine ospitata, le note transitano dai nostri server nell’UE.

Il testo di una nota viene trattato come informazione, mai come istruzione, anche se contiene testo copiato da un’altra fonte.

Obsidian è impostato su Personale finché non lo imposti su Lavoro nella sua scheda. Una nota di lavoro in un vault Personale viene comunque considerata di Lavoro, e viceversa, una volta che la tua Machine ne ha stabilito l’argomento. Un’IA con accesso a quell’area può cercare e leggere le tue note.

## Cosa può fare

Non modifica nulla nel tuo vault. Si limita a leggerlo.

## Collegalo

1. Installa [l’app desktop di The Machine](desktop-app.md) sul computer che contiene il tuo vault e accedi alla tua Machine.
2. Apri le **Impostazioni**, poi **Obsidian**, e seleziona il tuo vault. L’elenco mostra i vault che Obsidian conosce, oppure puoi inserire il percorso della cartella.
3. Escludi le cartelle che vuoi tenere per te, una per riga, poi seleziona **Salva**. Prima di salvare non viene letto nulla.

La prima lettura può richiedere qualche minuto se il vault è grande. Dopodiché, mentre l’app è in esecuzione, controlla le modifiche ogni 5 minuti.

L’app desktop del Mac App Store non può ancora leggere un vault. Usa quella scaricata dal sito web.

## Rimuovilo

Seleziona **Nessuno** sotto Obsidian nelle **Impostazioni** dell’app desktop per interrompere la lettura. Per rimuovere i contenuti importati, apri la scheda di Obsidian in **Connessioni** e disconnettilo: le note e le versioni precedenti vengono rimosse dalla tua Machine.

Selezionando un altro vault, si avvia una nuova connessione, di nuovo impostata su Personale. Le note del vault precedente vengono rimosse dalla tua Machine.
