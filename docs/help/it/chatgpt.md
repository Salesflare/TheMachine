---
title: ChatGPT
area: connections
summary: Accedi con ChatGPT per usare la tua Machine con il tuo piano ChatGPT e importare le skill di ChatGPT.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: a56db07b587304f6
---
## A cosa serve

Accedi con ChatGPT e la tua Machine lo userà per leggere e preparare bozze, con il tuo piano ChatGPT. Non addestriamo modelli di IA: le richieste vengono inviate direttamente a OpenAI, con il tuo account e alle condizioni di OpenAI.

## Accedi

Su una Machine ospitata, nella pagina di configurazione seleziona **Accedi con ChatGPT**. Se in seguito esci, seleziona **Riconnetti ChatGPT**.

**Passaggio 1.** Apri le [impostazioni di sicurezza di ChatGPT](https://chatgpt.com/settings/security). In fondo, attiva «Abilita l’accesso con codice dispositivo per Codex, Excel, PowerPoint e Word». Se è già attivo, vai al passaggio 2. Non lo trovi? Hai un piano aziendale: vedi sotto.

**Passaggio 2.** Seleziona **Copia il codice e apri OpenAI**, poi incolla lì il codice. Preferisci non usare ChatGPT? Seleziona **Usa un altro servizio**.

Se dopo circa un minuto è ancora in attesa, controlla di nuovo l’interruttore nelle [impostazioni di sicurezza di ChatGPT](https://chatgpt.com/settings/security). Se il codice scade, seleziona **Nuovo codice**.

Se la pagina ti propone **Usa l’IA inclusa**, selezionalo per iniziare senza accedere. L’IA inclusa funziona su Microsoft Azure OpenAI nell’UE. Il codice resta disponibile in **Collega anche ChatGPT**: approva la richiesta e ChatGPT prenderà il posto dell’IA inclusa. Se il codice scade, l’IA inclusa continua a funzionare e puoi generarne uno nuovo.

Sul tuo computer, esegui `openclaw models auth login` in un terminale.

## Piani aziendali

Con ChatGPT Business, Enterprise o Edu, è l’area di lavoro a decidere se i membri possono accedere con un codice. Finché non lo consente, la pagina di OpenAI ti chiede di contattare l’amministratore dell’area di lavoro e il codice nella pagina di configurazione scade.

Un proprietario o un amministratore dell’area di lavoro può attivare l’opzione in ChatGPT:

1. Apri [Impostazioni dell’area di lavoro, Autorizzazioni e ruoli](https://chatgpt.com/admin/permissions).
2. Cerca «Codex Local» (in alcune aree di lavoro «Codex and Work Local»).
3. Attiva «Consenti ai membri di usare Codex in locale» (oppure «Consenti ai membri di usare Codex and Work in locale») e «Abilita l’autenticazione con codice dispositivo per Codex CLI».

Poi inserisci il codice oppure, se è scaduto, seleziona **Nuovo codice**. Non sei amministratore? Invia questi passaggi all’amministratore. Nel frattempo, se la pagina di configurazione lo propone, puoi iniziare con **Usa l’IA inclusa** senza accedere.

## Limiti di utilizzo

I piani ChatGPT hanno un limite di 5 ore e un limite settimanale. In **Impostazioni**, alla voce **Modello**, puoi vedere quanto hai usato di ciascun limite e quando si azzera. Le attività in background si fermano ben prima di raggiungere un limite, così resta spazio per le tue chat. Quando raggiungi un limite, in cima alla dashboard trovi l’orario in cui si azzera. Vedi [Modello](model.md).

## Importa le skill di ChatGPT

In **Apprendimento**, **Skill**, seleziona **Importa**, scegli **Da ChatGPT** e seleziona **Trova le mie skill**. Verranno importate solo le istruzioni. Vedi [Skill](skills.md).

## Rimuovi ChatGPT

Scegli un altro modello nella pagina di configurazione oppure, sul tuo computer, accedi a un altro provider allo stesso modo. Per revocare l’accesso da OpenAI, esci dalla sessione nelle impostazioni di sicurezza di ChatGPT.
