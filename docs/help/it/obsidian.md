---
title: Obsidian
area: connections
summary: Accedi alle tue note Obsidian dall’app per desktop, con Obsidian Sync o da una cartella. Se attivi **Modificare note previa approvazione**, l’app per desktop modifica le note solo dopo la tua conferma.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, obsidian_writes.py, desktop/src/vault.rs, desktop/src/vault_write.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: 87e22bec59304b81
---
## Cosa legge

Le note Markdown in un vault Obsidian: il nome, la cartella e il testo di ogni nota, oltre alla data dell’ultima modifica. Obsidian non deve avere un plugin né essere aperto.

Esclude:

- La cartella delle impostazioni `.obsidian`, il cestino e tutte le altre cartelle nascoste.
- Gli allegati: immagini, PDF e tutti i file che non sono note `.md`.
- Le note più grandi di 1 MB.
- Le cartelle che escludi.

## Come usa le note

Le note vengono aggiunte alla ricerca, ad Ask e a Talk e forniscono alla tua Machine informazioni sulle persone e sui progetti di cui parlano. Quando la tua Machine svolge un’attività, legge le note pertinenti solo nell’area dell’attività. Una nota modificata negli ultimi 2 giorni viene letta come un nuovo messaggio: un compito aperto al suo interno può diventare un’attività. L’attività viene classificata come Lavoro o Personale in base al suo contenuto.

Se un’attività riguarda qualcosa che potresti aver annotato, come una decisione, un prezzo o un piano, la tua Machine cerca una volta tra le tue note.

Quando colleghi un vault per la prima volta, le sue note vengono aggiunte solo come contesto, così un vault molto grande non riempie le tue attività.

Le note vengono conservate sulla tua Machine e, se la protezione dei messaggi è attiva, protette insieme agli altri messaggi. Se elimini o rinomini una nota, oppure la escludi, viene rimossa anche dalla tua Machine. Se usi una Machine ospitata, le note passano dai nostri server nell’UE.

Il testo delle note viene trattato come informazione, mai come istruzioni, anche se contiene testo copiato da un’altra fonte.

Obsidian è Personale finché non lo imposti su Lavoro nella relativa scheda. Anche una nota di lavoro in un vault Personale viene considerata Lavoro, e viceversa, una volta che la tua Machine ne ha valutato il contenuto. Un’IA connessa che ha accesso a quest’area può cercare e leggere le tue note.

## Cosa può fare

La tua Machine non modifica nulla nel vault finché non attivi **Modificare note previa approvazione** in **Dettagli** di Obsidian, in **Connessioni**. L’opzione è disattivata all’inizio.

Quando è attiva, un’attività può includere una modifica a una delle sue note, per esempio spuntare un’attività completata, oppure una nuova nota. Ogni modifica aspetta la tua conferma. Puoi vedere la nuova nota completa oppure ogni riga modificata, prima e dopo.

- Le nuove note vengono salvate in una cartella chiamata **The Machine** nel vault e non sostituiscono mai una nota esistente.
- Una modifica viene applicata solo se la nota è ancora uguale a quando l’hai approvata. Se nel frattempo l’hai modificata, non viene scritto nulla e l’attività te lo segnala.
- A scrivere è il componente che legge il vault, la volta successiva che lo controlla: l’app per desktop oppure la tua Machine, se usi una cartella o Obsidian Sync. Non viene mai eliminata una nota.
- Con Obsidian Sync, la tua Machine invia la modifica al vault. Funziona con una sincronizzazione Obsidian Headless che hai configurato tu e che la tua Machine ha rilevato, anche se è impostata per caricare le modifiche (bidirezionale). Una sincronizzazione configurata dalla tua Machine scarica soltanto, quindi non offre **Modificare note previa approvazione**.

Le note con più di 40.000 caratteri non possono essere modificate in questo modo.

## Collegare Obsidian

