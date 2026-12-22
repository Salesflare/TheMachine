---
title: Disconnessione da un sito
area: troubleshooting
summary: LinkedIn o X hanno disconnesso la tua Machine. Accedi di nuovo, solo questa volta o anche per le prossime.
covers:
code: browser_login.py, machine/setup/login_import.py, dashboard.html, dashboard/connections-signin.js, dashboard/connections-logins.js, dashboard/connections-login-import.js
order: 2
translated: 3b7fe95c562e7017
---
La tua Machine usa il proprio browser per leggere siti come LinkedIn e X. A volte un sito la disconnette.

## Accedi di nuovo

In **Connessioni** e in cima alle attività trovi l’avviso che indica che hai effettuato la disconnessione. Seleziona **Accedi qui** e accedi nella piccola finestra che si apre sulla dashboard.

Seleziona **Salva per la prossima volta** per accedere di nuovo con un tocco se ricapita. La password resta criptata sulla tua Machine e l’IA non la vede mai. Se hai più account sullo stesso sito, **Salva come** assegna un nome a questo account (Lavoro, Personale). Se l’attività non specifica quale usare, la finestra di dialogo ti chiede di scegliere.

## Password e codici

Inserisci tu le password. Anche i codici di verifica in due passaggi vanno inseriti da te.

Gli accessi salvati si trovano in **Connessioni**, **Accessi**. **Dimentica** rimuove un accesso. **Importa** li trasferisce da un gestore di password, usando la sua pagina di esportazione nel browser della tua Machine oppure un file di esportazione.

## Se il sito rifiuta l’accesso o chiede una verifica anti-robot

LinkedIn, X e i siti che usano una verifica Cloudflare spesso rifiutano gli accessi da un browser nel cloud. Su una Machine ospitata, nella schermata di accesso compare **Accedi dalla tua connessione di casa**. Si apre la pagina di configurazione, dove il browser della tua Machine può connettersi a Internet tramite la rete di casa, usando Tailscale o un tuo proxy. Poi accedi di nuovo.

Sul tuo computer non serve: il browser è già collegato alla rete di casa.
