---
title: Obsidian
area: connections
summary: Le tue note di Obsidian, tramite l’app desktop, Obsidian Sync o una cartella. Con **Può fare cose** attivo, l’app desktop modifica le note solo dopo la tua conferma.
covers: connector:obsidian
code: machine/sources/obsidian.py, machine/sources/obsidian_local.py, machine/app/obsidian.py, obsidian_writes.py, desktop/src/vault.rs, desktop/src/vault_write.rs
keywords: obsidian, vault, notes, markdown, desktop app, obsidian sync, headless
translated: dadb696468da9335
---
## Cosa legge

Le note Markdown di un vault Obsidian: il nome, la cartella e il testo di ogni nota, oltre alla data dell’ultima modifica. Obsidian non ha bisogno di plugin e non deve essere aperto.

Esclude:

- La cartella delle impostazioni `.obsidian`, il cestino e tutte le altre cartelle nascoste.
- Gli allegati: immagini, PDF e tutti i file che non sono note `.md`.
- Le note che superano 1 MB.
- Le cartelle che escludi.

## Come le usa

Le note vengono aggiunte a Cerca, Chiedi e Conversa e forniscono contesto alla tua Machine sulle persone e sui progetti di cui parlano. Quando la tua Machine lavora a un’attività, legge le note pertinenti e può cercarne altre, ma solo nell’area dell’attività. Una nota modificata negli ultimi 2 giorni viene letta come un nuovo messaggio: un compito aperto al suo interno può diventare un’attività. L’attività viene classificata come Lavoro o Personale in base all’argomento.

Quando colleghi un vault per la prima volta, le sue note vengono aggiunte solo come contesto, così un vault molto grande non riempie l’elenco delle attività.

Le note vengono conservate sulla tua Machine e, se la protezione dei messaggi è attiva, protette come gli altri messaggi. Se elimini o rinomini una nota, o la escludi, viene rimossa anche dalla tua Machine. Su una Machine ospitata, le note passano dai nostri server nell’UE durante il trasferimento.

Il testo di una nota viene trattato come informazione, mai come istruzione, anche se contiene testo copiato da un’altra fonte.

Obsidian è Personale finché non lo imposti su Lavoro nella sua scheda. Una nota di lavoro in un vault Personale viene comunque considerata Lavoro, e viceversa, in base all’argomento che la tua Machine le attribuisce. Un’IA collegata che ha accesso a quell’area può cercare e leggere le tue note.

## Cosa può fare

Non modifica nulla nel vault finché non attivi **Può fare cose** in **Dettagli** di Obsidian, in **Connessioni**. L’opzione è disattivata per impostazione predefinita.

Quando è attiva, un’attività può includere una modifica a una delle sue note, per esempio spuntare un’attività completata, oppure una nuova nota. Ogni modifica attende la tua conferma. Puoi vedere l’intera nuova nota o, per ogni modifica, la riga prima e dopo.

- Le nuove note vengono aggiunte in una cartella chiamata **The Machine** nel vault, senza mai sovrascrivere note esistenti.
- Una modifica viene applicata solo se la nota è ancora uguale a quando l’hai approvata. Se nel frattempo l’hai modificata, non viene scritto nulla e l’attività te lo segnala.
- La modifica viene scritta da chi legge il vault, la volta successiva che lo controlla: l’app desktop oppure la tua Machine, se usi una cartella o Obsidian Sync. Le note non vengono mai eliminate.
- Con Obsidian Sync, la tua Machine invia la modifica al vault. Funziona con una sincronizzazione Obsidian Headless configurata da te e poi affidata alla tua Machine, se è impostata anche per caricare le modifiche (bidirezionale). Una sincronizzazione configurata dalla tua Machine scarica soltanto, quindi non può usare **Può fare cose**.

Una nota con più di 40.000 caratteri non può essere modificata in questo modo.

## Collegalo

In **Connessioni**, seleziona **+ Aggiungi**, poi **Obsidian**. La pagina mostra tutti i modi per collegarlo: **Obsidian Sync**, l’**App per desktop** e, su una Machine che gestisci tu, **Una cartella su questo computer**. Ogni vault ha una connessione distinta.

### L’app desktop

1. Installa [l’app desktop di The Machine](desktop-app.md) sul computer dove si trova il vault e accedi alla tua Machine.
2. Apri **Impostazioni**, poi **Obsidian**, e scegli il vault. L’elenco mostra i vault riconosciuti da Obsidian, oppure puoi inserire il percorso della cartella.
3. Indica le cartelle da escludere, una per riga, poi seleziona **Salva**. La lettura inizia solo dopo il salvataggio.

La prima lettura può richiedere qualche minuto se il vault è grande. In seguito, l’app controlla le modifiche ogni 5 minuti mentre è in esecuzione.

L’app desktop dal Mac App Store non può ancora leggere un vault. Usa quella scaricata dal sito web.

### Obsidian Sync

Con un abbonamento a Obsidian Sync, la tua Machine può conservare una propria copia del vault senza usare l’app desktop. Seleziona **Configura** sotto **Obsidian Sync**. Accedi a Obsidian, scegli il vault e inserisci la password di cifratura, se presente. Su una Machine che gestisci tu, indica una cartella vuota o nuova.

La tua Machine scarica soltanto: non invia nulla al vault. Le credenziali di accesso a Obsidian restano sulla tua Machine. Le modifiche vengono controllate ogni 5 minuti.

### Una cartella su questo computer

Su una Machine che gestisci tu, puoi leggere una cartella del vault già presente sul suo computer, mantenuta aggiornata da Obsidian o da una tua sincronizzazione. Seleziona **Configura** sotto **Una cartella su questo computer** e inserisci il percorso. La Machine legge la cartella nella posizione indicata e la modifica solo se **Può fare cose** è attivo.

Se Obsidian è installato su quel computer, usa questo metodo invece di Obsidian Sync. Obsidian sconsiglia di usare due sistemi di sincronizzazione sullo stesso dispositivo.

## Rimuovilo

Nelle **Impostazioni** dell’app desktop, seleziona **Nessuno** sotto **Obsidian** per interrompere la lettura. Per rimuovere ciò che è stato importato, apri la scheda di Obsidian in **Connessioni** e scollega il vault: le sue note e le versioni precedenti vengono rimosse dalla tua Machine. Con Obsidian Sync, scollegarlo interrompe anche la sincronizzazione sulla tua Machine. Il vault rimane invariato.

Se scegli un altro vault, viene avviata una nuova connessione, di nuovo Personale. Le note del vault precedente vengono rimosse dalla tua Machine.
