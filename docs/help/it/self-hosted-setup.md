---
title: Usa la tua Machine sul tuo computer
area: getting-started
summary: Installa l’app open source su Linux, macOS o Windows. È gratis, con il tuo modello e i tuoi dati.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 67902cc4744eeaa7
---
Usa la tua Machine sul tuo computer gratis. È open source (AGPL) e i tuoi dati restano con te. Per installarla serve il terminale. Per collegare i tuoi account, no.

## Requisiti

- OpenClaw 2026.11.10 o versione successiva, l’agente open source su cui gira The Machine. Il programma di installazione offre di installarlo.
- Python 3.12 o versione successiva e Node.js 24 (24.22.1 o versione successiva) oppure 26.12.1 o versione successiva, non la versione 25.
- Tailscale, per raggiungere la tua dashboard dal telefono.
- Un normale account utente, non root.

## Installazione

Su Linux o macOS (macOS è in versione beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Su Windows (beta), l’app gira in WSL2. In PowerShell, esegui `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. Configura WSL2 con Ubuntu e tutto ciò che serve all’app, poi esegue `./install.sh`.

Hai già effettuato l’accesso a Claude Code e hai un piano Claude a pagamento? Il programma di installazione ti chiede se la tua Machine può usarlo, così non dovrai accedere di nuovo a un modello.

Il programma di installazione trova i tuoi account, li collega uno alla volta e mostra un’anteprima della settimana scorsa prima di attivare qualsiasi cosa.

## Dopo l’installazione

- Collega la posta: in cima ad **Attività**, premi **Gmail** (o **Outlook**), poi **Abbina questa Machine** per abbinarla al tuo account. Se non hai un account, subito sotto trovi **Usa la tua app**.
- Poi premi **Accedi con Google** (o **Accedi con Microsoft** per Outlook). La posta e il calendario si collegano insieme.
- Altre fonti: **Connessioni**, poi il tipo di fonte. Per usare il tuo client Google o la tua app Entra: `assistant connect` nel terminale.
- Sul computer su cui gira la tua Machine, `assistant open` apre la dashboard senza Tailscale. Il browser mantiene l’accesso per 30 giorni dall’ultimo utilizzo. `assistant open --sign-out` chiude la sessione. Non è ancora stato testato su Mac o Windows.
- Controlla che sia tutto a posto con `assistant doctor`. Per ogni problema, mostra come risolverlo.
- Installa la versione firmata più recente e si aggiorna ogni notte, solo con versioni firmate, quando non è in esecuzione. Su Linux e Windows usa un timer di sistema, su Mac un processo in background. Se il Mac è rimasto in sospensione durante la notte, si aggiorna al risveglio. Se un aggiornamento non riesce o la tua Machine non è aggiornata da una settimana, te lo segnala con un’attività. Per aggiornare manualmente, imposta `"auto_update": false` in config.json e riesegui `./install.sh`.
- Abbina la tua Machine al tuo account e l’app per telefono la aprirà dopo l’accesso. Il programma di installazione te lo propone alla fine; in seguito, esegui `assistant pair`. Per annullare, esegui `assistant unpair`.

La guida completa è nel repository: [Guida introduttiva](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
