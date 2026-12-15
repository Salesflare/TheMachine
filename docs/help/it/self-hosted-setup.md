---
title: Esegui The Machine sul tuo computer
area: getting-started
summary: Installa l’app open source su Linux, macOS o Windows. Gratis, con il tuo modello e i tuoi dati.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: bc683adafc7f2551
---
Usa The Machine sul tuo computer gratis. È open source (AGPL) e i tuoi dati restano tuoi. Per installarla serve il terminale. Per collegare i tuoi account, invece, no.

## Requisiti

- OpenClaw 2026.11.10 o versioni successive, l’agente open source su cui si basa The Machine. Il programma di installazione ti propone di installarlo.
- Python 3.12 o versioni successive e Node.js 24 (24.22.1 o versioni successive) oppure 26.12.1 o versioni successive, non la versione 25.
- Tailscale, per accedere alla dashboard dal telefono.
- Un normale account utente, non root.

## Installazione

Su Linux o macOS (macOS è in versione beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Su Windows (beta), l’app viene eseguita in WSL2. In PowerShell, esegui `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. Configura WSL2 con Ubuntu e tutto ciò che serve all’app, poi esegue `./install.sh`.

Hai già effettuato l’accesso a Claude Code e hai un piano Claude a pagamento? Il programma di installazione ti chiede se la tua Machine può usarlo, così non devi accedere di nuovo a un modello.

Il programma di installazione rileva i tuoi account, li collega uno alla volta e mostra un’anteprima della settimana scorsa prima di attivare qualsiasi cosa.

## Dopo l’installazione

- Collega la posta: in cima ad **Attività**, seleziona **Gmail** (o **Outlook**), poi **Abbina questa Machine** per collegarla al tuo account. Se non hai un account, subito sotto trovi **Usa la tua app**.
- Poi seleziona **Accedi con Google** (oppure **Accedi con Microsoft** per Outlook). Posta e calendario si collegano insieme.
- Per le altre fonti: vai su **Connessioni**, poi seleziona il tipo di fonte. Per usare la tua app client Google o Entra: esegui `assistant connect` nel terminale.
- Sul computer su cui è in esecuzione la tua Machine, `assistant open` apre la dashboard senza Tailscale. Dopo una prima installazione, la dashboard si apre automaticamente. Il browser resta connesso per 30 giorni dall’ultimo utilizzo. `assistant open --sign-out` disconnette il browser. Questa funzione non è ancora stata testata su Mac o Windows.
- Controlla che sia tutto a posto con `assistant doctor`. Il comando stampa una soluzione per ogni problema.
- Viene installata la versione firmata più recente. L’app si aggiorna ogni notte, solo con versioni firmate, quando non è in esecuzione nulla. Su Linux e Windows usa un timer di sistema, su Mac un processo in background. Se il Mac è rimasto in stop durante la notte, l’aggiornamento viene eseguito al riavvio. Se un aggiornamento non riesce o la tua Machine non è aggiornata da una settimana, te lo segnala un’attività. Per aggiornare manualmente, invece, imposta `"auto_update": false` in config.json e riesegui `./install.sh`.
- Abbina la Machine al tuo account: dopo l’accesso, l’app per telefono la aprirà. Il programma di installazione te lo propone alla fine. Per farlo in seguito, esegui `assistant pair`. Per annullare l’abbinamento, esegui `assistant unpair`.

La guida completa è nel repository: [Per iniziare](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
