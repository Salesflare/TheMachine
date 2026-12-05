---
title: Obsidian
area: connections
summary: Le tue note di Obsidian, lette dal vault dall’app desktop di The Machine, tramite Obsidian Sync o da una cartella sul computer della tua Machine. Solo lettura.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, desktop/src/vault.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: b81df815a7f7de61
---
## Cosa legge

Le note Markdown di un vault Obsidian: il nome, la cartella e il testo di ogni nota, oltre alla data dell’ultima modifica. Obsidian non deve avere plugin né essere aperto.

Esclude:

- La cartella delle impostazioni `.obsidian`, il cestino e tutte le altre cartelle nascoste.
- Gli allegati: immagini, PDF e tutti i file che non sono note `.md`.
- Le note più grandi di 1 MB.
- Le cartelle che escludi.

## Come le usa

Le note vengono aggiunte alla ricerca, a Chiedi e Parla, e forniscono contesto alla tua Machine sulle persone e sui progetti di cui parlano. Quando la tua Machine lavora a un’attività, legge le note pertinenti e può cercarne altre, solo nell’area dell’attività. Una nota modificata negli ultimi 2 giorni viene letta come un nuovo messaggio: un compito aperto al suo interno può diventare un’attività. La tua Machine stabilisce se l’attività riguarda il lavoro o la sfera personale in base al suo contenuto.

Quando colleghi un vault per la prima volta, le sue note vengono aggiunte solo come contesto, così un vault grande non riempie le tue attività.

Le note vengono conservate sulla tua Machine e, se la protezione dei messaggi è attiva, vengono sigillate insieme agli altri messaggi. Se elimini o rinomini una nota, o escludi la cartella che la contiene, viene rimossa anche dalla tua Machine. Se la tua Machine è ospitata, le note passano dai nostri server nell’UE.

Il testo di una nota viene trattato come informazione, mai come istruzioni, anche quando contiene testo copiato da altre fonti.

Obsidian è impostato su Personale finché non lo imposti su Lavoro nella relativa scheda. Una nota di lavoro in un vault personale viene comunque considerata di lavoro, e viceversa, in base a ciò che la tua Machine deduce dal contenuto. Un’IA collegata che ha accesso a quell’area può cercare e leggere le tue note.

## Cosa può fare

Non può modificare nulla nel tuo vault. Può solo leggerlo.

## Collega Obsidian

Puoi scegliere tra tre metodi. Ogni vault ha una connessione separata.

### L’app desktop

1. Installa [l’app desktop di The Machine](desktop-app.md) sul computer che contiene il vault e accedi alla tua Machine.
2. Apri **Impostazioni**, poi **Obsidian** e seleziona il vault. Vengono elencati i vault rilevati da Obsidian. Puoi anche inserire il percorso della cartella.
3. Indica le cartelle che vuoi escludere, una per riga, poi seleziona **Salva**. La lettura inizia solo dopo il salvataggio.

La prima lettura può richiedere qualche minuto per i vault più grandi. In seguito, mentre l’app è in esecuzione, controlla le modifiche ogni 5 minuti.

L’app desktop scaricata dal Mac App Store non può ancora leggere un vault. Usa quella scaricata dal sito web.

### Obsidian Sync

Con un abbonamento a Obsidian Sync, la tua Machine può conservare una copia del vault senza usare l’app desktop. In **Connessioni**, seleziona **+ Aggiungi**, **Obsidian**, poi **Altri metodi** e scegli **Obsidian Sync**. Accedi a Obsidian, seleziona il vault e inserisci la password di crittografia, se ne ha una. Se gestisci la Machine autonomamente, indica una cartella vuota o nuova in cui salvarlo.

La tua Machine scarica soltanto i dati: nulla di ciò che contiene viene inviato al vault. Le credenziali di accesso a Obsidian restano sulla tua Machine. La tua Machine controlla le modifiche ogni 5 minuti.

### Una cartella su questo computer

Se gestisci la Machine autonomamente, può leggere una cartella del vault già presente sul suo computer e aggiornata da Obsidian o dal tuo sistema di sincronizzazione. Seleziona **Una cartella su questo computer** e inserisci il percorso. La tua Machine legge la cartella senza modificarla.

Se Obsidian è installato su quel computer, usa questo metodo invece di Obsidian Sync. Obsidian sconsiglia di usare due sistemi di sincronizzazione sullo stesso dispositivo.

## Rimuovi Obsidian

Nell’app desktop, sotto Obsidian, seleziona **Nessuno** per interrompere la lettura. Per rimuovere i dati importati, apri la scheda di Obsidian in **Connessioni** e scollegalo. Le note e le versioni precedenti vengono rimosse dalla tua Machine. Se usi Obsidian Sync, scollegandolo interrompi anche la sincronizzazione con la tua Machine. Il vault non viene modificato.

Selezionando un altro vault, viene creata una nuova connessione, impostata di nuovo su Personale. Le note del vault precedente vengono rimosse dalla tua Machine.
