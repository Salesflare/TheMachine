---
title: Esegui The Machine sul tuo computer
area: getting-started
summary: Installa l’app open source su Linux, macOS o Windows. Gratis, con il tuo modello e i tuoi dati.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 967e37b77aedb893
---
Usa The Machine gratis sul tuo computer. È open source (AGPL) e i tuoi dati restano con te. Per installarla serve il terminale, ma per collegare gli account no.

## Requisiti

- OpenClaw 2026.11.10 o versione successiva, l’agente open source su cui si basa The Machine. Il programma di installazione può installarlo.
- Python 3.12 o versione successiva e Node.js 24 (24.22.1 o versione successiva) oppure 26.12.1 o versione successiva, non la 25.
- Tailscale, per raggiungere la dashboard dal telefono.
- Un normale account utente, non root.

## Installazione

Su Linux o macOS (macOS è in beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Su Windows (beta), l’app viene eseguita in WSL2. In PowerShell, esegui `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. Configura WSL2 con Ubuntu e tutto ciò che serve all’app, poi esegue `./install.sh`.

Il programma di installazione trova i tuoi account, li collega uno alla volta e mostra un’anteprima dell’ultima settimana prima di attivare qualsiasi cosa.

## Dopo l’installazione

- Collega la posta: in cima ad **Attività**, seleziona **Gmail** (o **Outlook**), poi **Abbina questa Machine** per associarla al tuo account. Se non hai un account, trovi **Usa la tua app** subito sotto.
- Poi seleziona **Accedi con Google** (o **Accedi con Microsoft** per Outlook). La posta e il calendario si collegano insieme.
- Per le altre fonti, vai su **Connessioni** e poi scegli il tipo di fonte. Per usare il tuo client Google o la tua app Entra, esegui `assistant connect` in un terminale.
- Controlla che sia tutto a posto con `assistant doctor`. Il comando mostra come risolvere ogni problema.
- Installa la versione firmata più recente e si aggiorna ogni notte, usando solo versioni firmate, quando non è in esecuzione nulla. Su Linux e Windows usa un timer di sistema, mentre su Mac usa un processo in background. Se il Mac è rimasto in stop durante la notte, l’aggiornamento avviene al risveglio. Se un aggiornamento non riesce o la tua Machine non è aggiornata da una settimana, un’attività te lo segnala. Per aggiornarla manualmente, imposta `"auto_update": false` in config.json e riesegui `./install.sh`.
- Abbina la Machine al tuo account e l’app per telefono la aprirà dopo l’accesso. Se rimuovi l’abbinamento, il collegamento viene eliminato.

La guida completa è nel repository: [Per iniziare](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
