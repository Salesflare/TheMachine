---
title: Esegui The Machine sul tuo computer
area: getting-started
summary: Installa l’app open source su Linux, macOS o Windows. Gratis, con il tuo modello e i tuoi dati.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 7c700fa3ff9a84aa
---
Esegui The Machine gratuitamente sul tuo computer. È open source (AGPL) e i tuoi dati restano tuoi. Per installarla serve il terminale. Per collegare i tuoi account, no.

## Requisiti

- OpenClaw 2026.11.10 o versioni successive, l’agente open source su cui si basa The Machine. L’installer si offre di installarlo.
- Python 3.12 o versioni successive e Node.js 24 (24.22.1 o versioni successive) oppure 26.12.1 o versioni successive, non la versione 25.
- Tailscale, per accedere alla dashboard dal telefono.
- Un normale account utente, non root.

## Installazione

Su Linux o macOS (macOS è in beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Su Windows (beta), viene eseguito all’interno di WSL2. In PowerShell, esegui `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. Configura WSL2 con Ubuntu e tutto ciò che serve all’app, poi esegue `./install.sh`.

Hai già effettuato l’accesso a Claude Code su quel computer con un piano Claude a pagamento? L’installer ti chiede se la tua Machine può usarlo, così non devi accedere di nuovo a un modello.

L’installer individua i tuoi account, li collega uno alla volta e mostra un’anteprima dell’ultima settimana prima di attivare qualsiasi funzione.

## Dopo l’installazione

- Collega la posta: in alto in **Attività**, seleziona **Gmail** (o **Outlook**), poi **Abbina questa Machine** per abbinarla al tuo account. Se non hai un account, subito sotto trovi **Usa la tua app**.
- Poi seleziona **Accedi con Google** (o **Accedi con Microsoft** per Outlook). Posta e calendario si collegano insieme.
- Altre fonti: **Connessioni**, poi il tipo di fonte. Per usare un tuo client Google o una tua app Entra, esegui `assistant connect` nel terminale.
- Verifica tutto con `assistant doctor`. Mostra una soluzione per ogni problema.
- Installa la versione firmata più recente e si aggiorna ogni notte solo con versioni firmate, quando non è in esecuzione nulla. Su Linux e Windows si tratta di un timer di sistema, su Mac di un processo in background. Se il Mac è rimasto in sospensione durante la notte, si aggiorna al risveglio. Se un aggiornamento non riesce o la tua Machine non è aggiornata da una settimana, te lo segnala un’attività. Per aggiornare manualmente, imposta `"auto_update": false` in config.json e riesegui `./install.sh`.
- Abbinala al tuo account e l’app per il telefono la apre quando accedi. L’installer te la propone alla fine; in seguito, esegui `assistant pair`. Per annullare l’abbinamento, esegui `assistant unpair`.

La guida completa è nel repository: [Primi passi](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
