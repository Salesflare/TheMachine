---
title: The Machine: Tasks
area: connections
summary: Un'estensione per browser che aggiunge The Machine alle tue attività su Todoist, Microsoft To Do e Google Tasks sul web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: a869d7ef654eb330
---
## Cosa fa

Su Todoist, Microsoft To Do e Google Tasks sul web, aggiunge un piccolo pulsante alle tue attività:

- **The Machine** su un'attività che è già un'attività sulla tua Machine. Apre quell'attività, con la bozza, ciò che ha trovato e **Fallo**.
- **Affida a The Machine** su una delle tue attività che non è ancora un'attività sulla tua Machine. La tua Machine la importa come attività e la prepara, come un'attività con una scadenza.

Non viene inviato né fatto nulla automaticamente. Approvi ancora ogni passaggio sulla tua Machine.

Anche l'attività che hai aperto ha un pulsante in basso a destra. In Microsoft To Do, c'è solo quel pulsante.

Funziona con le app per le attività che hai collegato: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) o Google Tasks. Le attività che la tua Machine non ha ancora importato non hanno un pulsante. Riprova qualche minuto dopo averle aggiunte.

## Cosa legge

Legge solo gli ID delle attività presenti in quelle pagine e l'indirizzo dell'attività che hai aperto. Non legge mai il titolo, le note o altro sulla pagina. Invia gli ID solo alla tua Machine e conserva solo l'informazione su quale Machine è collegata.

È un'estensione separata da [Cronologia di navigazione](browser.md) e non chiede accesso alla cronologia.

## Collegala

1. Installa The Machine: Tasks in Chrome o Edge. Si apre la pagina delle impostazioni dell'estensione.
2. Accedi alla tua Machine nello stesso browser.
3. Inserisci l'indirizzo della tua Machine e premi **Collega**.

Una Machine sul tuo computer richiede un indirizzo `https`. Quando la colleghi, l'estensione chiede l'accesso a quell'indirizzo.

Per interrompere, premi **Disconnetti** nella pagina delle impostazioni dell'estensione oppure rimuovi l'estensione.

## Prima che sia disponibile nello store

Scarica `the-machine-tasks-extension-<version>.zip` dalla versione più recente su [GitHub](https://github.com/Salesflare/TheMachine/releases) e decomprimila. Apri `chrome://extensions` (in Edge, `edge://extensions`), attiva la modalità sviluppatore, fai clic su Carica non compresso e seleziona la cartella decompressa.
