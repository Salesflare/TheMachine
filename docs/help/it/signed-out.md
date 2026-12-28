---
title: Disconnessione da un sito
area: troubleshooting
summary: LinkedIn o X hanno disconnesso la tua Machine. Accedi di nuovo, una volta o per tutte.
covers:
code: machine/setup/browser_login.py, machine/setup/login_import.py, dashboard.html, dashboard/connections-signin.js, dashboard/connections-logins.js, dashboard/connections-login-import.js
order: 2
translated: 2ba766b04ed62988
---
I siti come LinkedIn e X si aprono nel browser della tua Machine. A volte un sito la disconnette.

## Accedi di nuovo

**Connessioni** e l’inizio delle tue attività indicano che la tua Machine è stata disconnessa. Seleziona **Accedi qui** e accedi nella piccola finestra sulla dashboard.

Seleziona **Salva per la prossima volta** per accedere di nuovo con un tocco se succede ancora. La password resta cifrata sulla tua Machine e l’IA non la vede mai. Se hai più account sullo stesso sito, **Salva come** assegna un nome a questo account (Lavoro, Personale) e la finestra di dialogo ti chiede quale usare quando l’attività non specifica quale.

## Password e codici

Inserisci tu le password. Anche i codici di verifica in due passaggi li inserisci tu.

Gli accessi salvati si trovano in **Connessioni**, **Accessi**. **Dimentica** rimuove un accesso. **Importa** importa gli accessi da un gestore di password, tramite la sua pagina di esportazione nel browser della tua Machine o un file di esportazione.

## Se il sito rifiuta l’accesso o chiede una verifica antrobot

LinkedIn, X e i siti che usano una verifica Cloudflare spesso rifiutano gli accessi da un browser nel cloud. Su una Machine ospitata, a quel punto compare **Accedi dalla tua connessione di casa**. Si apre la pagina di configurazione, dove il browser della tua Machine può collegarsi a Internet tramite la tua connessione di casa con Tailscale oppure tramite un tuo proxy. Poi accedi di nuovo.

Sul tuo computer non serve: il suo browser è già sulla rete di casa.
