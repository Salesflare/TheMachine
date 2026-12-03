---
title: ChatGPT
area: connections
summary: Accedi con ChatGPT per usare la tua Machine con il tuo piano ChatGPT e importare le tue skill di ChatGPT.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Get a new code, Use Included AI
translated: 91ad22266718bf77
---
## A cosa serve

Accedi con ChatGPT e la tua Machine lo userà per leggere e preparare bozze, con il tuo piano ChatGPT. La Machine non ha una IA propria: le richieste vanno direttamente a OpenAI, con il tuo account e secondo i termini di OpenAI.

## Accedi

Su una Machine ospitata, premi **Accedi con ChatGPT** nella pagina di configurazione e inserisci il codice che mostra ChatGPT. Se in seguito esci dall’account, premi **Riconnetti ChatGPT**.

OpenAI rifiuta il codice? Apri le [impostazioni di sicurezza di ChatGPT](https://chatgpt.com/settings/security), scorri fino in fondo e attiva l’interruttore «Abilita l’accesso con codice dispositivo per Codex, Excel, PowerPoint e Word». Poi inserisci di nuovo il codice.

Non vedi l’interruttore? Hai un piano di lavoro: leggi la sezione qui sotto.

Sul tuo computer, esegui `openclaw models auth login` in un terminale.

## Piani di lavoro

Con ChatGPT Business, Enterprise o Edu, lo spazio di lavoro decide se i membri possono accedere con un codice. Finché non lo consente, la pagina di OpenAI ti chiede di contattare l’amministratore dello spazio di lavoro e il codice nella pagina di configurazione scade.

Il proprietario o l’amministratore dello spazio di lavoro può attivare l’opzione in ChatGPT:

1. Apri [Impostazioni dello spazio di lavoro, Autorizzazioni e ruoli](https://chatgpt.com/admin/permissions).
2. Cerca «Codex Local» (in alcuni spazi di lavoro, «Codex and Work Local»).
3. Attiva «Consenti ai membri di usare Codex in locale» (oppure «Consenti ai membri di usare Codex and Work in locale») e «Abilita l’autenticazione con codice dispositivo per Codex CLI».

Poi premi **Genera un nuovo codice** nella pagina di configurazione. Non sei un amministratore? Invia questi passaggi all’amministratore. Nel frattempo, premi **Usa l’IA inclusa** nella stessa schermata per iniziare senza accedere e passare a ChatGPT in seguito.

## Limiti di utilizzo

Un piano ChatGPT prevede un limite di 5 ore e uno settimanale. In **Impostazioni**, **Modello** puoi vedere quanto hai usato di ciascun limite e quando si azzera. Il lavoro in background si interrompe ben prima di raggiungere un limite, così resta spazio per le tue chat. Quando raggiungi un limite, nella parte superiore del dashboard trovi l’orario in cui si azzera. Scopri di più su [Modello](model.md).

## Importa le tue skill di ChatGPT

In **Impostazioni**, **Skill**, premi **Importa**, scegli **Da ChatGPT** e premi **Trova le mie skill**. Vengono importate solo le relative istruzioni. Scopri di più sulle [Skill](skills.md).

## Rimuovi ChatGPT

Scegli un altro modello nella pagina di configurazione oppure, sul tuo computer, accedi a un altro provider nello stesso modo. Per revocare l’accesso da OpenAI, esci dalla sessione nelle impostazioni di sicurezza di ChatGPT.
