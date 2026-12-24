---
title: Problemi sul tuo computer
area: troubleshooting
summary: La tua Machine legge i log del proprio computer e ti segnala i problemi reali, spiegandone la causa e come risolverli. Una correzione viene eseguita solo quando tocchi **Fallo**.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 7a1bf9b097359e17
---
## Cosa legge

Su Linux con systemd, la tua Machine legge i log della tua sessione utente: i tuoi servizi e i rapporti di arresto anomalo dei tuoi programmi. Su Omarchy controlla anche Hyprland e la barra. Non legge mai i log dell’intero sistema e non chiede mai autorizzazioni aggiuntive.

Legge quale servizio si è fermato, come si è concluso e quale programma si è arrestato in modo anomalo. Non legge mai il contenuto delle righe dei log, quindi il testo dei log non viene conservato né inviato fuori dal computer.

## Cosa viene considerato un problema

Un servizio che continua a riavviarsi, che non è riuscito ad avviarsi più volte in un giorno o che rimane fermo, un servizio che ha esaurito la memoria e un programma che si è arrestato in modo anomalo. Su Omarchy, anche un arresto anomalo di Hyprland o della barra e gli errori nelle impostazioni di Hyprland.

Un singolo riavvio o un singolo avvio non riuscito sono normali e non generano segnalazioni. Lo stesso vale per un servizio che non è riuscito ad avviarsi qualche volta, ma poi ha ripreso a funzionare correttamente, per esempio dopo un’interruzione della rete, e per un servizio non riuscito che nessuno tenta di avviare: un servizio non abilitato e che nessun altro servizio o timer avvia.

Un’attività avviata solo da un timer non è considerata ferma mentre attende il successivo avvio programmato. Viene creata un’attività se non riesce ad avviarsi due volte di seguito o tre volte in un giorno. Un avvio successivo riuscito chiude l’attività, anche se l’attività non è attiva tra un avvio e l’altro.

I browser controllati da test e agenti (headless, Playwright, Puppeteer, CI) non generano segnalazioni. Lo stesso vale per un programma che si arresta mentre il suo servizio viene fermato o riavviato. Non vengono segnalate nemmeno le esecuzioni di sviluppo: ciò che esegue un agente di programmazione, i test e i programmi avviati da una cartella temporanea o di cache. Se un programma si arresta in modo anomalo ripetutamente, viene creata un’unica attività che indica quante volte è successo e quando.

Uno script viene indicato con il proprio nome, per esempio machine/backup/core.py, non con python3 o node. Un servizio che la tua Machine esegue per una delle tue connessioni prende il nome da essa, per esempio Signal.

## Cosa ricevi

Un’attività che spiega in parole semplici cosa è successo, perché è importante e cosa puoi fare. I comandi che mostrano il motivo si trovano sotto **Mostra altro**, tranne nel caso di un servizio che continua a riavviarsi: in quel caso la chat esamina il problema per te. Chiedi nella chat del servizio e The Machine lo esaminerà. Qualsiasi modifica resta in attesa della tua conferma, come con **Fallo**.

Quando c’è una correzione sicura, l’attività include **Fallo**. Se un tuo servizio rimane fermo, lo riavvia; su Omarchy ripristina anche la barra. **Fallo** esegue solo quel comando e il risultato appare nella chat dell’attività. Non interviene mai sui servizi di The Machine né su OpenClaw Gateway.

Lo stesso problema genera al massimo un’attività ogni due settimane, e mai mentre la relativa attività è ancora aperta. Vengono create al massimo due nuove attività al giorno. Un’attività relativa a un servizio fermo si chiude al successivo controllo dello stato della Machine, quando il servizio riprende a funzionare o viene rimosso.

Per un servizio che continua a funzionare, un’attività relativa a errori o riavvii precedenti si chiude quando il servizio ha funzionato correttamente per almeno 30 minuti. Un’attività relativa a errori precedenti resta aperta mentre la sua chat è in uso.

## In un terminale

`assistant doctor` elenca gli stessi problemi dell’ultimo giorno.

## Altri computer

Su macOS, Windows e sui computer senza systemd, la tua Machine non legge nulla e lo indica in `assistant doctor`.

Su una Machine ospitata, il server è a carico nostro: i suoi problemi vengono segnalati al team di The Machine, non a te sotto forma di attività.

## Disattivare

Imposta `"computer_logs": false` in config.json e riavvia il servizio.
