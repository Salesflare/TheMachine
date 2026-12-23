---
title: Skill
area: getting-started
summary: Istruzioni che la tua Machine segue. Scrivine una, importala da Claude o ChatGPT oppure cercane una su ClawHub.
covers: learning:skills
code: machine/skills/core.py, dashboard.html
order: 5
translated: d166c1f34fb0baf5
---
Una skill insegna alla tua Machine a svolgere un tipo di compito, per esempio «rispondere a domande sui prezzi». Contiene solo istruzioni: non modifica mai ciò che la tua Machine può fare.

## Scrivere una skill

In **Apprendimento**, **Skill**, premi **Nuova skill** o **Parti da un esempio**. Inserisci **Nome**, **Quando usarla** e **Istruzioni**, poi premi **Salva**.

## Quando viene usata

A ogni attività che la tua Machine prepara viene associata, senza che tu lo chieda, la skill più adatta: quella che prende per intero il nome della bacheca, del progetto o del titolo dell’attività. Insieme a questa vengono elencate anche le altre skill, quindi viene seguita anche quella che riguarda quel tipo di lavoro, per esempio una risposta in una conversazione di un certo tipo o un aggiornamento del CRM.

## Eseguire una skill da sola

Scegli **Esegui quando…** per una skill e indica cosa deve avviarla, per esempio «quando un cliente segnala un bug». Puoi anche impostare una frequenza, per esempio «ogni lunedì alle 9». **Provala** apre la skill in [Routine](routines.md), dove puoi testarla sui tuoi messaggi precedenti. Qui, **Provala sull’ultima** applica la skill a uno dei messaggi e mostra il risultato. Non invia né salva nulla. Puoi testare anche una skill disattivata.

**Aggiungi** la mantiene come routine che segue sempre questa skill. Le routine leggono e preparano solo bozze: se una skill prevede l’invio o la pubblicazione, si ferma a una bozza da rivedere.

Quando viene eseguita da sola, una bozza arriva come attività con l’etichetta **Dalla tua routine**. Gli altri risultati sono visibili sulla relativa scheda in Routine. Per fermarla, scegli **Metti in pausa** o **Ferma** dal menu ⋯ della scheda, oppure disattiva la skill. Dopo due esecuzioni non riuscite, la routine resta in attesa della skill. Riattivandola, l’attesa viene annullata. Una routine messa in pausa resta in pausa.

## Usare una skill in un’altra IA

Chiedi a un’[IA connessa](ai-connections.md) di elencare le skill attive o di usarne una per nome. Le app che supportano i prompt MCP possono anche mostrarle come comandi slash. È sufficiente l’accesso **Leggi**.

Ogni fonte deve rientrare nell’ambito della connessione, compresi i messaggi correlati che la preparazione ha letto oltre a quelli dell’attività. Una skill che riguarda sia Fleet di lavoro sia Fleet di famiglia, oppure una che hai scritto tu, richiede l’accesso a entrambe.

Le skill disattivate, in attesa di approvazione, create a partire da note o basate su fonti private, mancanti o non registrate restano sulla tua Machine. Una risposta è privata se la conversazione è collegata a un progetto **Solo tu**. Un’IA connessa legge le istruzioni scritte dall’IA come dati, anche dopo che le hai approvate.

## Importare

Premi **Importa**:

- **Da Claude** o **Da ChatGPT**, poi **Trova le mie skill**. Cerca nell’account, usando il browser della tua Machine.
- Oppure importa una skill dal tuo dispositivo: **Carica .skill o .zip**, **Carica una cartella** o **Incolla un SKILL.md**.

Seleziona le skill che vuoi e premi **Importa selezionate**. Vengono importate solo le istruzioni, mai gli script.

## Cercare su ClawHub

Trova le skill pubblicate da altre persone. Leggine una prima di installarla: l’hanno creata altre persone, non The Machine.

## Quando una skill aspetta la tua approvazione

Una riga in cima ad **Attività** indica il motivo: la tua Machine ha scritto una skill, qualcuno ne ha condivisa una oppure una skill che hai già ha un aggiornamento. Se ce ne sono diverse in attesa, la riga mostra quante sono e indica la prima.

**Leggi** la skill direttamente lì per scoprire a cosa serve, da dove proviene e quali istruzioni contiene. **Rivedi** mostra le differenze tra la versione precedente e quella nuova. Per attivarla, scegli **Approva**, **Installa** o **Aggiorna skill**; per rifiutarla, scegli **Scarta** o **Rifiuta**. La riga scompare. Fino a quando non decidi, non cambia nulla. Le stesse skill restano in attesa in cima a **Apprendimento**, **Skill**.

## Dalle tue note

Quando molte delle tue note riguardano lo stesso tipo di compito, un’attività ti suggerisce una skill. Prima controlla le skill che hai già:

- Se una skill svolge già quel compito, **Aggiorna <skill>** mostra quella skill insieme a ciò che insegnano le note, con le modifiche evidenziate. Solo **Aggiorna skill** la modifica.
- Se una skill è correlata ma distinta, l’attività spiega la differenza in una riga e propone comunque **Crea skill**.

**Non ora** lascia invariate le note. Le skill che la tua Machine propone in Apprendimento > Skill vengono controllate allo stesso modo.

## Da un’attività

Chiedi una skill in un’attività e la tua Machine la scrive lì. Apri **Leggi la skill**, poi premi **Crea skill** (oppure **Aggiorna skill** per modificarne una che hai già). Non viene installato nulla finché non lo fai. Se invece l’hai scartata in Apprendimento > Skill, l’attività mostra **Skill scartata** e resta aperta finché non la chiudi.

## Condividere una skill

Condividi una skill con un amico o un collega. Potrà leggerla e scegliere se installarla. Le modifiche successive gli arriveranno solo se la condividi di nuovo.
