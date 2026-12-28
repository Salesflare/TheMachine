---
title: The Machine: Tasks
area: connections
summary: Un’estensione per browser che porta The Machine nelle attività di Todoist, Microsoft To Do e Google Tasks sul web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/popover.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, machine/todos/task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 5675de61e08da0d6
---
## Cosa fa

In Todoist, Microsoft To Do e Google Tasks sul web, l’estensione mostra lo stato della tua Machine nella riga dell’attività, accanto alla data, e nei dettagli dell’attività aperta:

- Uno stato come **Bozza pronta**, **Aspetta la tua risposta** o **In attesa di una loro risposta**. Selezionalo per vedere la bozza, il risultato o la domanda senza uscire dall’elenco.
- **Affida a The Machine** su una delle tue attività che non è ancora un’attività da fare. La tua Machine la acquisisce come attività da fare e la prepara, proprio come un’attività con una scadenza.

Leggi la bozza, scorrendo fino alla fine se serve, per attivare **Invia**. Se disponibile, usa **Fallo** per avviare il lavoro. **Modifica** apre l’attività da fare sulla tua Machine, dove puoi rispondere alle domande, modificare le bozze e rivedere i passaggi che richiedono una schermata più grande.

Usa **Posticipa** per scegliere quando riprenderla, oppure **Non serve** per ignorarla. Puoi annullare con **Annulla**. Premi Escape o fai clic fuori dalla finestra per chiuderla.

Quando è connessa, l’estensione sostituisce la riga **Open in The Machine** nelle note dell’attività con lo stato. Anche senza l’estensione, il link continua ad aprire l’attività da fare. Le copie precedenti vengono ripulite durante la sincronizzazione. Le tue note restano.

Funziona con le app per le attività che hai collegato: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) o [Google Tasks](google-tasks.md). Se la tua Machine non ha ancora acquisito un’attività, non vedrai alcun pulsante. Riprova qualche minuto dopo averla aggiunta.

## Quali dati legge

L’estensione invia solo gli ID delle attività alla tua Machine. Riconosce il link e il vecchio contrassegno nelle note visualizzate sulla pagina, per nasconderli localmente. Non invia le note né i titoli delle attività da questi siti e conserva solo il collegamento alla tua Machine.

È un’estensione separata da [Cronologia del browser](browser.md) e non richiede accesso alla cronologia.

## Collegala

1. Aggiungi [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd) dal Chrome Web Store. Anche Edge, Brave e Arc la installano da lì. Si apre la pagina delle impostazioni.
2. Accedi alla tua Machine nello stesso browser.
3. Inserisci l’indirizzo della tua Machine e premi **Collega**.

Una Machine sul tuo computer richiede un indirizzo `https`. Quando ti colleghi, l’estensione chiede l’autorizzazione ad accedere a quell’indirizzo.

Per interrompere la connessione, premi **Disconnetti** nella pagina delle impostazioni dell’estensione oppure rimuovila.

L’avevi installata manualmente da un file zip prima che fosse disponibile nello store? Rimuovi quella copia e installa quella dello store: solo quella dello store si aggiorna automaticamente.
