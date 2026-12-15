---
title: Skill
area: settings
summary: Istruzioni che la tua Machine segue. Scrivine una, importala da Claude o ChatGPT oppure cercala su ClawHub.
covers: settings:skills
code: skills.py, dashboard.html
order: 4
translated: 4c609a7b052d0a1f
---
Una skill insegna alla tua Machine come svolgere un tipo di compito, per esempio «rispondere a domande sui prezzi». Contiene solo istruzioni: non cambia mai ciò che la tua Machine può fare.

## Scrivi una skill

In **Impostazioni**, **Skill**, premi **Nuova skill** o **Parti da un esempio**. Inserisci **Nome**, **Quando usarla** e **Istruzioni**, poi premi **Salva**.

## Quando viene usata

A ogni attività che prepara, la tua Machine assegna la skill più adatta senza che tu debba chiederlo: una skill con il nome completo della bacheca, del progetto o del titolo. Le altre skill vengono elencate insieme, quindi viene seguita anche quella per quel tipo di lavoro, per esempio una risposta in un tipo di conversazione noto o un aggiornamento del CRM.

## Esegui una skill da sola

Scegli **Esegui quando…** in una skill e indica cosa la avvia, per esempio «un cliente segnala un bug». Puoi anche impostare una cadenza, per esempio «ogni lunedì alle 9». **Provala** la apre in [Routine](routines.md) e la verifica sui tuoi messaggi passati. Da lì, **Provala sull’ultima** applica la skill a uno dei messaggi e mostra il risultato. Non invia né salva nulla. Puoi provare anche una skill disattivata.

**Aggiungi** la salva come routine che segue sempre questa skill. Le routine leggono e preparano solo bozze: se una skill prevede l’invio o la pubblicazione, si ferma alla bozza.

Quando viene eseguita da sola, una bozza arriva come attività contrassegnata con **Dalla tua routine**. Ogni altro risultato appare nella relativa scheda in Routine. Per fermarla, scegli **Metti in pausa** o **Ferma** dal menu ⋯ della scheda, oppure disattiva la skill.

## Usa una skill in un’altra IA

Chiedi a un’[IA collegata](ai-connections.md) di elencare le tue skill attive o di usarne una per nome. Le app che supportano i prompt MCP possono mostrarle anche come comandi slash. È sufficiente l’accesso **Leggi**.

Ogni fonte deve rientrare nell’ambito della connessione, compresi i messaggi correlati che la preparazione ha letto oltre a quelli dell’attività. Una skill che riguarda sia il lavoro sia la sfera personale, o una che hai scritto direttamente in **Impostazioni**, deve avere accesso a entrambe.

Le skill disattivate, in attesa di approvazione, create a partire da note o basate su fonti private, mancanti o non registrate restano sulla tua Machine. Una risposta è privata se la conversazione è collegata a un progetto **Solo tu**. Un’IA collegata legge le istruzioni scritte dall’IA come dati, anche dopo che le hai approvate.

## Importa

Premi **Importa**:

- **Da Claude** o **Da ChatGPT**, poi **Trova le mie skill**. Cerca nell’account, usando il browser della tua Machine.
- Oppure importa una skill dal tuo dispositivo: **Carica .skill o .zip**, **Carica una cartella** o **Incolla un SKILL.md**.

Scegli le skill che vuoi e premi **Importa selezionate**. Vengono importate solo le istruzioni, mai gli script.

## Cerca su ClawHub

Trova le skill pubblicate da altre persone. Leggine una prima di installarla: l’hanno creata altre persone, non The Machine.

## Dalle tue note

Quando molte delle tue note riguardano un tipo di compito, un’attività ti suggerisce una skill. Prima controlla le skill che hai già:

- Se una svolge già quel compito, **Aggiorna <skill>** mostra la skill e gli insegnamenti ricavati dalle note, con le modifiche evidenziate. Solo **Aggiorna skill** la modifica.
- Se una skill è correlata ma distinta, l’attività spiega in una riga come e propone comunque **Crea skill**.

**Non ora** lascia le note come sono. Anche le skill che la tua Machine propone in **Impostazioni** > **Skill** vengono controllate allo stesso modo.

## Da un’attività

Chiedi una skill in un’attività e la tua Machine la scrive lì. Apri **Leggi la skill**, poi premi **Crea skill** oppure **Aggiorna skill** se ne hai già una. Non viene installato nulla prima che tu lo faccia. Se l’hai scartata in **Impostazioni** > **Skill**, l’attività mostra **Skill scartata** e resta aperta finché non la chiudi.

## Condividi una skill

Condividi una skill con un amico o una persona del tuo team. Potrà leggerla e scegliere se installarla. Le modifiche successive le arriveranno solo se la condividerai di nuovo.