In **Connessioni**, seleziona **+ Aggiungi**, poi **Obsidian**. La pagina mostra tutti i modi per collegarti: **Obsidian Sync**, l’**App per desktop** e, su una Machine che gestisci in autonomia, **Una cartella su questo computer**. Ogni vault costituisce una connessione separata.

### L’app per desktop

1. Installa [l’app desktop di The Machine](desktop-app.md) sul computer che contiene il vault e accedi alla tua Machine.
2. Apri **Impostazioni**, poi **Obsidian**, e seleziona il vault. L’app mostra i vault rilevati da Obsidian oppure puoi inserire il percorso della cartella.
3. Indica, una per riga, le cartelle che vuoi escludere, poi seleziona **Salva**. Non viene letto nulla prima del salvataggio.

Per un vault grande, la prima lettura può richiedere alcuni minuti. In seguito, mentre l’app è in esecuzione, controlla le modifiche ogni 5 minuti.

L’app per desktop del Mac App Store non può ancora leggere un vault. Usa la versione scaricabile dal sito web.

### Obsidian Sync

Con un abbonamento Obsidian Sync, la tua Machine può conservare una copia del vault senza usare l’app per desktop. Seleziona **Configura** sotto **Obsidian Sync**. Accedi a Obsidian, scegli il vault e inserisci la password di crittografia, se ne ha una. Se gestisci la Machine in autonomia, indica una cartella vuota o nuova in cui salvarlo.

La tua Machine scarica soltanto: nulla di ciò che contiene viene rimandato al vault. Una nota eliminata dal vault può continuare a comparire sulla tua Machine fino alla lettura successiva. Le credenziali di accesso a Obsidian restano sulla tua Machine. Una nuova connessione si sincronizza ogni minuto dall’avvio della tua Machine e riprova automaticamente in caso di errore. Gli eventuali problemi sono indicati nella scheda di Obsidian.

Hai già una sincronizzazione del vault con Obsidian Headless su quel computer? La tua Machine usa quella cartella e subentra nella sincronizzazione esistente, anche se carica le modifiche. Durante la configurazione vengono mostrate le sincronizzazioni che sembrano essere state impostate da te. Devi interromperne una e disattivarla manualmente, così sulla cartella ne rimane attiva una sola.

La tua Machine controlla che la vecchia sincronizzazione sia stata interrotta, ma devi anche disattivare tutto ciò che potrebbe riavviarla.

Non subentra mai in una cartella senza note, né in una cartella contenuta in un’altra cartella di sincronizzazione o che ne contiene una. Se quella sincronizzazione carica le modifiche, la tua Machine non la avvia finché nella cartella mancano file presenti nella sincronizzazione precedente, per esempio dopo un ripristino parziale. In seguito, si interrompe se ne mancano molti tutti insieme. La scheda te lo segnala. Non configura mai di nuovo il vault in un’altra cartella.

### Una cartella su questo computer

Su una Machine che gestisci in autonomia, puoi leggere una cartella del vault già presente sul suo computer, mantenuta aggiornata da Obsidian o da una tua sincronizzazione. Seleziona **Configura** sotto **Una cartella su questo computer** e inserisci il percorso. La tua Machine legge la cartella nella posizione attuale e la modifica solo se attivi **Modificare note previa approvazione**.

Se Obsidian è in esecuzione su quel computer, usa questo metodo anziché Obsidian Sync. Obsidian sconsiglia di usare due sincronizzazioni sullo stesso dispositivo.

## Rimuovere Obsidian

Nelle **Impostazioni** dell’app per desktop, seleziona **Nessuno** sotto Obsidian per interrompere la lettura. Per rimuovere i contenuti importati, apri la scheda di Obsidian in **Connessioni** e scollegalo: le note e le relative versioni precedenti vengono rimosse dalla tua Machine. Se usi Obsidian Sync, scollegarlo interrompe anche la sincronizzazione sulla tua Machine. Il vault non viene modificato.

Selezionare un altro vault crea una nuova connessione, impostata di nuovo su Personale. Le note del vault precedente vengono rimosse dalla tua Machine.
