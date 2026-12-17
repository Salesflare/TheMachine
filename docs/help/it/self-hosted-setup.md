---
title: Esegui The Machine sul tuo computer
area: getting-started
summary: Installa l’app open source su Linux, macOS o Windows. È gratis, con il tuo modello e i tuoi dati.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 990ede6740a05957
---
Esegui The Machine gratis sul tuo computer. È open source (AGPL) e i tuoi dati restano con te. Per installarla serve il terminale, ma per collegare i tuoi account no.

## Requisiti

- OpenClaw 2026.11.10 o versioni successive, l’agente open source su cui si basa The Machine. L’installer propone di installarlo.
- Python 3.12 o versioni successive e Node.js 24 (24.22.1 o versioni successive) oppure 26.12.1 o versioni successive, non la versione 25.
- Tailscale, per accedere alla dashboard dal telefono.
- Un normale account utente, non l’utente root.

## Installazione

Su Linux o macOS (macOS è in beta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Su Windows (beta), l’app funziona all’interno di WSL2. In PowerShell, esegui `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex`. Configura WSL2 con Ubuntu e tutto ciò che serve all’app, poi esegue `./install.sh`.

Hai già effettuato l’accesso a Claude Code in quell’ambiente con un piano Claude a pagamento? L’installer ti chiede se la tua Machine può usarlo, così non dovrai accedere di nuovo a un modello.

L’installer individua i tuoi account, li collega uno alla volta e mostra un’anteprima della settimana scorsa prima di attivare qualsiasi cosa.

## Dopo l’installazione

- Collega la posta: in cima ad **Attività**, seleziona **Gmail** (o **Outlook**), poi **Abbina questa Machine** per collegarla al tuo account. Se non hai un account, subito sotto trovi **Usa la tua app**.
- Poi seleziona **Accedi con Google** (oppure **Accedi con Microsoft** per Outlook). Posta e calendario si collegano insieme.
- Se hai saltato l’anteprima, la tua Machine avvia la prima analisi non appena la tua IA supera un breve test e arriva la prima email. **Attività** mostra l’avanzamento e poi ciò che ha letto.
- Per collegare altre origini, vai in **Connessioni** e seleziona il tipo di origine. Per usare un client Google o un’app Entra personali, esegui `assistant connect` in un terminale.
- Sul computer su cui è in esecuzione la tua Machine, `assistant open` apre la dashboard senza Tailscale. Al termine della prima installazione, si apre automaticamente. Il browser mantiene l’accesso per 30 giorni dall’ultimo utilizzo. `assistant open --sign-out` ti disconnette. Non è ancora stato testato su Mac o Windows.
- Controlla che sia tutto a posto con `assistant doctor`. Il comando indica come risolvere ogni problema.
- Installa la versione firmata più recente e si aggiorna ogni notte, solo con versioni firmate e quando non è in esecuzione nulla. Su Linux e Windows usa un timer di sistema, su Mac un processo in background. Se il Mac è rimasto in stop durante la notte, l’aggiornamento avviene al risveglio. Se un aggiornamento non riesce o la tua Machine non è aggiornata da una settimana, compare un’attività. Per aggiornare manualmente, imposta `"auto_update": false` in config.json e riesegui `./install.sh`.
- Abbina la tua Machine al tuo account e l’app per il telefono la aprirà dopo l’accesso. L’installer propone di abbinarla al termine; puoi farlo in seguito eseguendo `assistant pair`. Per annullare, esegui `assistant unpair`.

La guida completa è nel repository: [Per iniziare](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
