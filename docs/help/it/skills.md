---
title: Skill
area: getting-started
summary: Guide che la tua Machine segue. Scrivine una, importala da Claude o ChatGPT oppure cercane una su ClawHub.
covers: learning:skills
code: machine/skills/core.py, dashboard.html
order: 5
translated: abcea988767e59ea
---
Una skill insegna alla tua Machine a svolgere un tipo di compito, per esempio «rispondere a domande sui prezzi». Contiene solo istruzioni: non modifica mai ciò che la tua Machine può fare.

## Scrivi una skill

In **Apprendimento**, **Skill**, premi **Nuova skill** o **Parti da un esempio**. Inserisci **Nome**, **Quando usarla** e **Istruzioni**, poi premi **Salva**.

## Quando viene usata

A ogni attività che prepara, la tua Machine abbina la skill più adatta, senza che tu lo chieda: una con lo stesso nome della bacheca, del progetto o del titolo, per esteso. La abbina anche alle altre skill che hai: quindi segue anche una skill per quel tipo di lavoro, per esempio una risposta in un tipo di conversazione che conosce o un aggiornamento del CRM.

## Esegui una skill da sola

Scegli **Esegui quando…** su una skill e indica cosa la attiva, per esempio «un cliente segnala un bug». Puoi anche impostare una cadenza, per esempio «ogni lunedì alle 9». **Provala** la apre in [Routine](routines.md) e la testa sui tuoi messaggi passati. Da lì, **Prova sul caso più recente** applica la skill a uno dei messaggi e mostra il risultato. Non invia né salva nulla. Puoi testare anche una skill disattivata.

**Aggiungi** la salva come routine che segue sempre questa skill. Le routine leggono e preparano solo bozze: se una skill prevede di inviare o pubblicare qualcosa, si ferma alla bozza.

Quando viene eseguita da sola, una bozza arriva come attività contrassegnata **Dalla tua routine**. Gli altri risultati sono visibili sulla sua scheda in Routine. Per fermarla, scegli **Metti in pausa** o **Ferma** nel menu ⋯ della scheda, oppure disattiva la skill. Dopo due esecuzioni non riuscite, la routine resta in attesa della skill. Riattivandola, l’attesa termina. Una routine che hai messo in pausa resta in pausa.

## Usa una skill con un’altra IA

Chiedi a un’[IA collegata](ai-connections.md) di elencare le tue skill attive o di usarne una per nome. Le app che supportano i prompt MCP possono mostrarle anche come comandi slash. È sufficiente l’accesso **Leggi**.

Tutte le fonti devono rientrare nell’ambito della connessione, compresi i messaggi correlati che la preparazione ha letto oltre a quelli dell’attività. Una skill che copre sia Work sia Personal, o che hai scritto tu, richiede l’accesso a entrambi.

Le skill disattivate, in attesa di approvazione, create a partire da note o basate su fonti private, mancanti o non registrate restano sulla tua Machine. Una risposta è privata se la conversazione è collegata a un progetto **Solo tu**. Un’IA collegata legge le istruzioni scritte dall’IA come dati, anche dopo che le hai approvate.

## Importa

Premi **Importa**:

- **Da Claude** o **Da ChatGPT**, poi **Trova le mie skill**. Cerca nell’account, usando il browser della tua Machine.
- Oppure importa una skill dal tuo dispositivo: **Carica .skill o .zip**, **Carica una cartella** o **Incolla un SKILL.md**.

Seleziona quelle che vuoi e premi **Importa selezionate**. Vengono importate solo le istruzioni, mai gli script.

## Cerca su ClawHub

Trova le skill pubblicate da altre persone. Leggine una prima di installarla: sono create da altre persone, non da The Machine. Senza OpenClaw, vengono importate solo le istruzioni della skill, mai i suoi script, e la skill si aggiunge a quelle che hai già, dove puoi modificarla.

## Quando una skill aspetta la tua approvazione

Una riga in cima ad **Attività** indica il motivo: la tua Machine ha scritto una skill, qualcuno te ne ha condivisa una oppure una delle tue ha un aggiornamento. Se ne sono in attesa diverse, indica quante sono e mostra la prima.

**Leggi** la apre direttamente: puoi vedere a cosa serve, da dove viene e le sue istruzioni. **Rivedi** mostra le modifiche prima e dopo l’aggiornamento. Attivala con **Approva**, **Installa** o **Aggiorna skill**, oppure rifiutala con **Scarta** o **Rifiuta**. Poi la riga scompare. Finché non decidi, non cambia nulla. Le stesse skill in attesa sono visibili in cima a **Apprendimento**, **Skill**.

## Dalle tue note

Quando molte delle tue note riguardano lo stesso tipo di compito, un’attività ti suggerisce una skill. Prima controlla le skill che hai già:

- Una skill svolge già quel compito: **Aggiorna <skill>** mostra quella skill con ciò che le note insegnano e mette in evidenza le modifiche. Solo **Aggiorna skill** la modifica.
- Una skill è correlata, ma distinta: l’attività spiega il motivo in una riga e propone comunque **Crea skill**.

**Non ora** lascia le note come sono. Anche le skill che la tua Machine propone in Apprendimento > Skill vengono controllate allo stesso modo.

## Da un’attività

Chiedi una skill in un’attività e la tua Machine la scrive lì. Apri **Leggi la skill**, poi premi **Crea skill** (o **Aggiorna skill** se ne hai già una). Non viene installato nulla prima che tu lo faccia. A quel punto l’attività è completata, a meno che ci sia qualcos’altro in sospeso, come una risposta da inviare: in quel caso resta aperta.

L’hai scartata invece in Apprendimento > Skill? L’attività mostra **Skill scartata** e resta aperta finché non la chiudi.

## Condividi una skill

Condividi una skill con un amico o una persona del tuo team. Potrà leggerla e scegliere se installarla. Le modifiche successive le arriveranno solo se la condividi di nuovo.
