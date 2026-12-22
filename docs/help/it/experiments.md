---
title: Esperimenti
area: cards
summary: Scopri cosa ti fa citare più spesso nelle risposte dell’IA. The Machine trova gli argomenti e scrive le pagine, tu avvii ogni test e ti dice con sincerità com’è andata.
covers: experiments
code: machine/experiments, goals_app.py, dashboard/todos-experiment.js
translated: 93c57416947f94d6
---
Un obiettivo può avviare esperimenti: piccoli test per capire cosa lo aiuta. Per ora funzionano con un solo tipo di obiettivo: essere citati più spesso nelle risposte di assistenti IA come ChatGPT, con [Rankshift](rankshift.md) o [Trakkr](trakkr.md) collegati.

Stiamo provando gli esperimenti prima su alcune Machine, quindi potresti non vederli ancora.

## Attiva gli esperimenti

In **Imparato**, apri **Obiettivi**, premi **Modifica** su un obiettivo, seleziona **Avvia esperimenti** e salva. **IA che potrebbe usare** imposta quanto può usare il tuo modello IA ogni settimana: **Poco**, **Normale** o **Molto**.

Circa una volta alla settimana controlla i tuoi dati per trovare argomenti in cui vengono citati i concorrenti, ma quasi mai tu. Quando un test può darti informazioni utili, ricevi un’attività con le pagine che ha scritto, basandosi solo su ciò che dice il tuo sito web.

## Avvia un test

L’attività mostra il test completo: cosa cambierebbe, cosa ha rilevato e come viene valutato. Gli argomenti per cui creare una pagina vengono scelti a caso; gli altri restano come sono, per poterli confrontare.

1. Apri ogni pagina, premi **Copia** e incollala sul tuo sito web. Mantiene titoli e testo in grassetto.
2. Premi **È online**. Così avvii solo la misurazione. The Machine non pubblica le pagine al posto tuo.

## Se il tuo sito web è su GitHub

Se GitHub è collegato e Claude è la tua IA sul tuo computer Linux, con **Modifica** sull’obiettivo ti viene chiesto anche il **Repository GitHub del sito web**. I nuovi test aggiungono la modifica al codice del tuo sito web, pronta per il merge.

Possono cambiare solo i file delle pagine, per esempio testi, stili e modelli, mai pacchetti, script o impostazioni. I file che contengono chiavi non vengono letti.

**Codice per** nell’attività mostra ogni riga. **Fai il merge e avvia** crea una pull request con esattamente quel codice e la unisce quando i controlli hanno esito positivo, secondo le regole del tuo repository. Se serve una revisione, aspetta che venga fatta. Se il tuo repository usa una coda di merge, devi unire tu la pull request. Se un controllo non va a buon fine, non viene unito nulla e un’attività spiega il motivo.

Il codice viene applicato alla versione più recente del tuo sito web. Se nel frattempo uno degli stessi file è stato modificato, rinominato o eliminato, non viene unito nulla e ricevi una nuova proposta. Nel raro caso in cui succeda proprio mentre viene fatto il merge, un’attività te lo segnala e non viene misurato nulla.

Il merge pubblica anche la modifica, se il tuo repository lo prevede. La misurazione inizia quando GitHub indica che il tuo sito web è aggiornato oppure quando premi **È online**.

## Accantona un test

**Proponine un altro** accantona il test a favore di un altro. **Non serve** lo accantona definitivamente: lo stesso test non verrà riproposto finché l’obiettivo o i dati non cambiano davvero. Le proposte che lasci senza risposta scompaiono dopo due settimane.

Ogni avvio compare in [Movimenti](activity.md) e genera una notifica, così puoi accorgerti se non hai avviato tu un test.

## Risultati

Dopo sei settimane, un’attività ti dice se il test ha funzionato, non è servito o non è possibile stabilirlo. Le prime due settimane non vengono conteggiate, perché una pagina deve prima essere trovata. Il test termina in anticipo se gli argomenti con una nuova pagina calano nettamente. **Cosa ho imparato** sull’obiettivo conserva tutti i risultati e la proposta successiva ne tiene conto.

Se ci sono pochi argomenti, può proporti un test più piccolo. Questo può indicare che i tuoi argomenti sono cresciuti più degli altri, ma non che siano state le pagine a farli crescere.

## Quando non ci sono test

L’obiettivo spiega il motivo: non c’è nulla di collegato che lo misuri, lo storico è troppo breve, monitori troppo poche domande oppure non conosce il sito web del tuo brand. In tal caso, aggiungi l’indirizzo all’obiettivo. Se le domande sono troppo poche, **Domande da monitorare per prime** elenca quelle da aggiungere su Rankshift o Trakkr.

## Metti in pausa o ferma

**Metti in pausa** sull’obiettivo: non vengono avviati nuovi test, ma quelli in corso continuano a essere misurati. **Ferma** interrompe un test. Se proprio in quel momento è in corso un merge, te lo segnala perché ormai non è più possibile fermarlo. Deseleziona **Avvia esperimenti** in **Modifica** per interromperli tutti. Puoi fare lo stesso per disattivare gli esperimenti su un obiettivo dove non è ancora possibile avviarne: non c’è nulla da mettere in pausa.

## Cosa non può fare

Un esperimento non può inviare né spendere nulla, unisce solo il codice che hai approvato e nessun’altra IA o agente può avviarne uno tramite The Machine. Sul tuo computer c’è un limite: una normale [**Fallo**](do-it.md) o un passaggio a un agente di programmazione viene eseguito come se fossi tu. Quindi potrebbe premere i pulsanti al posto tuo, proprio come potrebbe già modificare i tuoi file. La notifica serve a segnalarti questa possibilità.
