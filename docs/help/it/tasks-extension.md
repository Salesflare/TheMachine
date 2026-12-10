---
title: The Machine: Tasks
area: connections
summary: Un’estensione per browser che porta The Machine nelle tue attività su Todoist, Microsoft To Do e Google Tasks sul web.
covers: tasks-extension
code: extension/tasks/content.js, extension/tasks/background.js, machine/web/handler.py, machine/app/task_sync.py, task_sync.py
keywords: chrome, edge, extension, todoist, microsoft to do, google tasks, button, hand over
translated: dbb692edd935ef3e
---
## Cosa fa

Su Todoist, Microsoft To Do e Google Tasks sul web, aggiunge un piccolo pulsante alle tue attività:

- **The Machine** su un’attività che è già un’attività sulla tua Machine. Apre l’attività, con la bozza, ciò che ha trovato e **Fallo**.
- **Affida a The Machine** su una delle tue attività che non è ancora un’attività sulla tua Machine. La tua Machine la importa come attività e la prepara, come un’attività con una scadenza.

Non viene inviato né fatto nulla in automatico. Approvi ancora ogni passaggio sulla tua Machine.

Anche l’attività che hai aperta mostra un pulsante in basso a destra. In Microsoft To Do funziona solo questo pulsante.

Funziona con le app per attività che hai collegato: [Todoist](todoist.md), [Microsoft To Do](ms-todo.md) o [Google Tasks](google-tasks.md). Le attività che la tua Machine non ha ancora importato non mostrano pulsanti. Riprova qualche minuto dopo averle aggiunte.

## Cosa legge

Legge solo gli ID delle attività su queste pagine e l’indirizzo dell’attività che hai aperta. Non legge mai il titolo o le note di un’attività, né altri contenuti della pagina. Invia gli ID solo alla tua Machine e conserva solo l’informazione sulla Machine a cui è collegata.

È un’estensione separata da [Cronologia di navigazione](browser.md) e non richiede accesso alla cronologia.

## Collegala

1. Aggiungi [The Machine: Tasks](https://chromewebstore.google.com/detail/the-machine-tasks/bkkdjfaiooboplbdmcnkagpccpgflljd) dal Chrome Web Store. Puoi installarla da lì anche su Edge, Brave e Arc. Si apre la pagina delle impostazioni.
2. Accedi alla tua Machine nello stesso browser.
3. Inserisci l’indirizzo della tua Machine e premi **Collega**.

Per una Machine sul tuo computer, serve un indirizzo `https`. Quando la colleghi, l’estensione chiede l’autorizzazione ad accedere a quell’indirizzo.

Per interrompere, premi **Disconnetti** nella pagina delle impostazioni dell’estensione oppure rimuovila.

L’hai caricata manualmente da un file zip prima che fosse disponibile nello store? Rimuovi quella copia e installa quella dello store: solo la versione dello store si aggiorna automaticamente.
