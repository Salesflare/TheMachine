---
title: Problemi sul tuo computer
area: troubleshooting
summary: La tua Machine legge i log del computer e ti segnala i problemi reali, spiegandone la causa e come risolverli. Una correzione viene eseguita solo quando tocchi **Fallo**.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 00dbdbaa6b4518f3
---
## Cosa legge

Su Linux con systemd, la tua Machine legge il log della tua sessione utente: i tuoi servizi e i rapporti sugli arresti anomali dei tuoi programmi. Su Omarchy controlla anche Hyprland e la barra. Non legge mai il log dell’intero sistema e non chiede più accessi.

Legge quale servizio si è fermato, come si è concluso e quale programma si è arrestato in modo anomalo. Non legge mai il contenuto delle righe di log, quindi il testo dei log non viene conservato né lascia il tuo computer.

## Cosa considera un problema

Un servizio che continua a riavviarsi, uno che non riesce a partire più volte in un giorno o resta fermo, uno che esaurisce la memoria e un programma che si arresta in modo anomalo. Su Omarchy, anche un arresto anomalo di Hyprland o della barra e gli errori nelle impostazioni di Hyprland.

Un singolo riavvio o un singolo avvio non riuscito sono normali e non generano notifiche. Lo stesso vale per un servizio che ha avuto qualche problema, ma poi è tornato a funzionare, come uno che si è interrotto insieme alla rete e ha ripreso a funzionare, e per un servizio non riuscito che nessuno prova ad avviare: uno non abilitato e che nessun altro servizio o timer avvia.

I browser controllati da test e agenti (headless, Playwright, Puppeteer, CI) non generano notifiche. Lo stesso vale per un programma che si ferma mentre il suo servizio viene arrestato o riavviato. Anche le esecuzioni di sviluppo non generano notifiche: quelle avviate da un agente di programmazione, i test e i programmi eseguiti da una cartella temporanea o di cache. Se un programma si arresta in modo anomalo più volte, crea una sola attività che indica quante volte è successo e quando.

Uno script viene indicato con il suo nome, come backup.py, non con python3 o node. Un servizio eseguito dalla tua Machine per una delle tue connessioni viene indicato con il nome della connessione, come Signal.

## Cosa ricevi

Un’attività che spiega in parole semplici cosa è successo, perché è importante e cosa puoi fare. I comandi che spiegano il motivo sono sotto **Mostra altro**, tranne nel caso di un servizio che continua a riavviarsi: la sua chat lo verifica per te. Chiedi nella chat e The Machine se ne occuperà. Qualsiasi modifica aspetta la tua conferma, come quando tocchi **Fallo**.

Quando c’è una correzione sicura, l’attività include **Fallo**. Se un tuo servizio resta fermo, lo riavvia; su Omarchy, riavvia anche la barra. **Fallo** esegue solo quel comando e il risultato appare nella chat dell’attività. Non interviene mai sui servizi di The Machine né su OpenClaw Gateway.

Lo stesso problema genera al massimo un’attività ogni due settimane, e mai mentre la relativa attività è ancora aperta. Al massimo due nuove attività al giorno. Un’attività relativa a un servizio fermo si chiude da sola quando il servizio riprende a funzionare o il problema viene risolto. Un’attività relativa a un servizio che ha continuato a non funzionare o a riavviarsi si chiude da sola quando il servizio funziona senza problemi da 30 minuti, a meno che tu non stia scrivendo nella chat.

## Nel terminale

`assistant doctor` elenca gli stessi problemi dell’ultimo giorno.

## Altri computer

Su macOS, Windows e sui computer senza systemd, non legge nulla e lo indica in `assistant doctor`.

Su una Machine ospitata, ci occupiamo noi di mantenere il server in funzione: i relativi problemi vengono segnalati al team di The Machine, non a te sotto forma di attività.

## Disattivare

Imposta `"computer_logs": false` in config.json e riavvia il servizio.
