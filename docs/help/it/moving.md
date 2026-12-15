---
title: Sposta su un altro computer
area: getting-started
summary: Esporta tutto ciò che la tua Machine sa in un unico file cifrato e importalo su un’altra Machine, ospitata o installata sul tuo computer.
covers: moving
code: moving.py, cli.py, machine/app/export.py
site: Export everything, Delete it now, Download
order: 5
translated: a9df0f9bde9829fa
---
Tutto ciò che la tua Machine impara ti appartiene: messaggi, attività, bozze, Graph, ricordi e skill. Trasferisci tutto su un’altra Machine o conservane una copia.

## Esportazione

Sul tuo computer:

1. In **Impostazioni** › **Generale** › **Esporta**, premi **Esporta** accanto a Tutto.
2. Se vuoi, scegli una frase segreta. Se non ne scegli una, riceverai un codice di esportazione diviso in nove gruppi di quattro caratteri. Annotalo: ti servirà per l’importazione.
3. Se vuoi, attiva **Includi chiavi e token** (serve una frase segreta), così non dovrai collegare di nuovo le tue fonti.
4. Premi **Avvia esportazione**, poi **Scarica**. Il file viene eliminato dopo 24 ore o subito se premi **Elimina**.

Su una Machine ospitata, premendo **Esporta** accanto a Tutto si apre la pagina del tuo account. Premi **Esporta tutto**, poi **Scarica**. La tua Machine elimina il file dopo 24 ore o subito se premi **Elimina ora**.

Il file è sempre cifrato. In Impostazioni trovi l’elenco di ciò che contiene e di ciò che non contiene. Dovrai accedere di nuovo sull’altra Machine agli account Google e Microsoft collegati tramite il nostro accesso ospitato.

## Importazione

1. In **Impostazioni** › **Generale** › **Esporta**, premi **Scegli file** accanto a Importa e seleziona l’esportazione.
2. Inserisci la frase segreta o il codice di esportazione, poi premi **Apri**. The Machine verifica prima l’intero file.
3. Se la Machine è ospitata, premi **Importa ora**. Sul tuo computer, premi **Sostituisci con questa esportazione**, poi **Sostituisci**. The Machine si riavvia con il file in pochi minuti e in Impostazioni compare **Importata**.

Puoi ancora aprire le esportazioni meno recenti con il codice o la frase segreta originali. L’importazione sostituisce ciò che è presente sulla Machine, dopo averne conservato una copia. Non viene inviato nulla automaticamente: gli invii in coda aspettano il tuo intervento.

Se Impostazioni non riesce a riavviare The Machine sul tuo computer, mostra i comandi da eseguire.

Su un nuovo computer, [installa The Machine](self-hosted-setup.md) prima di tutto. Poi annulla il tuo piano ospitato se non ti serve più: consulta [Annullare o eliminare](cancel-and-delete.md).
