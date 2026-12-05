---
title: Obsidian
area: connections
summary: Le tue note di Obsidian tramite l’app desktop, Obsidian Sync o una cartella. Con **Modificare note previa approvazione** attiva, l’app desktop scrive le note solo dopo la tua conferma.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, obsidian_writes.py, desktop/src/vault.rs, desktop/src/vault_write.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: c14d45d853df0b2e
---
## Cosa legge

Le note Markdown di un vault Obsidian: il nome, la cartella e il testo di ogni nota, e quando è stata modificata l’ultima volta. Obsidian non ha bisogno di plugin e non deve essere aperto.

Esclude:

- La cartella delle impostazioni `.obsidian`, il cestino e tutte le altre cartelle nascoste.
- Gli allegati: immagini, PDF e tutti i file che non sono note `.md`.
- Le note più grandi di 1 MB.
- Le cartelle che escludi.

## Cosa ne fa

Le note vengono aggiunte alla ricerca, a Chiedi e a Parla e forniscono contesto alla tua Machine sulle persone e i progetti che vi compaiono. Quando la tua Machine lavora a un’attività, legge le note pertinenti e può cercarne altre, ma solo nell’area dell’attività. Una nota modificata negli ultimi 2 giorni viene letta come un nuovo messaggio: un’attività aperta al suo interno può diventare un’attività da svolgere. Se è di lavoro o personale dipende dall’argomento.

Quando colleghi un vault per la prima volta, le sue note vengono aggiunte solo come contesto, così un vault grande non riempie le tue attività da svolgere.

Le note vengono conservate sulla tua Machine, protette come gli altri messaggi quando la protezione dei messaggi è attiva. Se elimini, rinomini o escludi una nota, viene rimossa anche dalla tua Machine. Se usi una Machine ospitata, le note passano dai nostri server nell’UE.

Il testo di una nota viene trattato come informazione, mai come istruzione, anche se contiene testo copiato da un’altra parte.

Obsidian è Personale finché non lo imposti su Lavoro nella relativa scheda. Una nota di lavoro in un vault Personale è comunque considerata di lavoro, e viceversa, quando la tua Machine ne ha stabilito l’argomento. Un’IA collegata con accesso a quell’area può cercare e leggere le tue note.

## Cosa può fare

Non modifica nulla nel vault finché non attivi **Modificare note previa approvazione** in **Dettagli** di Obsidian, in **Connessioni**. Inizialmente è disattivata.

Quando è attiva, un’attività da svolgere può includere una modifica a una delle sue note, per esempio spuntare un’attività, oppure una nuova nota. Ogni modifica resta in attesa della tua conferma. Puoi vedere la nuova nota per intero oppure ogni riga modificata, prima e dopo.

- Le nuove note vengono salvate in una cartella chiamata **The Machine** nel tuo vault, senza mai sovrascrivere quelle esistenti.
- Una modifica viene applicata solo se la nota è ancora come quando l’hai approvata. Se nel frattempo l’hai modificata, non viene scritto nulla e l’attività da svolgere te lo segnala.
- La scrive l’app che legge il vault, la prossima volta che lo controlla: l’app desktop oppure la tua Machine, se usi una cartella o Obsidian Sync. Non elimina mai una nota.
- Con Obsidian Sync, la tua Machine invia la modifica al vault. Funziona con una sincronizzazione Obsidian Headless che hai configurato tu e che la tua Machine ha rilevato, se è impostata anche per caricare le modifiche (bidirezionale). Una sincronizzazione configurata dalla tua Machine scarica soltanto, quindi non include **Modificare note previa approvazione**.

Le note con più di 40.000 caratteri non possono essere modificate in questo modo.

## Collegalo

In **Connessioni**, seleziona **+ Aggiungi**, poi **Obsidian**. La pagina mostra tutte le opzioni: **Obsidian Sync**, l’**App per desktop** e, su una Machine che gestisci tu, **Una cartella su questo computer**. Ogni vault ha una connessione separata.

### L’app desktop

1. Installa [l’app desktop di The Machine](desktop-app.md) sul computer che contiene il vault e accedi alla tua Machine.
2. Apri **Impostazioni**, poi **Obsidian**, e seleziona il vault. L’app mostra i vault rilevati da Obsidian oppure puoi inserire il percorso della cartella.
3. Indica le cartelle da escludere, una per riga, poi seleziona **Salva**. La lettura inizia solo dopo il salvataggio.

La prima lettura può richiedere alcuni minuti per un vault grande. In seguito, l’app controlla se ci sono modifiche ogni 5 minuti mentre è in esecuzione.

L’app desktop del Mac App Store non può ancora leggere un vault. Usa quella scaricata dal sito web.

### Obsidian Sync

Con un abbonamento a Obsidian Sync, la tua Machine può mantenere una propria copia del vault, senza l’app desktop. Seleziona **Configura** sotto **Obsidian Sync**. Accedi a Obsidian, seleziona il vault e inserisci la password di crittografia, se ne ha una. Su una Machine che gestisci tu, indica una cartella vuota o nuova.

La tua Machine scarica soltanto i dati: non invia nulla al vault. Una nota eliminata dal vault potrebbe continuare a comparire sulla tua Machine fino alla lettura successiva. Le credenziali di accesso a Obsidian restano sulla tua Machine. Una nuova connessione sincronizza ogni minuto, a partire dall’avvio della tua Machine, e riprova automaticamente in caso di errore. I dettagli dell’errore sono visibili nella scheda di Obsidian.

Stai già sincronizzando un vault con Obsidian Headless su quel computer? La tua Machine completa la configurazione in quella cartella e subentra alla sincronizzazione esistente, anche se carica le modifiche. Durante la configurazione, ti mostra quale sincronizzazione considera tua. Dovrai interromperla e disattivarla tu, così sulla cartella resterà attiva una sola sincronizzazione.

La tua Machine controlla che la vecchia sincronizzazione sia stata interrotta, ma devi anche disattivare tutto ciò che potrebbe riavviarla.

Non subentra mai in una cartella senza note, né in una cartella contenuta in quella di un’altra sincronizzazione o che ne contiene una. Se la sincronizzazione carica le modifiche, la tua Machine non la avvia finché nella cartella mancano file presenti nella vecchia sincronizzazione, per esempio dopo un ripristino parziale. In seguito, si interrompe se ne mancano molti tutti insieme. La scheda te lo segnala. Non configura mai di nuovo quel vault in un’altra cartella.

### Una cartella su questo computer

Su una Machine che gestisci tu, può leggere una cartella del vault già presente sul computer, aggiornata da Obsidian o dalla tua sincronizzazione. Seleziona **Configura** sotto **Una cartella su questo computer** e inserisci il percorso. La tua Machine legge la cartella dov’è e la modifica solo se **Modificare note previa approvazione** è attiva.

Se Obsidian è in esecuzione su quel computer, usa questa opzione, non Obsidian Sync. Obsidian sconsiglia di usare due sincronizzazioni sullo stesso dispositivo.

## Rimuovilo

Nelle **Impostazioni** dell’app desktop, seleziona **Nessuno** sotto Obsidian per interrompere la lettura. Per rimuovere ciò che è stato importato, apri la scheda di Obsidian in **Connessioni** e scollegala: le sue note e le versioni precedenti vengono rimosse dalla tua Machine. Con Obsidian Sync, scollegare interrompe anche la sincronizzazione sulla tua Machine. Il vault resta invariato.

Selezionare un altro vault avvia una nuova connessione, di nuovo Personale. Le note del vault precedente vengono rimosse dalla tua Machine.
