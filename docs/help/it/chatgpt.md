---
title: ChatGPT
area: connections
summary: Accedi con ChatGPT per usare la tua Machine con il tuo piano ChatGPT e importare le tue skill di ChatGPT.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: 7c5c7de48c449a5b
---
## A cosa serve

Accedi con ChatGPT: la tua Machine leggerà e preparerà bozze con il tuo piano ChatGPT. The Machine non ha una sua IA: le richieste vanno direttamente a OpenAI, con il tuo account e secondo i suoi termini.

## Accedi

Su una Machine ospitata, premi **Accedi con ChatGPT** nella pagina di configurazione. Se in seguito esci dall’account, premi **Riconnetti ChatGPT**.

**Passaggio 1.** Apri le [impostazioni di sicurezza di ChatGPT](https://chatgpt.com/settings/security). In fondo, attiva «Consenti l’accesso con codice dispositivo per Codex, Excel, PowerPoint e Word». Se è già attiva, vai al passaggio 2. Non la trovi? Hai un piano di lavoro: vedi sotto.

**Passaggio 2.** Premi **Copia il codice e apri OpenAI**, poi incolla lì il codice. Preferisci non usare ChatGPT? Premi **Usa un’altra opzione**.

Se dopo circa un minuto è ancora in attesa, controlla di nuovo l’interruttore nelle [impostazioni di sicurezza di ChatGPT](https://chatgpt.com/settings/security). Se il codice scade, premi **Nuovo codice**.

Se la pagina propone **Usa l’IA inclusa**, premilo per iniziare senza accedere. Il codice resta aperto sotto **Collega anche ChatGPT**: approva la richiesta e ChatGPT subentrerà. Se il codice scade, l’IA inclusa continuerà a funzionare e potrai generarne uno nuovo.

Sul tuo computer, esegui `openclaw models auth login` in un terminale.

## Piani di lavoro

Con ChatGPT Business, Enterprise o Edu, lo spazio di lavoro decide se i membri possono accedere con un codice. Finché non lo consente, la pagina di OpenAI ti chiederà di contattare l’amministratore dello spazio di lavoro e il codice nella pagina di configurazione scadrà.

Il proprietario o l’amministratore dello spazio di lavoro può attivare questa opzione in ChatGPT:

1. Apri [Impostazioni dello spazio di lavoro, Autorizzazioni e ruoli](https://chatgpt.com/admin/permissions).
2. Cerca «Codex locale» (in alcuni spazi di lavoro, «Codex e Work locale»).
3. Attiva «Consenti ai membri di usare Codex in locale» (oppure «Consenti ai membri di usare Codex e Work in locale») e «Consenti l’autenticazione con codice dispositivo per Codex CLI».

Poi inserisci il codice oppure premi **Nuovo codice** se è scaduto. Non sei amministratore? Invia questi passaggi all’amministratore. Nel frattempo, puoi iniziare senza accedere con **Usa l’IA inclusa**, se questa opzione è disponibile nella pagina di configurazione.

## Limiti di utilizzo

Un piano ChatGPT prevede un limite di 5 ore e uno settimanale. In **Impostazioni**, **Modello** mostra quanto hai usato di ciascun limite e quando si azzera. Il lavoro in background si interrompe molto prima di raggiungere un limite, così resta spazio per le tue chat. Quando raggiungi un limite, nella parte alta della dashboard viene indicato quando si azzera. Vedi [Modello](model.md).

## Importa le tue skill di ChatGPT

In **Impostazioni**, **Skill**, premi **Importa**, scegli **Da ChatGPT** e premi **Trova le mie skill**. Verranno importate solo le istruzioni. Vedi [Skill](skills.md).

## Rimuovi ChatGPT

Scegli un altro modello nella pagina di configurazione (oppure, sul tuo computer, accedi a un altro provider nello stesso modo). Per revocare l’accesso da OpenAI, esci dalla sessione nelle impostazioni di sicurezza di ChatGPT.
