---
title: The Machine: Tasks
area: connections
summary: Un'estensione per browser che integra The Machine nelle tue attività su Todoist, Microsoft To Do e Google Tasks sul web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/popover.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 9e3f0b449d2eed4e
---
## Cosa fa

Su Todoist, Microsoft To Do e Google Tasks sul web, l'estensione mostra lo stato della tua Machine sulla riga dell'attività, accanto alla data, e nei dettagli dell'attività aperta:

- Uno stato come **Bozza pronta**, **Serve la tua risposta** o **In attesa di una loro risposta**. Selezionalo per vedere la bozza, il risultato o la domanda senza uscire dall'elenco.
- **Affida a The Machine** su una tua attività che non è ancora stata importata come attività. La tua Machine la prende in carico e la prepara, come fa con un'attività in scadenza.

Leggi la bozza, scorrendo fino in fondo se serve, per attivare **Invia**. Se disponibile, usa **Fallo** per avviare il lavoro. **Modifica** apre l'attività sulla tua Machine, dove puoi rispondere alle domande, modificare le bozze e rivedere i passaggi per cui serve più spazio.

Usa **Posticipa** per scegliere quando riprenderla, oppure **Non serve** per scartarla. Puoi annullare con **Annulla**. Premi Escape o fai clic all'esterno per chiudere il popup.

Quando è collegata, l'estensione sostituisce la riga **Apri in The Machine** nelle note dell'attività con lo stato. Anche senza l'estensione, il link continua ad aprire l'attività. Le copie meno recenti vengono rimosse durante la sincronizzazione. Le tue note restano invariate.

Funziona con le app per le attività che hai collegato: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) o [Google Tasks](google-tasks.md). Le attività che la tua Machine non ha ancora importato non mostrano pulsanti. Riprova qualche minuto dopo averle aggiunte.

## Quali dati legge

L'estensione invia solo gli ID delle attività alla tua Machine. Riconosce il link e il vecchio contrassegno nelle note mostrate sulla pagina per nasconderli localmente. Non invia le note né i titoli delle attività di quei siti e conserva solo il collegamento alla tua Machine.

È un'estensione separata da [Cronologia di navigazione](browser.md) e non richiede l'accesso alla cronologia.

## Collegala

1. Aggiungi [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd) dal Chrome Web Store. Anche Edge, Brave e Arc la installano da lì. Si apre la pagina delle impostazioni.
2. Accedi alla tua Machine con lo stesso browser.
3. Inserisci l'indirizzo della tua Machine e premi **Collega**.

Una Machine sul tuo computer richiede un indirizzo `https`. Quando ti colleghi, l'estensione chiede l'accesso a quell'indirizzo.

Per interrompere il collegamento, premi **Disconnetti** nella pagina delle impostazioni dell'estensione oppure rimuovila.

L'hai installata manualmente da un file zip prima che fosse disponibile nello store? Rimuovi quella copia e installa quella dello store: solo quest'ultima si aggiorna automaticamente.
