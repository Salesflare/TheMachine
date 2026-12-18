---
title: ChatGPT
area: connections
summary: Accedi con ChatGPT per usare la tua Machine con il tuo piano ChatGPT e importare le tue skill di ChatGPT.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: f4047f1564407303
---
## A cosa serve

Accedi con ChatGPT e la tua Machine lo usa per leggere e preparare bozze, con il tuo piano ChatGPT. Non addestriamo modelli di IA: le richieste vanno direttamente a OpenAI, con il tuo account e secondo i termini di OpenAI.

## Accedi

Su una Machine ospitata, premi **Accedi con ChatGPT** nella pagina di configurazione. Se in seguito esci dall’account, premi **Ricollega ChatGPT**.

**Passaggio 1.** Apri le [impostazioni di sicurezza di ChatGPT](https://chatgpt.com/settings/security). In fondo, attiva «Enable device code sign-in for Codex, Excel, PowerPoint, and Word». Se è già attiva, vai al passaggio 2. Non la vedi? Hai un piano di lavoro: vedi sotto.

**Passaggio 2.** Premi **Copia il codice e apri OpenAI**, poi incolla il codice nella pagina che si apre. Preferisci non usare ChatGPT? Premi **Usa un’altra opzione**.

Se dopo circa un minuto la pagina è ancora in attesa, controlla di nuovo l’interruttore nelle [impostazioni di sicurezza di ChatGPT](https://chatgpt.com/settings/security). Se il codice scade, premi **Nuovo codice**.

Se la pagina mostra **Usa l’IA inclusa**, premilo per iniziare senza accedere. L’IA inclusa usa Microsoft Azure OpenAI nell’UE. Il codice resta disponibile sotto **Connetti anche ChatGPT**: approvalo e ChatGPT subentrerà. Se scade, l’IA inclusa continuerà a funzionare e potrai generare un nuovo codice.

Sul tuo computer, esegui `openclaw models auth login` in un terminale.

## Piani di lavoro

Con ChatGPT Business, Enterprise o Edu, è l’area di lavoro a decidere se i membri possono accedere con un codice. Finché non lo consente, la pagina di OpenAI ti chiede di contattare l’amministratore dell’area di lavoro e il codice nella pagina di configurazione scade.

Il titolare o l’amministratore dell’area di lavoro può attivare questa opzione in ChatGPT:

1. Apri [Impostazioni dell’area di lavoro, Autorizzazioni e ruoli](https://chatgpt.com/admin/permissions).
2. Cerca «Codex Local» (in alcune aree di lavoro, «Codex and Work Local»).
3. Attiva «Consenti ai membri di usare Codex in locale» (oppure «Consenti ai membri di usare Codex e Work in locale») e «Attiva l’autenticazione con codice del dispositivo per Codex CLI».

Poi inserisci il codice oppure premi **Nuovo codice** se è scaduto. Non sei amministratore? Invia questi passaggi all’amministratore. Nel frattempo, se la pagina di configurazione lo consente, puoi iniziare senza accedere con **Usa l’IA inclusa**.

## Limiti di utilizzo

Un piano ChatGPT ha un limite di 5 ore e uno settimanale. In **Impostazioni**, **Modello** puoi vedere quanto hai usato di ciascun limite e quando si azzera. Le attività in background si interrompono molto prima di raggiungere un limite, così resta spazio per le tue chat. Quando raggiungi un limite, nella parte superiore della dashboard trovi l’ora in cui si azzera. Vedi [Modello](model.md).

## Importa le tue skill di ChatGPT

In **Impostazioni**, **Skill**, premi **Importa**, scegli **Da ChatGPT** e premi **Trova le mie skill**. Vengono importate solo le istruzioni. Vedi [Skill](skills.md).

## Rimuovi ChatGPT

Scegli un altro modello nella pagina di configurazione (oppure, sul tuo computer, accedi a un altro provider allo stesso modo). Per revocare l’accesso da OpenAI, esci dalla sessione nelle impostazioni di sicurezza di ChatGPT.
