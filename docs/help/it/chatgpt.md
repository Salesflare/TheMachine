---
title: ChatGPT
area: connections
summary: Accedi con ChatGPT per usare la tua Machine con il tuo piano ChatGPT e importare le tue skill di ChatGPT.
covers: chatgpt
code: dashboard/shell-ai-signin.js, docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: a844a614bc968985
---
## A cosa serve

Accedi con ChatGPT e la tua Machine leggerà e scriverà bozze con ChatGPT usando il tuo piano personale. Non addestriamo modelli di IA: le richieste vengono inviate direttamente a OpenAI, con il tuo account e secondo i suoi termini.

## Accedere

Su una Machine ospitata, premi **Accedi con ChatGPT** nella pagina di configurazione.

Se in seguito ti disconnetti, premi **Accedi di nuovo** in cima ad Attività, oppure nel messaggio email o Telegram che ne parla. La procedura si svolge in un’unica finestra: premi **Copia il codice e apri OpenAI**, incolla il codice e torna qui. A quel punto la tua Machine farà una breve domanda a ChatGPT e ti dirà se funziona. Se il codice scade, premi **Richiedi un nuovo codice**. La sessione precedente resta attiva finché non viene approvata quella nuova.

Se hai scelto l’IA inclusa, continua a occuparsene lei. Tocca **Usa ChatGPT** per cambiare.

La prima volta:

**Passaggio 1.** Apri [le impostazioni di sicurezza di ChatGPT](https://chatgpt.com/settings/security). In fondo, attiva «Abilita l’accesso con codice dispositivo per Codex, Excel, PowerPoint e Word». Se è già attivo, vai al passaggio 2. Non lo trovi? Hai un piano di lavoro: vedi sotto.

**Passaggio 2.** Premi **Copia il codice e apri OpenAI**, poi incolla il codice. Se in seguito OpenAI rifiuta il codice, in **OpenAI rifiuta il codice?** trovi gli stessi interruttori. Preferisci non usare ChatGPT? Premi **Usa un’altra opzione**.

Stai ancora aspettando dopo circa un minuto? Controlla di nuovo l’interruttore nelle [impostazioni di sicurezza di ChatGPT](https://chatgpt.com/settings/security). Se il codice scade, premi **Nuovo codice**.

Se la pagina propone **Usa l’IA inclusa**, premilo per iniziare senza accedere. L’IA inclusa funziona con Microsoft Azure OpenAI. Le richieste possono essere elaborate anche al di fuori dell’UE. Il codice resta disponibile sotto **Collega anche ChatGPT**: approvalo e ChatGPT prenderà il posto dell’IA inclusa. Se il codice scade, l’IA inclusa continua a funzionare e puoi richiedere un nuovo codice.

Sul tuo computer, premi **Continua con ChatGPT** in **Impostazioni**, **Modello**. Se la tua Machine funziona con OpenClaw, esegui `openclaw models auth login` in un terminale.

## Piani di lavoro

Con ChatGPT Business, Enterprise o Edu, lo spazio di lavoro decide se chi ne fa parte può accedere con un codice. Finché non lo consente, la pagina di OpenAI ti chiederà di contattare l’amministratore dello spazio di lavoro e il codice nella pagina di configurazione scadrà.

Chi possiede o amministra uno spazio di lavoro può attivare l’opzione in ChatGPT:

1. Apri [Impostazioni dello spazio di lavoro, Autorizzazioni e ruoli](https://chatgpt.com/admin/permissions).
2. Cerca «Codex Local» (in alcuni spazi di lavoro «Codex and Work Local»).
3. Attiva «Consenti ai membri di usare Codex in locale» (o «Consenti ai membri di usare Codex e Work in locale») e «Abilita l’autenticazione con codice dispositivo per Codex CLI».

Poi inserisci il codice oppure premi **Nuovo codice** se è scaduto. Non hai i privilegi di amministrazione? Invia queste istruzioni all’amministratore. Nel frattempo, puoi iniziare con **Usa l’IA inclusa** senza accedere, se la pagina di configurazione la propone.

## Limiti di utilizzo

Un piano ChatGPT ha un limite di 5 ore e un limite settimanale. In **Impostazioni**, **Modello** puoi vedere quanto hai usato di ciascun limite e quando si azzera. Le attività in background si fermano ben prima di raggiungere un limite, così resta spazio per le tue chat. Quando raggiungi un limite, nella parte superiore del pannello trovi l’ora in cui si azzera. Vedi [Modello](model.md).

## Importare le skill di ChatGPT

In **Apprendimento**, **Skill**, premi **Importa**, scegli **Da ChatGPT** e premi **Trova le mie skill**. Verranno importate solo le relative istruzioni. Vedi [Skill](skills.md).

## Rimuoverlo

Scegli un altro modello nella pagina di configurazione (oppure, sul tuo computer, accedi a un altro provider con la stessa procedura). Per revocare l’accesso da OpenAI, disconnettiti dalla sessione nelle impostazioni di sicurezza di ChatGPT.
