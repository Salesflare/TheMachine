---
title: Problemi del computer
area: troubleshooting
summary: La tua Machine legge i log del computer e ti segnala i problemi reali, con la causa e una soluzione. Una correzione viene eseguita solo quando selezioni **Fallo**.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 4db69f6f57a21bea
---
## Cosa legge

Su Linux con systemd, la tua Machine legge il log della tua sessione utente: i tuoi servizi e i rapporti di arresto anomalo dei tuoi programmi. Su Omarchy controlla anche Hyprland e la barra. Non legge mai il log dell’intero sistema e non chiede mai autorizzazioni aggiuntive.

Legge quale servizio si è interrotto, come è terminato e quale programma ha avuto un arresto anomalo. Non legge mai il contenuto delle righe di log, quindi nessun testo dei log viene conservato o esce dal tuo computer.

## Cosa viene considerato un problema

Un servizio che continua a riavviarsi, che si è interrotto più volte in un giorno o che resta fermo, uno che ha esaurito la memoria e un programma che ha avuto un arresto anomalo. Su Omarchy, anche un arresto anomalo di Hyprland o della barra e gli errori nelle impostazioni di Hyprland.

Un singolo riavvio o un singolo errore di esecuzione sono normali e non generano notifiche. Lo stesso vale per un servizio che si è interrotto qualche volta o ha esaurito la memoria, ma poi ha ripreso a funzionare, per esempio dopo un’interruzione della rete, e per un servizio che non funziona ma che nessuno prova ad avviare: uno non abilitato e che nessun altro servizio o timer avvia.

Un processo avviato solo da un timer non viene considerato fermo mentre aspetta la prossima esecuzione programmata. Viene creata un’attività se non riesce per due volte di fila o tre volte in un giorno. Una successiva esecuzione riuscita chiude l’attività, anche se il processo non è attivo tra un’esecuzione e l’altra.

I browser controllati da test e agenti (headless, Playwright, Puppeteer, CI) non generano notifiche. Lo stesso vale per un programma che si interrompe mentre il suo servizio viene arrestato o riavviato. Non generano notifiche nemmeno le esecuzioni di sviluppo: ciò che esegue un agente di programmazione, i test e i programmi avviati da una cartella temporanea o di cache. Se un programma ha arresti anomali ripetuti, viene creata una sola attività che indica quante volte è successo e quando.

Uno script viene indicato con il suo nome, per esempio machine/backup/core.py, non con python3 o node. Un servizio eseguito dalla tua Machine per una delle tue connessioni viene indicato con il nome della connessione, per esempio Signal.

## Cosa ricevi

Un’attività che spiega in parole semplici cosa è successo, perché è importante e cosa puoi fare. I comandi che spiegano il motivo sono in **Mostra altro**, tranne per un servizio che continua a riavviarsi: la chat dell’attività analizza il problema per te. Chiedi nella chat e The Machine se ne occupa. Ogni modifica resta in attesa della tua conferma, come con **Fallo**.

Quando c’è una soluzione sicura, l’attività include **Fallo**. Se un tuo servizio resta fermo, lo riavvia; su Omarchy, riavvia la barra. **Fallo** esegue solo quel comando e il risultato appare nella chat dell’attività. Non interviene mai sui servizi di The Machine né su un OpenClaw Gateway, se ne hai uno.

Spiega il motivo con **Non serve** e la preferenza vale anche per la prossima volta: «non creare un’attività quando non posso farci niente» evita che quel tipo di problema generi notifiche, per quel servizio o per tutti, in base a ciò che intendi. Se il problema persiste, l’attività viene comunque mostrata, a meno che tu non dica di non volerlo. **Apprendimento** mostra cosa è stato memorizzato; se lo dimentichi da lì, queste attività ricompaiono.

Lo stesso problema genera al massimo un’attività ogni due settimane e mai mentre la relativa attività è ancora aperta. Vengono create al massimo due nuove attività al giorno. Un’attività relativa a un servizio fermo si chiude al successivo controllo dello stato della tua Machine, quando il servizio riparte o l’errore viene cancellato.

Per un servizio che continua a funzionare, un’attività relativa a errori precedenti, riavvii o problemi di memoria si chiude quando il servizio ha funzionato senza problemi per almeno 30 minuti. Un’attività relativa a errori precedenti resta aperta finché la sua chat è in uso.

## Nel terminale

`assistant doctor` elenca gli stessi problemi dell’ultimo giorno.

## Altri computer

Su macOS, Windows e sui computer senza systemd, non legge nulla e lo indica in `assistant doctor`.

Su una Machine ospitata, il server è sotto la nostra responsabilità: i suoi problemi vengono segnalati al team di The Machine, non a te come attività.

## Disattivare

Imposta `"computer_logs": false` in config.json e riavvia il servizio.
