---
title: Esegui The Machine sul tuo computer
area: getting-started
summary: Installa l’app open source su Linux, macOS o Windows. Gratis, con il tuo modello e i tuoi dati.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: c2db05cfc26b8067
---
Esegui The Machine sul tuo computer gratis. È open source (AGPL) e i tuoi dati restano tuoi. Per installarla serve un terminale. Per collegare i tuoi account no.

## Cosa serve

- OpenClaw 2026.11.10 o versioni successive, l’agente open source su cui gira The Machine. L’installer ti offre di installarlo.
- Python 3.12 o versioni successive e Node.js 24 (24.22.1 o versioni successive) oppure 26.12.1 o versioni successive, non la versione 25.
- Tailscale, per accedere alla dashboard dal telefono.
- Un normale account utente, non root.

## Installazione

Su Linux o macOS (macOS è in beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Su Windows (beta), l’app gira all’interno di WSL2. In PowerShell, esegui `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. Configura WSL2 con Ubuntu e tutto il necessario per l’app, poi esegue `./install.sh`.

L’installer trova i tuoi account, li collega uno alla volta e mostra un’anteprima dell’ultima settimana prima di attivare qualsiasi cosa.

## Dopo l’installazione

- Collega la posta: in cima ad **Attività**, premi **Gmail** (o **Outlook**), poi **Abbina questa Machine** per collegarla al tuo account. Se non hai un account, trovi **Usa la tua app** subito sotto.
- Poi premi **Accedi con Google** (oppure **Accedi con Microsoft** per Outlook). Posta e calendario si collegano insieme.
- Per le altre fonti, vai su **Connessioni**, poi seleziona il tipo di fonte. Per usare il tuo client Google o la tua app Entra: esegui `assistant connect` nel terminale.
- Controlla tutto con `assistant doctor`. Stampa una soluzione per ogni problema.
- L’installer installa la versione firmata più recente. Anche gli aggiornamenti vengono distribuiti come versioni firmate.
- Abbina la Machine al tuo account: dopo aver effettuato l’accesso, l’app per il telefono la apre. Se annulli l’abbinamento, il collegamento viene rimosso.

La guida completa è nel repository: [Guida introduttiva](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
