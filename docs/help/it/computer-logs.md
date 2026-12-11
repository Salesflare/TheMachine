---
title: Problemi sul tuo computer
area: troubleshooting
summary: La tua Machine legge i log del computer e ti segnala i problemi reali, spiegandone la causa e come risolverli. Le soluzioni vengono applicate solo quando tocchi **Fallo**.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 66d4ade9c371d949
---
## Cosa legge

Su Linux con systemd, la tua Machine legge i log della tua sessione utente: i tuoi servizi e i rapporti di arresto anomalo dei tuoi programmi. Su Omarchy controlla anche Hyprland e la barra. Non legge mai i log dell’intero sistema e non chiede mai autorizzazioni aggiuntive.

Legge quale servizio si è arrestato, come si è concluso e quale programma si è bloccato. Non legge mai il contenuto delle righe di log, quindi nessun testo dei log viene conservato o esce dal tuo computer.

## Cosa viene considerato un problema

Un servizio che continua a riavviarsi, che non riesce ad avviarsi più volte in un giorno o resta fermo, che esaurisce la memoria, e un programma che si blocca. Su Omarchy, anche un arresto anomalo di Hyprland o della barra, e gli errori nelle impostazioni di Hyprland.

Un singolo riavvio o un singolo avvio non riuscito sono normali e non generano notifiche. Lo stesso vale per un servizio che non è riuscito ad avviarsi qualche volta, ma poi ha ripreso a funzionare, per esempio perché la rete si è interrotta ed è tornata disponibile, e per un servizio non riuscito che nessuno cerca di avviare: uno non abilitato e che nessun altro servizio o timer avvia.

Un’attività avviata solo da un timer non è considerata ferma mentre aspetta la successiva esecuzione programmata. Viene creata un’attività se non riesce ad avviarsi due volte di seguito o tre volte in un giorno. Un’esecuzione successiva riuscita chiude l’attività anche se il processo è inattivo tra un’esecuzione e l’altra.

I browser controllati da test e agenti (headless, Playwright, Puppeteer, CI) non generano notifiche. Lo stesso vale per un programma che si arresta mentre il suo servizio viene fermato o riavviato. Anche le esecuzioni di sviluppo non generano notifiche: quelle avviate da un agente di programmazione, i test e i programmi eseguiti da una cartella temporanea o di cache. Se un programma si blocca più volte, viene creata una sola attività che indica quante volte è successo e quando.

Gli script vengono indicati con il loro nome, per esempio backup.py, e non con python3 o node. Un servizio avviato dalla tua Machine per una delle tue connessioni viene indicato con il nome della connessione, per esempio Signal.

## Cosa ricevi

Un’attività che spiega in parole semplici cos’è successo, perché è importante e cosa puoi fare. I comandi che mostrano il motivo si trovano sotto **Mostra altro**, tranne nel caso di un servizio che continua a riavviarsi: la chat dell’attività lo analizza per te. Fai una domanda nella chat dell’attività e The Machine lo analizzerà. Qualsiasi modifica venga apportata richiede la tua conferma, come con **Fallo**.

Quando c’è una soluzione sicura, l’attività include **Fallo**. Per un tuo servizio che resta fermo, lo riavvia. Su Omarchy, riavvia anche la barra. **Fallo** esegue solo quel comando e il risultato appare nella chat dell’attività. Non interviene mai sui servizi di The Machine né su OpenClaw Gateway.

Lo stesso problema genera al massimo un’attività ogni due settimane, e mai mentre l’attività corrispondente è ancora aperta. Ne vengono create al massimo due nuove al giorno. Un’attività relativa a un servizio fermo si chiude al successivo controllo dello stato della Machine, quando il servizio riprende a funzionare o viene rimosso.

Per un servizio che continua a funzionare, un’attività relativa a errori o riavvii passati si chiude quando il servizio ha funzionato regolarmente per almeno 30 minuti. Un’attività relativa a errori passati resta aperta mentre la sua chat è in uso.

## Nel terminale

`assistant doctor` elenca gli stessi problemi dell’ultimo giorno.

## Altri computer

Su macOS, Windows e computer senza systemd, la Machine non legge nulla e lo indica in `assistant doctor`.

Su una Machine ospitata, ci occupiamo noi di mantenere in funzione il server: i relativi problemi vengono inviati al team di The Machine, non a te sotto forma di attività.

## Disattivare questa funzione

Imposta `"computer_logs": false` in config.json e riavvia il servizio.
