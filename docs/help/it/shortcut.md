---
title: Shortcut
area: connections
summary: Storie che cambiano stato, con responsabili e scadenze. Può solo leggere.
covers: connector:shortcut
code: connectors/shortcut.py
site: Sign in with Shortcut, Connect, More sources, Remove
translated: 1054739f57343832
---
## Cosa legge

Le storie del tuo spazio di lavoro Shortcut che cambiano stato, con i relativi responsabili e le scadenze.

## Cosa può fare

Niente in Shortcut. Può solo leggere.

## Collega

1. Nel dashboard: **Connessioni**, **Progetti e attività**, Shortcut. Oppure, nella pagina di configurazione di una Machine ospitata su app.themachine.computer/setup: **Altre fonti**, Shortcut. Sul tuo computer, prima collega la Machine al tuo account.
2. Premi **Accedi con Shortcut** e consenti l'accesso in lettura. Shortcut concede solo l'accesso in lettura.
3. Quando torni in The Machine, la Machine verifica subito l'accesso e mostra con quale account e in quale spazio di lavoro è collegata.

Hai più di uno spazio di lavoro Shortcut? Passa prima a quello giusto in Shortcut. Per collegare un altro spazio di lavoro, aggiungi di nuovo Shortcut.

## Incolla un token

Nella sezione **Oppure incolla un token API**, premi **Recupera il tuo token**. Shortcut apre la pagina API Tokens in una nuova scheda: crea un token, copialo, incollalo e premi **Collega**. Sul tuo computer, anche `assistant connect shortcut` te lo chiede. Un token dà accesso completo al tuo account, ma The Machine lo usa solo per leggere.

## Rimuovi la connessione

- Nel dashboard: **Connessioni**, apri Shortcut, **Dettagli**, poi **Disconnetti**. I dati già importati restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto alla connessione nella pagina di configurazione.

## Revoca l'accesso in Shortcut

Se hai incollato un token, eliminalo dalla pagina API Tokens. Se hai effettuato l'accesso, scollegando la connessione qui interrompi ogni lettura.
