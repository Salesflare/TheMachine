---
title: Esegui The Machine sul tuo computer
area: getting-started
summary: Installa l’app open source su Linux, macOS o Windows. È gratis e usa il tuo modello e i tuoi dati.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: f328ea1bbbfda86a
---
Esegui The Machine sul tuo computer, gratis. È open source (AGPL) e i tuoi dati restano con te. Per installarla serve un terminale. Per collegare i tuoi account, no.

## Requisiti

- Un’IA: il tuo piano ChatGPT o Claude, oppure una chiave API.
- Python 3.12 o versione successiva e Node.js 24 (24.16 o versione successiva) oppure 26.1 o versione successiva, non la 25.
- Tailscale, per raggiungere la dashboard dal telefono.
- Un normale account utente, non root.

## Installazione

Su Linux o macOS (macOS è in versione beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.the-machine/app`
2. `cd ~/.the-machine/app && ./install.sh`

Su Windows (beta), l’app viene eseguita in WSL2. In PowerShell, esegui `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. Configura WSL2 con Ubuntu e tutto ciò che serve all’app, poi esegue `./install.sh`.

Hai già effettuato l’accesso a Claude Code su quel computer con un piano Claude a pagamento? Il programma di installazione ti chiede se la tua Machine può usarlo, così non dovrai accedere di nuovo a un modello. Altrimenti, scegli la tua IA nella dashboard: consulta [Scegli la tua IA](choose-your-ai.md).

Usi già OpenClaw su quel computer? La tua Machine funzionerà con OpenClaw e userà il modello e l’accesso configurati lì.

Il programma di installazione trova i tuoi account, li collega uno alla volta e mostra un’anteprima dell’ultima settimana prima di attivare qualsiasi cosa.

## Dopo l’installazione

- Collega la posta: in cima a **Attività**, premi **Gmail** (o **Outlook**), poi **Abbina questa Machine** per collegarla al tuo account. Se non hai un account, trovi **Usa la tua app** subito sotto.
- Poi premi **Accedi con Google** (o **Accedi con Microsoft** per Outlook). Posta e calendario si collegano insieme.
- Se hai saltato l’anteprima, la tua Machine inizia il primo controllo non appena la tua IA supera un breve test e arriva la prima email. **Attività** mostra l’avanzamento e poi ciò che ha letto.
- Altre fonti: **Connessioni**, poi il tipo di fonte. Per usare un tuo client Google o un’app Entra: esegui `assistant connect` in un terminale.
- Sul computer su cui è in esecuzione la tua Machine, `assistant open` apre la dashboard senza Tailscale. Al termine, la prima installazione la apre automaticamente. Il browser resta connesso per 30 giorni dall’ultimo utilizzo. `assistant open --sign-out` disconnette l’account. Non è ancora stato testato su Mac o Windows.
- Verifica tutto con `assistant doctor`. Mostra una soluzione per ogni problema.
- Installa la versione firmata più recente e si aggiorna ogni notte solo con versioni firmate, quando non è in esecuzione nulla. Su Linux e Windows usa un timer di sistema, su Mac un’attività in background. Se un Mac resta in sospensione per tutta la notte, si aggiorna al risveglio. Se un aggiornamento non riesce o la tua Machine non è aggiornata da una settimana, te lo segnala con un’attività. Per aggiornare manualmente, imposta `"auto_update": false` in config.json e riesegui `./install.sh`.
- Abbina la tua Machine al tuo account e l’app per telefono la aprirà dopo l’accesso. Il programma di installazione te lo propone al termine; in seguito, esegui `assistant pair`. Per annullare, esegui `assistant unpair`.

La guida completa è nel repository: [Primi passi](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
