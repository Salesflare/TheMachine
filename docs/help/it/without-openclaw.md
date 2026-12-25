---
title: Smetti di usare OpenClaw sul tuo computer
area: getting-started
summary: Lascia che la tua Machine, installata con OpenClaw, svolga il lavoro da sola usando il modello e le chiavi che hai già.
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
translated: 1864c8da1cd1258d
---
Per una Machine installata con OpenClaw su un computer tuo. Può svolgere tutto il lavoro da sola e non devi configurare di nuovo nulla. OpenClaw resta tuo: la sua IA, le chiavi, gli strumenti, le chat e i file restano come sono. Si disattiva solo il plugin di The Machine su quel computer.

## Se usi OpenClaw e vuoi che The Machine lavori senza OpenClaw

1. In un terminale, esegui `assistant openclaw unused`. Per ora non cambia nulla: mostra cosa viene trasferito, cosa no e cosa funzionerà in modo più limitato.
2. Se ti chiede di accedere, esegui `assistant openclaw sign-ins` e apri il link. Per usare un **Piano ChatGPT**, devi accedere a The Machine e attivare **Anche per il lavoro che svolge da sola**. Un **Piano Claude** si attiva tramite Claude Code su quel computer.
3. L'elenco ti va bene? Esegui `assistant openclaw unused --yes`. Prima, la tua Machine ti farà una breve domanda per ogni chiave e indirizzo. Se uno non risponde, continuerà a usare OpenClaw e ti dirà perché.

Un modello che interviene solo se quello principale non funziona e a cui qui non hai effettuato l'accesso resta escluso. L'elenco lo indica.

Da quel momento puoi scegliere l'IA in **Impostazioni**, **Modello**. Le modifiche che apporti a OpenClaw non valgono più per The Machine.

Conserva la cartella di OpenClaw, `~/.openclaw`. Le note e gli skill della tua assistente, le sue regole per gli strumenti e i server degli strumenti restano lì. Il programma OpenClaw potrebbe smettere di funzionare. Se la cartella non è presente, la dashboard ti dirà cosa manca.

Per tornare indietro, avvia OpenClaw e poi esegui `assistant openclaw back`. Il plugin di The Machine verrà riattivato su quel computer. Se la tua Machine non si avvia in questo modo, continuerà a funzionare senza OpenClaw come prima. Altrimenti, tornerà a usare le impostazioni di OpenClaw ed eliminerà la propria copia delle chiavi, incluse quelle che hai aggiunto in The Machine nel frattempo.
