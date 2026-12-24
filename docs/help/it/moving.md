---
title: Trasferire su un altro computer
area: getting-started
summary: Esporta tutto ciò che la tua Machine sa in un unico file crittografato e importalo su un’altra Machine, ospitata o tua.
covers: moving
code: machine/export/moving.py, cli.py, machine/app/export.py
site: Export everything, Download
order: 5
translated: c3f288f04e1779ba
---
Tutto ciò che la tua Machine impara è tuo: messaggi, attività, bozze, Graph, ricordi e skill. Trasferisci tutto su un’altra Machine o conserva una copia.

## Esportare

Sul tuo computer:

1. Vai in **Impostazioni** › **Generale** › **Esporta** e premi **Esporta** accanto a Tutto.
2. Se vuoi, scegli una passphrase. Altrimenti, riceverai un codice di esportazione composto da nove gruppi di quattro caratteri. Annotalo: ti servirà per l’importazione.
3. Se vuoi, attiva **Includi chiavi e token** (serve una passphrase), così non dovrai collegare di nuovo le tue fonti.
4. Premi **Avvia esportazione**, poi **Scarica**. Il file viene eliminato dopo 24 ore oppure subito se premi **Elimina**.

Su una Machine ospitata, la procedura è la stessa. Se è in pausa o è stata terminata, usa **Esporta tutto** nella pagina del tuo account, poi premi **Scarica**.

Il file è sempre crittografato. In Impostazioni trovi l’elenco dei contenuti inclusi e di quelli esclusi. Per gli account Google e Microsoft collegati tramite l’accesso ospitato, dovrai accedere di nuovo sull’altra Machine.

## Importare

1. Vai in **Impostazioni** › **Generale** › **Esporta**, premi **Scegli file** accanto a Importa e seleziona il file di esportazione.
2. Inserisci la passphrase o il codice di esportazione e premi **Apri**. La Machine controlla prima tutto il file.
3. Su una Machine ospitata, premi **Importa ora**. Sul tuo computer, premi **Sostituisci con questa esportazione**, poi **Sostituisci**. La Machine si riavvia con i dati importati nel giro di qualche minuto e in Impostazioni compare **Importata**.

Puoi aprire anche le esportazioni più vecchie usando il codice o la passphrase originali. L’importazione sostituisce i dati attuali della Machine, dopo averne salvato una copia. Non viene inviato nulla automaticamente: gli invii in coda aspettano il tuo intervento.

Se Impostazioni non riesce a riavviare The Machine sul tuo computer, mostra i comandi da eseguire.

Su un nuovo computer, [installa The Machine](self-hosted-setup.md). Poi annulla il piano ospitato se non ti serve più: consulta [Annulla o elimina](cancel-and-delete.md).
