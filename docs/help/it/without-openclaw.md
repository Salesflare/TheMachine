---
title: Smetti di usare OpenClaw sul tuo computer
area: getting-started
summary: Lascia che una Machine installata con OpenClaw lavori da sola, usando il modello e le chiavi che hai già.
covers: self-hosted
code: machine/openclaw_switch.py, machine/engine/own_move.py
order: 4
translated: 0a4865302cf20872
---
Per una Machine installata con OpenClaw su un computer di tua proprietà. Può svolgere tutto il lavoro da sola, senza che tu debba configurare di nuovo nulla. OpenClaw resta tuo: la sua IA, le chiavi, gli strumenti, le chat e i file restano come sono. Si disattiva solo il plugin di The Machine e ne viene installato uno piccolo, che continua a tenere le chiavi fuori dalle chat salvate. Non vuoi farlo? Aggiungi `--without-key-guard` al passaggio 3.

## Se usi OpenClaw e vuoi che The Machine lavori senza di lui

1. In un terminale, esegui `assistant openclaw unused`. Per ora non cambia nulla: mostra cosa viene mantenuto, cosa no e cosa funziona peggio.
2. Se ti chiede di accedere, esegui `assistant openclaw sign-ins` e apri il link. Un **Piano ChatGPT** richiede l’accesso a The Machine, con **Anche per il lavoro che svolge da sola** attivata. Per usare un **Piano Claude**, accedi tramite Claude Code su quel computer.
3. La lista ti va bene? Esegui `assistant openclaw unused --yes`. Prima, la tua Machine ti farà una breve domanda per ogni chiave e indirizzo. Se non riceve risposta, continuerà a usare OpenClaw e ti dirà perché.

Un modello che interviene solo se quello principale non funziona e a cui non hai effettuato l’accesso qui, resta in secondo piano. La lista lo indica.

Da quel momento scegli l’IA in **Impostazioni**, **Modello**. Le modifiche che fai in OpenClaw non valgono più per The Machine.

Conserva la cartella di OpenClaw, `~/.openclaw`. Le note e gli skill della tua assistente, le regole per gli strumenti e i server degli strumenti restano lì. Il programma OpenClaw potrebbe interrompersi. Se la cartella non c’è, la dashboard ti dirà cosa manca.

Per tornare indietro, avvia OpenClaw, poi esegui `assistant openclaw back`. Il plugin di The Machine verrà riattivato. Se la tua Machine non si avvia così, continuerà a funzionare senza OpenClaw come prima. Altrimenti, userà di nuovo le impostazioni di OpenClaw ed eliminerà la propria copia delle chiavi, comprese quelle che hai aggiunto in The Machine nel frattempo.
