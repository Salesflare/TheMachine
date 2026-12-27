---
title: Smetti di usare OpenClaw sul tuo computer
area: getting-started
summary: Lascia che una Machine installata con OpenClaw lavori da sola, usando il modello e le chiavi che hai già.
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
translated: 302f2173f5888e88
---
Per una Machine installata con OpenClaw su un computer tuo. Può svolgere tutto il lavoro da sola e non devi configurare di nuovo nulla. OpenClaw resta tuo: la sua IA, le chiavi, gli strumenti, le chat e i file restano invariati. Solo il plugin di The Machine viene disattivato lì e ne viene installato uno piccolo che, come prima, tiene le chiavi fuori dalle chat salvate. Non vuoi farlo? Aggiungi `--without-key-guard` al passaggio 3.

## Se usi OpenClaw e vuoi che The Machine funzioni senza

1. In un terminale, esegui `assistant openclaw unused`. Per ora non cambia nulla: mostra cosa viene trasferito, cosa no e cosa funziona in modo diverso.
2. Se ti chiede di accedere, esegui `assistant openclaw sign-ins` e apri il link. Per usare un **Piano ChatGPT** serve accedere a The Machine e attivare **Anche per il lavoro che svolge da sola**. Un **Piano Claude** si attiva tramite Claude Code su quel computer.
3. Ti va bene l’elenco? Esegui `assistant openclaw unused --yes`. Prima, la tua Machine ti pone una breve domanda per ogni chiave e indirizzo. Se qualcosa non risponde, continua a usare OpenClaw e ti spiega perché.

Un modello che interviene solo se quello principale non funziona e a cui non hai effettuato l’accesso qui resta escluso. L’elenco lo indica.

Da quel momento scegli l’IA in **Impostazioni**, **Modello**. Le modifiche che apporti in OpenClaw non si applicano più a The Machine.

Conserva la cartella di OpenClaw, `~/.openclaw`. Le note e le skill della tua assistente, le regole per gli strumenti e i server degli strumenti sono ancora lì. Il programma OpenClaw potrebbe arrestarsi. Se la cartella non c’è, la dashboard ti dice cosa manca.

## Usa The Machine dal tuo OpenClaw

Le chat con OpenClaw non avranno più gli strumenti del plugin di The Machine. Per usare di nuovo The Machine da lì, collegala come IA: vedi «Da OpenClaw» in [Connessioni IA](ai-connections.md).

- Funzionano di nuovo: le tue attività, ciò che The Machine ha imparato, ricordare qualcosa, le routine e modificare una bozza.
- Disponibili solo nella dashboard: dimenticare qualcosa, monitorare una pagina web e segnalare un bug.

## Torna indietro

Per tornare indietro, avvia OpenClaw e poi esegui `assistant openclaw back`. In questo modo il plugin di The Machine si riattiva lì. Se la tua Machine non si avvia in questo modo, continuerà a funzionare senza OpenClaw come prima. Altrimenti, userà di nuovo le impostazioni di OpenClaw ed eliminerà la propria copia delle chiavi, comprese quelle che hai aggiunto in The Machine nel frattempo.
