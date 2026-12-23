---
title: ChatGPT
area: connections
summary: Accedi con ChatGPT per usare la tua Machine con il tuo piano ChatGPT e importare le tue skill di ChatGPT.
covers: chatgpt
code: docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: 4fcf2949e0d3a5d2
---
## A cosa serve

Accedi con ChatGPT e la tua Machine lo userà per leggere e creare bozze, con il tuo piano ChatGPT. Non addestriamo modelli di IA: le richieste vanno direttamente a OpenAI, con il tuo account e secondo i termini di OpenAI.

## Accedi

Su una Machine ospitata, premi **Accedi con ChatGPT** nella pagina di configurazione. Se in seguito esci dall’account, premi **Ricollega ChatGPT**.

**Passaggio 1.** Apri [le impostazioni di sicurezza di ChatGPT](https://chatgpt.com/settings/security). In fondo, attiva **Consenti l’accesso con codice dispositivo per Codex, Excel, PowerPoint e Word**. Se è già attiva, passa al passaggio 2. Non la trovi? Hai un piano di lavoro: vedi sotto.

**Passaggio 2.** Premi **Copia il codice e apri OpenAI**, poi incolla il codice nella pagina che si apre. Preferisci non usare ChatGPT? Premi **Usa un’altra opzione**.

Se dopo circa un minuto è ancora in attesa, controlla di nuovo l’interruttore nelle [impostazioni di sicurezza di ChatGPT](https://chatgpt.com/settings/security). Se il codice scade, premi **Nuovo codice**.

Se la pagina propone **Usa l’IA inclusa**, premilo per iniziare senza accedere. L’IA inclusa funziona con Microsoft Azure OpenAI. Le richieste possono essere elaborate anche fuori dall’UE. Il codice resta disponibile sotto **Collega anche ChatGPT**: autorizzalo e subentrerà ChatGPT. Se scade, l’IA inclusa continua a funzionare e puoi richiedere un nuovo codice.

Sul tuo computer, esegui `openclaw models auth login` in un terminale.

## Piani di lavoro

Con ChatGPT Business, Enterprise o Edu, è l’area di lavoro a decidere se i membri possono accedere con un codice. Finché non lo consente, la pagina di OpenAI ti chiederà di contattare l’amministratore dell’area di lavoro e il codice nella pagina di configurazione scadrà.

Il proprietario o l’amministratore dell’area di lavoro può attivare l’opzione in ChatGPT:

1. Apri [Impostazioni dell’area di lavoro, autorizzazioni e ruoli](https://chatgpt.com/admin/permissions).
2. Cerca **Codex Local** (in alcune aree di lavoro, **Codex and Work Local**).
3. Attiva **Consenti ai membri di usare Codex localmente** (o **Consenti ai membri di usare Codex and Work localmente**) e **Abilita l’autenticazione con codice dispositivo per Codex CLI**.

Poi inserisci il codice oppure, se è scaduto, premi **Nuovo codice**. Non sei un amministratore? Invia all’amministratore questi passaggi. Nel frattempo, puoi iniziare con **Usa l’IA inclusa** senza accedere, se la pagina di configurazione offre questa opzione.

## Limiti di utilizzo

Un piano ChatGPT ha un limite di 5 ore e uno settimanale. In **Impostazioni**, **Modello** puoi vedere quanto hai usato di ciascun limite e quando si azzera. Le attività in background si mettono in pausa ben prima di raggiungere un limite, così resta spazio per le tue chat. Quando raggiungi un limite, nella parte superiore della dashboard trovi l’orario in cui si azzera. Vedi [Modello](model.md).

## Importa le tue skill di ChatGPT

In **Apprendimento**, **Skill**, premi **Importa**, scegli **Da ChatGPT** e premi **Trova le mie skill**. Verranno importate solo le istruzioni. Vedi [Skill](skills.md).

## Scollega ChatGPT

Scegli un altro modello nella pagina di configurazione oppure, sul tuo computer, accedi a un altro provider nello stesso modo. Per revocare l’accesso da OpenAI, esci dalla sessione nelle impostazioni di sicurezza di ChatGPT.
