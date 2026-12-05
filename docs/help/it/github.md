---
title: GitHub
area: connections
summary: Esamina richieste di revisione, menzioni, assegnazioni e run CI non riuscite. Crea issue solo dopo la tua conferma.
covers: connector:github
code: connectors/github.py, onboarding.py
site: Sign in with GitHub, More sources, Remove
translated: d58f37a28346ee35
---
## Cosa legge

Le notifiche di GitHub: richieste di revisione, menzioni, assegnazioni, risposte e run CI non riuscite. Non le segna mai come lette.

## Cosa può fare

La lettura non modifica mai nulla su GitHub. Quando un’attività termina con un passaggio GitHub, per esempio la creazione di un issue, l’attività te lo dice e il passaggio viene eseguito solo dopo che tocchi **Conferma** o se hai chiesto espressamente di farlo nella chat. Gli screenshot vengono acquisiti tramite il browser della tua Machine. Se GitHub non è collegato, l’attività dice che userà il browser e mostra **Collega GitHub**.

## Collegalo

Su una Machine ospitata:

1. Apri **Connessioni**, poi **Codice** e scegli GitHub.
2. Scegli **Lavoro** o **Personale** e premi **Accedi con GitHub**.
3. Premi **Apri GitHub ↗**, inserisci il codice che appare e autorizza l’accesso. La connessione viene stabilita automaticamente.

La pagina di configurazione su app.themachine.computer/setup include la stessa opzione di accesso in **Altre fonti**.

Sul tuo computer:

1. Apri **Connessioni**, poi **Codice** e scegli GitHub.
2. Scegli **Lavoro** con la tua azienda oppure **Personale**, poi premi **Collega**.
3. Se richiesto, premi **Apri GitHub ↗**, inserisci il codice e autorizza l’accesso. La connessione viene stabilita automaticamente.

In alternativa, esegui `assistant connect github` e conferma l’accesso a GitHub.

## Rimuovilo

- Apri **Connessioni**, poi GitHub, **Dettagli** e **Disconnetti**. La lettura si interrompe. I dati già importati restano.
- Su una Machine ospitata puoi anche premere **Rimuovi** accanto a GitHub nella pagina di configurazione.

## Disinstallalo su GitHub

Su GitHub, apri Impostazioni, Applicazioni, App OAuth autorizzate e revoca GitHub CLI. Sul tuo computer, anche `gh auth logout` disconnette l’account.
