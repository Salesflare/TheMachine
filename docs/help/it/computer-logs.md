---
title: Problemi sul tuo computer
area: troubleshooting
summary: La tua Machine legge i registri del computer e ti segnala i problemi reali, spiegandone la causa e come risolverli. Una correzione viene eseguita solo quando tocchi **Fallo**.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: aa3804300707a8ae
---
## Cosa legge

Su Linux con systemd, la tua Machine legge il registro della tua sessione utente: i tuoi servizi e i rapporti sugli arresti anomali dei tuoi programmi. Su Omarchy controlla anche Hyprland e la barra. Non legge mai il registro dell’intero sistema e non chiede mai autorizzazioni aggiuntive.

Legge quale servizio si è arrestato, come è terminato e quale programma ha avuto un arresto anomalo. Non legge mai il contenuto delle righe del registro, quindi nessun testo dei registri viene conservato o esce dal computer.

## Cosa viene considerato un problema

Un servizio che continua a riavviarsi, che non riesce ad avviarsi più volte in un giorno o che resta fermo, un servizio che esaurisce la memoria e un programma che ha un arresto anomalo. Su Omarchy, anche un arresto anomalo di Hyprland o della barra e gli errori nelle impostazioni di Hyprland.

Un singolo riavvio o un singolo avvio non riuscito sono normali e non generano notifiche. Lo stesso vale per un servizio che non è riuscito ad avviarsi qualche volta, ma poi ha ripreso a funzionare correttamente, per esempio dopo un’interruzione della rete, e per un servizio che non è riuscito ad avviarsi ma che nessuno cerca di avviare: non è abilitato e nessun altro servizio o timer lo avvia.

Un’attività avviata solo da un timer non è ferma mentre aspetta la prossima esecuzione pianificata. Viene creata un’attività se non riesce ad avviarsi due volte di seguito o tre volte in un giorno. Una successiva esecuzione riuscita chiude l’attività anche se il processo è inattivo tra un’esecuzione e l’altra.

I browser controllati da test e agenti (headless, Playwright, Puppeteer, CI) non generano notifiche. Lo stesso vale per un programma che si arresta mentre il relativo servizio viene fermato o riavviato. Anche le esecuzioni di sviluppo non generano notifiche: ciò che esegue un agente di programmazione, i test e i programmi avviati da una cartella temporanea o di cache. Se un programma continua ad avere arresti anomali, viene creata una sola attività che indica quante volte e quando è successo.

Uno script viene indicato con il suo nome, per esempio machine/backup/core.py, non con python3 o node. Un servizio avviato dalla tua Machine per una delle tue connessioni viene indicato con il nome della connessione, per esempio Signal.

## Cosa ricevi

Un’attività che spiega in parole semplici cos’è successo, perché è importante e cosa puoi fare. I comandi che mostrano la causa si trovano in **Mostra altro**, tranne nel caso di un servizio che continua a riavviarsi: la chat dell’attività esamina il problema per te. Chiedi nella chat e The Machine lo esaminerà. Qualsiasi modifica resta in attesa della tua conferma, come quando tocchi **Fallo**.

Se c’è una correzione sicura, l’attività include **Fallo**. Per un tuo servizio che resta fermo, lo avvia di nuovo. Su Omarchy, riavvia anche la barra. **Fallo** esegue solo quel comando e il risultato appare nella chat dell’attività. Non interviene mai sui servizi di The Machine né su un OpenClaw Gateway, se ne hai uno.

Lo stesso problema genera al massimo un’attività ogni due settimane e mai mentre la relativa attività è ancora aperta. Vengono create al massimo due nuove attività al giorno. Un’attività relativa a un servizio fermo si chiude al successivo controllo dello stato di Machine, una volta che il servizio riprende a funzionare o viene rimosso.

Per un servizio che continua a funzionare, un’attività relativa a errori o riavvii passati si chiude quando il servizio ha funzionato correttamente per almeno 30 minuti. Un’attività relativa a errori passati resta aperta mentre si usa la sua chat.

## In un terminale

`assistant doctor` elenca gli stessi problemi dell’ultimo giorno.

## Altri computer

Su macOS, Windows e computer senza systemd, non legge nulla e lo indica in `assistant doctor`.

Su una Machine ospitata, ci occupiamo noi di tenere in funzione il server: i suoi problemi vengono segnalati al team di The Machine, non a te sotto forma di attività.

## Disattivare

Imposta `"computer_logs": false` in config.json e riavvia il servizio.
