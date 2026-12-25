---
title: GitHub
area: connections
summary: Esamina richieste di revisione, menzioni, assegnazioni e risposte. Crea issue solo se confermi.
covers: connector:github
code: connectors/github.py, onboarding.py
site: Sign in with GitHub, More sources, Remove
translated: c8e25b1286741b48
---
## Cosa legge

Le tue notifiche GitHub: richieste di revisione, menzioni, assegnazioni e risposte. Non le segna mai come lette.

## Controlli non superati

I controlli non superati (GitHub Actions) vengono segnalati solo se hai una [routine](routines.md) che si attiva in questi casi, per esempio «Quando un controllo non va a buon fine su main in GitHub, dimmi cosa si è rotto e perché». Vengono inviati solo a quella routine: non diventano mai attività da soli.

- Dove cerca: nel branch predefinito dei repository su cui è stato fatto un push nelle ultime due settimane, fino a un massimo di 20. Indica un repository o un branch nella routine per cercare lì. Vede ciò che è visibile con il tuo accesso a GitHub, senza autorizzazioni aggiuntive.
- Cosa conta: un messaggio per commit, indipendentemente dal numero di controlli non superati. Se un controllo non supera il test e viene eseguito di nuovo, non arrivano altri messaggi. I controlli sulle pull request non contano.
- Quando: controlla ogni 10 minuti e legge la parte finale del log del controllo non superato per spiegarti il motivo. Se metti in pausa o interrompi la routine, smette di controllare.

## Cosa può fare

La lettura non modifica mai nulla su GitHub. Se un'attività termina con un passaggio GitHub, per esempio la creazione di una issue, l'attività te lo segnala e il passaggio viene eseguito solo dopo che tocchi **Conferma** o se hai chiesto espressamente di farlo nella chat dell'attività. Gli screenshot vengono caricati tramite il browser della tua Machine. Se GitHub non è collegato, l'attività ti dice che userà il browser e mostra **Collega GitHub**.

## Collegarlo

Su una Machine ospitata:

1. Apri **Connessioni**, poi **Codice** e scegli GitHub.
2. Scegli **Lavoro** o **Personale** e tocca **Accedi con GitHub**.
3. Tocca **Apri GitHub ↗**, inserisci il codice mostrato e autorizza l'accesso. Si collega automaticamente.

La pagina di configurazione su app.themachine.computer/setup offre lo stesso accesso alla voce **Altre fonti**.

Sul tuo computer:

1. Apri **Connessioni**, poi **Codice** e scegli GitHub.
2. Scegli **Lavoro** con il nome della tua azienda, oppure **Personale**, e tocca **Collega**.
3. Se richiesto, tocca **Apri GitHub ↗**, inserisci il codice e autorizza l'accesso. Si collega automaticamente.

In alternativa, esegui `assistant connect github` e conferma l'accesso a GitHub.

## Rimuoverlo

- Apri **Connessioni**, poi GitHub, **Dettagli** e **Disconnetti**. Smetterà di leggere le notifiche. Quello che ha già importato resta.
- Su una Machine ospitata, puoi anche toccare **Rimuovi** accanto a GitHub nella pagina di configurazione.

## Disinstallarlo su GitHub

Su GitHub, apri **Impostazioni**, **Applicazioni**, **App OAuth autorizzate** e revoca l'accesso di GitHub CLI. Sul tuo computer, anche `gh auth logout` disconnette il tuo account.
