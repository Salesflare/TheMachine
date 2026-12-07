---
title: The Machine: Tasks
area: connections
summary: Un’estensione per browser che porta The Machine nelle attività di Todoist, Microsoft To Do e Google Tasks sul web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: 73d63f0fbdb08c83
---
## Cosa fa

Su Todoist, Microsoft To Do e Google Tasks sul web, aggiunge un piccolo pulsante alle tue attività:

- **The Machine** su un’attività che è già un’attività sulla tua Machine. Apre quell’attività con la bozza, ciò che ha trovato e **Fallo**.
- **Affida a The Machine** sulle attività che hai creato tu e che non sono ancora attività sulla tua Machine. La tua Machine le acquisisce come attività e le prepara, come un’attività in scadenza.

Non viene inviato né fatto nulla automaticamente. Approvi ancora ogni passaggio sulla tua Machine.

Anche l’attività che hai aperto ha un pulsante in basso a destra. In Microsoft To Do c’è solo quel pulsante.

Funziona con le app per le attività che hai collegato: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) o Google Tasks. Le attività che la tua Machine non ha ancora acquisito non hanno un pulsante. Riprova qualche minuto dopo averle aggiunte.

## Cosa legge

Solo gli ID delle attività presenti in quelle pagine e l’indirizzo dell’attività che hai aperto. Non legge mai il titolo di un’attività, le sue note o altro contenuto della pagina. Invia gli ID solo alla tua Machine e memorizza solo a quale Machine è collegata.

È un’estensione separata da [Cronologia del browser](browser.md) e non chiede accesso alla cronologia.

## Collegala

1. Aggiungi [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd) dal Chrome Web Store. Anche Edge, Brave e Arc la installano da lì. Si apre la pagina delle impostazioni.
2. Accedi alla tua Machine dallo stesso browser.
3. Inserisci l’indirizzo della tua Machine e premi **Collega**.

Se la tua Machine è sul tuo computer, ha bisogno di un indirizzo `https`. Quando la colleghi, l’estensione chiede il permesso di accedere a quell’indirizzo.

Per interrompere, premi **Disconnetti** nella pagina delle impostazioni dell’estensione oppure rimuovi l’estensione.

L’avevi installata manualmente da un file ZIP prima che fosse disponibile nello store? Rimuovi quella copia e installa quella dello store: solo la versione dello store si aggiorna automaticamente.
