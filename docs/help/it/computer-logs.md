---
title: Problemi sul tuo computer
area: troubleshooting
summary: La tua Machine legge i log del proprio computer e ti segnala i problemi reali, spiegandone la causa e come risolverli. Una correzione viene eseguita solo quando tocchi **Fallo**.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 527cddec92cef746
---
## Cosa legge

Su Linux con systemd, la tua Machine legge il log della tua sessione utente: i tuoi servizi e i report degli arresti anomali dei tuoi programmi. Su Omarchy controlla anche Hyprland e la barra. Non legge mai il log dell’intero sistema e non chiede mai autorizzazioni aggiuntive.

Legge quale servizio si è fermato, come si è concluso e quale programma si è bloccato. Non legge mai il contenuto delle righe di log, quindi nessun testo dei log viene conservato o lascia il tuo computer.

## Cosa viene considerato un problema

Un servizio che continua a riavviarsi, che non riesce più volte nell’arco di un giorno o resta fermo, che esaurisce la memoria, e un programma che si blocca. Su Omarchy, anche un arresto anomalo di Hyprland o della barra e gli errori nelle impostazioni di Hyprland.

Un singolo riavvio o un singolo tentativo non riuscito sono normali e non generano avvisi. Lo stesso vale per un servizio che non riesce alcune volte, ma poi riprende a funzionare, e per un servizio non riuscito che nessuno cerca di avviare: uno che non è abilitato e che nessun altro servizio o timer avvia.

I browser controllati da test e agenti (headless, Playwright, Puppeteer, CI) non generano avvisi. Lo stesso vale per un programma che si ferma mentre il suo servizio viene arrestato o riavviato. Anche le esecuzioni di sviluppo non generano avvisi: ciò che esegue un agente di programmazione, i test e i programmi avviati da una cartella temporanea o di cache. Se un programma si blocca ripetutamente, viene creata una sola attività che indica quante volte è successo e quando.

Uno script viene indicato con il proprio nome, ad esempio backup.py, non con python3 o node. Un servizio che la tua Machine esegue per una delle tue connessioni viene indicato con il nome della connessione, ad esempio Signal.

## Cosa ricevi

Un’attività che spiega in modo semplice cosa è successo, perché è importante e cosa puoi fare. I comandi che mostrano la causa sono disponibili in **Mostra altro**, tranne nel caso di un servizio che continua a riavviarsi: la sua chat se ne occupa per te. Fai una domanda nella chat e The Machine indagherà. Qualsiasi modifica attenda la tua conferma, come quando tocchi **Fallo**.

Quando c’è una correzione sicura, l’attività include **Fallo**. Se un tuo servizio resta fermo, lo riavvia; su Omarchy, riavvia anche la barra. **Fallo** esegue solo quel comando e il risultato appare nella chat dell’attività. Non modifica mai i servizi di The Machine né OpenClaw Gateway.

Lo stesso problema genera al massimo un’attività ogni due settimane, e mai mentre la relativa attività è ancora aperta. Vengono create al massimo due nuove attività al giorno. Un’attività relativa a un servizio fermo si chiude automaticamente quando il servizio riprende a funzionare o il problema viene risolto.

## Nel terminale

`assistant doctor` elenca gli stessi problemi dell’ultimo giorno.

## Altri computer

Su macOS, Windows e computer senza systemd, non legge nulla e lo indica in `assistant doctor`.

Su una Machine ospitata, spetta a noi mantenere il server in funzione: i suoi problemi vengono segnalati al team di The Machine, non a te sotto forma di attività.

## Disattivare

Imposta `"computer_logs": false` in config.json e riavvia il servizio.
