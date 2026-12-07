---
title: ChatGPT
area: connections
summary: Accedi con ChatGPT per usare la tua Machine con il tuo piano ChatGPT e importare le tue skill di ChatGPT.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Get a new code, Try again, Use Included AI, Use Included AI instead
translated: 145ac64088278c43
---
## A cosa serve

Accedi con ChatGPT: la tua Machine lo usa per leggere e preparare bozze, con il tuo piano ChatGPT. The Machine non ha una sua IA: le richieste vanno direttamente a OpenAI, con il tuo account e secondo i suoi termini.

## Accedi

Su una Machine ospitata, premi **Accedi con ChatGPT** nella pagina di configurazione e inserisci su ChatGPT il codice che ti viene mostrato. Hai effettuato la disconnessione? Premi **Riconnetti ChatGPT**.

Il codice è scaduto prima che tu lo inserissi o l’accesso è scaduto? Durante la configurazione puoi scegliere **Usa invece l’IA inclusa**, senza bisogno di accedere, oppure **Riprova** per ricevere un nuovo codice.

OpenAI rifiuta il codice? Apri le [impostazioni di sicurezza di ChatGPT](https://chatgpt.com/settings/security), scorri fino in fondo e attiva l’opzione "Abilita l’accesso con codice dispositivo per Codex, Excel, PowerPoint e Word". Poi inserisci di nuovo il codice.

Non vedi l’opzione? Hai un piano di lavoro: vedi sotto.

Sul tuo computer, esegui `openclaw models auth login` in un terminale.

## Piani di lavoro

Con ChatGPT Business, Enterprise o Edu, è lo spazio di lavoro a decidere se i membri possono accedere con un codice. Finché non lo consente, la pagina di OpenAI ti chiede di contattare l’amministratore dello spazio di lavoro e il codice nella pagina di configurazione scade.

Il proprietario o l’amministratore dello spazio di lavoro può attivare l’opzione in ChatGPT:

1. Apri [Impostazioni dello spazio di lavoro, Autorizzazioni e ruoli](https://chatgpt.com/admin/permissions).
2. Cerca "Codex in locale" (in alcuni spazi di lavoro, "Codex e Work in locale").
3. Attiva "Consenti ai membri di usare Codex in locale" (oppure "Consenti ai membri di usare Codex e Work in locale") e "Abilita l’autenticazione con codice dispositivo per Codex CLI".

Poi premi **Genera un nuovo codice** nella pagina di configurazione. Non sei amministratore? Invia questi passaggi all’amministratore. Nel frattempo, premi **Usa invece l’IA inclusa** sotto il codice (oppure **Usa l’IA inclusa** dopo che è scaduto) per iniziare senza accedere. Potrai passare a ChatGPT in seguito.

## Limiti di utilizzo

Un piano ChatGPT prevede un limite di 5 ore e uno settimanale. In **Impostazioni**, **Modello** puoi vedere quanto hai usato di ciascun limite e quando si azzera. Le attività in background si interrompono molto prima di raggiungere un limite, così resta spazio per le tue chat. Quando raggiungi un limite, nella parte superiore della dashboard trovi l’ora in cui si azzera. Vedi [Modello](model.md).

## Importa le tue skill di ChatGPT

In **Impostazioni**, **Skill**, premi **Importa**, scegli **Da ChatGPT** e premi **Trova le mie skill**. Verranno importate solo le istruzioni. Vedi [Skill](skills.md).

## Rimuovi l’accesso

Scegli un altro modello nella pagina di configurazione (oppure, sul tuo computer, accedi a un altro provider nello stesso modo). Per revocare l’accesso da OpenAI, esci dalla sessione nelle impostazioni di sicurezza di ChatGPT.
