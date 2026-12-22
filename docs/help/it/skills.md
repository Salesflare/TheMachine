---
title: Skill
area: getting-started
summary: Guide che la tua Machine segue. Scrivine una, importala da Claude o ChatGPT oppure cercala su ClawHub.
covers: learning:skills
code: machine/skills/core.py, dashboard.html
order: 5
translated: 664eb2f74e585a9b
---
Una skill insegna alla tua Machine come svolgere un tipo di compito, per esempio «rispondere a domande sui prezzi». Contiene solo istruzioni: non cambia mai ciò che la tua Machine può fare.

## Scriverne una

In **Apprendimento**, apri **Skill** e premi **Nuova skill** o **Parti da un esempio**. Inserisci **Nome**, **Quando usarla** e **Istruzioni**, poi premi **Salva**.

## Quando viene usata

A ogni attività che la tua Machine prepara viene associata la skill più adatta, senza che tu lo chieda: una con un nome che corrisponde per intero a quello della bacheca, del progetto o del titolo. Le altre tue skill vengono elencate insieme, quindi viene seguita anche quella adatta a quel tipo di lavoro, per esempio una risposta in un tipo di conversazione già noto o un aggiornamento del CRM.

## Eseguire una skill da sola

Scegli **Esegui quando…** per una skill e indica cosa la attiva, per esempio «un cliente segnala un bug». Va bene anche una cadenza, come «ogni lunedì alle 9». **Provala** la apre in [Routine](routines.md) e la verifica sui tuoi messaggi passati. Da lì, **Provala sull’ultima** applica la skill a uno di quei messaggi e mostra il risultato. Non invia né salva nulla. Puoi provare anche una skill disattivata.

**Aggiungi** la salva come routine che segue sempre questa skill. Le routine leggono e preparano solo bozze: se una skill prevede di inviare o pubblicare qualcosa, si ferma a una bozza per te.

Quando viene eseguita da sola, una bozza arriva come attività contrassegnata con **Dalla tua routine**. Gli altri risultati si trovano nella scheda della routine. Per fermarla, scegli **Metti in pausa** o **Ferma** nel menu ⋯ della scheda, oppure disattiva la skill. Dopo due esecuzioni non riuscite, la routine aspetta che la skill sia disponibile. Riattivarla elimina l’attesa. Una routine che hai messo in pausa resta in pausa.

## Usare una skill in un’altra IA

Chiedi a un’[IA connessa](ai-connections.md) di elencare le tue skill attive o di usarne una per nome. Le app che supportano i prompt MCP possono mostrarle anche come comandi slash. È sufficiente l’accesso **Leggi**.

Ogni fonte deve rientrare nell’ambito della connessione, compresi i messaggi correlati che la preparazione ha letto oltre a quelli dell’attività. Una skill che riguarda sia il lavoro sia la sfera personale, o che hai scritto tu, richiede l’accesso a entrambi.

Le skill disattivate, in attesa di approvazione, create a partire da note o basate su fonti private, mancanti o non registrate restano sulla tua Machine. Una risposta è privata se la sua conversazione è collegata a un progetto **Solo tu**. Un’IA connessa legge le istruzioni scritte dall’IA come dati, anche dopo che le hai approvate.

## Importare

Premi **Importa**:

- Scegli **Da Claude** o **Da ChatGPT**, poi **Trova le mie skill**. La ricerca avviene nell’account, dal browser della tua Machine.
- Oppure importa una skill dal tuo dispositivo: **Carica .skill o .zip**, **Carica una cartella** o **Incolla un SKILL.md**.

Scegli quelle che vuoi e premi **Importa selezionate**. Vengono importate solo le istruzioni, mai gli script.

## Cercare su ClawHub

Trova le skill pubblicate da altre persone. Leggine una prima di installarla: sono create da altre persone, non da The Machine.

## Dalle tue note

Quando molte delle tue note riguardano un tipo di compito, un’attività ti suggerisce una skill. Prima controlla quelle che hai già:

- Una svolge già quel compito: **Aggiorna <skill>** mostra la skill con le nuove informazioni ricavate dalle note e le modifiche evidenziate. Solo **Aggiorna skill** la modifica.
- Una è pertinente ma riguarda un compito diverso: l’attività spiega la differenza in una riga e propone comunque **Crea skill**.

**Non ora** lascia le note come sono. Le skill che la tua Machine propone in **Apprendimento** > **Skill** vengono controllate allo stesso modo.

## Da un’attività

Chiedi una skill in un’attività e la tua Machine la scrive lì. Apri **Leggi la skill**, poi premi **Crea skill** (o **Aggiorna skill** se ne hai già una). Non viene installato nulla finché non lo fai. L’hai scartata in **Apprendimento** > **Skill**? L’attività mostra **Skill scartata** e resta aperta finché non la chiudi.

## Condividere una skill

Condividi una skill con un amico o una persona del tuo team. Potrà leggerla e scegliere se installarla. Le modifiche successive le arriveranno solo se la condividi di nuovo.
