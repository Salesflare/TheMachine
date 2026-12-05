---
title: The Machine: Tasks
area: connections
summary: Un’estensione del browser che porta The Machine nelle tue attività su Todoist, Microsoft To Do e Google Tasks sul web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: c1d81dfe47bea020
---
## Cosa fa

Su Todoist, Microsoft To Do e Google Tasks sul web, aggiunge un piccolo pulsante alle tue attività:

- **The Machine** su un’attività presente nella tua Machine. Apre l’attività, con la relativa bozza, ciò che ha trovato e **Fallo**.
- **Affida a The Machine** su una delle tue attività che non è ancora un’attività della tua Machine. La tua Machine la aggiunge come attività e la prepara, come quando arriva la scadenza di un’attività.

Non viene inviato né eseguito nulla automaticamente. Approvi comunque ogni passaggio nella tua Machine.

In Microsoft To Do, il pulsante compare per l’attività che hai aperto.

Funziona con le app per le attività che hai collegato: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) o Google Tasks. Le attività che la tua Machine non ha ancora importato non hanno un pulsante. Riprova qualche minuto dopo averle aggiunte.

## Cosa legge

Solo gli ID delle attività presenti su quelle pagine e l’indirizzo dell’attività che hai aperto. Non legge mai il titolo o le note di un’attività, né altro contenuto della pagina. Invia gli ID solo alla tua Machine e conserva solo l’informazione sulla Machine a cui è collegata.

È un’estensione separata da [Cronologia di navigazione](browser.md) e non richiede accesso alla cronologia.

## Collegala

1. Installa The Machine: Tasks in Chrome o Edge. Si apre la pagina delle impostazioni.
2. Accedi alla tua Machine nello stesso browser.
3. Inserisci l’indirizzo della tua Machine e fai clic su **Collega**.

Una Machine sul tuo computer ha bisogno di un indirizzo `https`. Quando la colleghi, l’estensione chiede l’autorizzazione ad accedere a quell’indirizzo.

Per interrompere, fai clic su **Disconnetti** nella pagina delle impostazioni dell’estensione oppure rimuovila.

## Prima che sia disponibile nello store

Scarica `the-machine-tasks-extension-<version>.zip` dall’ultima versione disponibile su [GitHub](https://github.com/Salesflare/TheMachine/releases) ed estrailo. Apri `chrome://extensions` (in Edge, `edge://extensions`), attiva la modalità sviluppatore, fai clic su Carica estensione non pacchettizzata e seleziona la cartella estratta.
