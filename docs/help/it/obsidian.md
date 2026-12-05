---
title: Obsidian
area: connections
summary: Le tue note Obsidian, tramite l’app desktop, Obsidian Sync o una cartella. Con **Può fare cose** attivo, l’app desktop scrive le note dopo la tua conferma.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, obsidian_writes.py, desktop/src/vault.rs, desktop/src/vault_write.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: 64dffe21e164027b
---
## Cosa legge

Le note Markdown di un vault Obsidian: il nome, la cartella e il testo di ogni nota, e quando è stata modificata l’ultima volta. Obsidian non ha bisogno di plugin e non deve essere aperto.

Esclude:

- La cartella delle impostazioni `.obsidian`, il cestino e tutte le altre cartelle nascoste.
- Gli allegati: immagini, PDF e tutti i file che non sono note `.md`.
- Le note più grandi di 1 MB.
- Le cartelle che escludi.

## Cosa ne fa

Le note vengono incluse nella ricerca, in Chiedi e in Parla, e danno alla tua Machine informazioni sulle persone e sui progetti di cui parlano. Quando la tua Machine lavora a un’attività, legge le note pertinenti e può cercarne altre, ma solo nell’area dell’attività. Una nota che hai modificato negli ultimi 2 giorni viene letta come un nuovo messaggio: un compito ancora aperto al suo interno può diventare un’attività. La tua Machine decide se l’attività è di Lavoro o Personale in base all’argomento.

Quando colleghi un vault per la prima volta, le sue note vengono aggiunte solo come contesto, così un vault grande non riempie le tue attività.

Le note vengono conservate sulla tua Machine e, quando la protezione dei messaggi è attiva, vengono sigillate insieme agli altri messaggi. Se elimini o rinomini una nota, o la escludi, viene rimossa anche dalla tua Machine. Se usi una Machine ospitata, le note passano dai nostri server nell’UE.

Il testo di una nota viene trattato come informazione, mai come istruzione, anche se contiene testo copiato da altrove.

Obsidian è Personale finché non lo imposti come Lavoro nella sua scheda. Anche una nota di lavoro in un vault Personale viene considerata di Lavoro, e viceversa, in base a ciò che la tua Machine ritiene sia il suo argomento. Un’IA collegata che ha accesso a quell’area può cercare e leggere le tue note.

## Cosa può fare

Non può fare nulla nel tuo vault finché non attivi **Può fare cose** in **Dettagli** di Obsidian, in **Connessioni**. All’inizio è disattivato.

Quando è attivo, un’attività può includere una modifica a una delle sue note, per esempio spuntare un compito, oppure una nuova nota. Ogni modifica aspetta la tua conferma. Puoi vedere tutta la nuova nota o, per ogni riga modificata, la versione precedente e quella nuova.

- Le nuove note vengono inserite in una cartella chiamata **The Machine** nel tuo vault, senza mai sovrascrivere le note esistenti.
- Una modifica viene applicata solo se la nota è ancora com’era quando l’hai approvata. Se nel frattempo l’hai modificata, non viene scritto nulla e l’attività te lo segnala.
- A scrivere è ciò che legge il vault, alla verifica successiva: l’app desktop oppure la tua Machine, se usi una cartella o Obsidian Sync. Non elimina mai una nota.
- Con Obsidian Sync, la tua Machine invia la modifica al vault. Funziona con una sincronizzazione Obsidian Headless che hai configurato tu e che la tua Machine ha preso in carico, impostata anche per caricare le modifiche (bidirezionale). Una sincronizzazione configurata dalla tua Machine scarica soltanto, quindi non ha **Può fare cose**.

Una nota con più di 40.000 caratteri non può essere modificata in questo modo.

## Collegarlo

Ci sono tre modi per collegare Obsidian. Ogni vault è una connessione separata.

### L’app desktop

1. Installa [l’app desktop di The Machine](desktop-app.md) sul computer con il vault e accedi alla tua Machine.
2. Apri **Impostazioni**, poi **Obsidian**, e scegli il vault. Nell’elenco trovi i vault riconosciuti da Obsidian, oppure puoi inserire il percorso della cartella.
3. Escludi le cartelle che vuoi tenere private, una per riga, poi seleziona **Salva**. Non viene letto nulla prima di salvare.

La prima lettura può richiedere qualche minuto se il vault è grande. In seguito, l’app cerca le modifiche ogni 5 minuti mentre è in esecuzione.

L’app desktop del Mac App Store non può ancora leggere un vault. Usa quella scaricata dal sito web.

### Obsidian Sync

Con un abbonamento a Obsidian Sync, la tua Machine può mantenere una copia del vault senza usare l’app desktop. In **Connessioni**, seleziona **+ Aggiungi**, **Obsidian**, poi **Altri metodi** e scegli **Obsidian Sync**. Accedi a Obsidian, scegli il vault e inserisci la password di crittografia, se ne ha una. Se usi una Machine gestita da te, indica una cartella vuota o nuova.

La tua Machine scarica soltanto: nulla di ciò che contiene viene inviato al vault. Le credenziali di accesso a Obsidian restano sulla tua Machine. Cerca le modifiche ogni 5 minuti.

### Una cartella su questo computer

Se gestisci la Machine in autonomia, può leggere una cartella del vault già presente sul suo computer, mantenuta aggiornata da Obsidian o da un sistema di sincronizzazione che hai configurato tu. Scegli **Una cartella su questo computer** e inserisci il percorso. La Machine legge la cartella senza modificarla.

Se Obsidian è installato su quel computer, usa questo metodo, non Obsidian Sync. Obsidian sconsiglia di usare due sistemi di sincronizzazione sullo stesso dispositivo.

## Rimuoverlo

Nell’app desktop, in **Impostazioni**, scegli **Nessuno** sotto Obsidian per interrompere la lettura. Per rimuovere i dati importati, apri la scheda Obsidian in **Connessioni** e scollegalo: le note e le loro versioni precedenti vengono rimosse dalla tua Machine. Con Obsidian Sync, scollegarlo interrompe anche la sincronizzazione con la tua Machine. Il vault rimane invariato.

Se scegli un altro vault, viene avviata una nuova connessione, impostata come Personale. Le note del vault precedente vengono rimosse dalla tua Machine.
