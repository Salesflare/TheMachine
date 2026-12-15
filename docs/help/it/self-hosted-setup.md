---
title: Esegui sul tuo computer
area: getting-started
summary: Installa l’app open source su Linux, macOS o Windows. È gratis, con il tuo modello e i tuoi dati.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: b9507da14e67c408
---
Usa The Machine sul tuo computer gratis. È open source (AGPL) e i tuoi dati restano con te. Per installarla serve il terminale. Per collegare i tuoi account, no.

## Requisiti

- OpenClaw 2026.11.10 o versione successiva, l’agente open source su cui si basa The Machine. L’installer propone di installarlo.
- Python 3.12 o versione successiva e Node.js 24 (24.22.1 o versione successiva) oppure 26.12.1 o versione successiva, non la versione 25.
- Tailscale, per accedere alla dashboard dal telefono.
- Un normale account utente, non root.

## Installazione

Su Linux o macOS (macOS è in versione beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Su Windows (beta), l’app viene eseguita in WSL2. In PowerShell, esegui `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. Configura WSL2 con Ubuntu e tutto ciò che serve all’app, poi esegue `./install.sh`.

L’installer trova i tuoi account, li collega uno alla volta e mostra un’anteprima dell’ultima settimana prima di attivare qualsiasi cosa.

## Dopo l’installazione

- Collega la posta: in alto in **Attività**, premi **Gmail** (o **Outlook**), poi **Abbina questa Machine** per abbinarla al tuo account. Se non hai un account, trovi **Usa la tua app** subito sotto.
- Poi premi **Accedi con Google** (oppure **Accedi con Microsoft** per Outlook). Posta e calendario si collegano insieme.
- Per collegare altre fonti, vai su **Connessioni** e scegli il tipo di fonte. Per usare una tua app client Google o Entra, esegui `assistant connect` nel terminale.
- Verifica che sia tutto a posto con `assistant doctor`. Il comando indica come risolvere ogni problema.
- Viene installata la versione firmata più recente. L’app si aggiorna ogni notte, solo con versioni firmate, quando non è in esecuzione. Su Linux e Windows usa un timer di sistema, su Mac un processo in background. Se Mac è rimasto in sospensione durante la notte, si aggiorna al risveglio. Se un aggiornamento non riesce o la tua Machine non è aggiornata da una settimana, te lo segnala un’attività. Per aggiornare manualmente, imposta `"auto_update": false` in config.json ed esegui di nuovo `./install.sh`.
- Abbina la tua Machine al tuo account: dopo aver effettuato l’accesso, l’app sul telefono la aprirà. L’installer propone di farlo alla fine; in seguito, esegui `assistant pair`. Se rimuovi l’abbinamento, il collegamento viene eliminato.

La guida completa è nel repository: [Per iniziare](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
