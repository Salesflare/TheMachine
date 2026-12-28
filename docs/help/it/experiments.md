---
title: Esperimenti
area: cards
summary: Verifica cosa ti fa comparire più spesso nelle risposte dell’IA. The Machine trova gli argomenti e scrive le pagine, tu avvii ogni test e ti dice con sincerità com’è andata.
covers: experiments
code: machine/experiments, machine/app/goals.py, dashboard/todos-experiment.js
translated: c2e117f1fb039430
---
Un obiettivo può avviare esperimenti: piccoli test per capire cosa lo fa progredire. Al momento è possibile farlo con un solo tipo di obiettivo: comparire più spesso nelle risposte di assistenti IA come ChatGPT, con [Rankshift](rankshift.md) o [Trakkr](trakkr.md) collegato.

Gli esperimenti sono in fase di test su alcune Machine, quindi potresti non vederli ancora.

## Attivali

In **Apprendimento**, apri **Cosa ho imparato**. In **Obiettivi**, premi **Modifica** sull’obiettivo, seleziona **Avvia esperimenti** e salva. **IA che può usare** stabilisce quanto del tuo modello IA può usare ogni settimana: **Poco**, **Normale** o **Molto**.

Circa una volta alla settimana, controlla i tuoi dati per trovare gli argomenti in cui vengono citati i concorrenti e tu quasi mai. Quando un test può darti informazioni utili, ricevi un’attività con le pagine che ha scritto, basandosi solo su ciò che dice il tuo sito web.

## Avviane uno

L’attività mostra tutti i dettagli del test: cosa cambierebbe, cosa ha rilevato e come verrà valutato. Gli argomenti per cui creare una pagina vengono scelti a sorte; gli altri restano invariati per il confronto.

1. Apri ogni pagina, premi **Copia** e incollala sul tuo sito web. Anche i titoli e il testo in grassetto vengono copiati.
2. Premi **È online**. Così avvii solo la misurazione. The Machine non pubblica le pagine al posto tuo.

## Se il tuo sito web è su GitHub

Se GitHub è collegato e usi Claude come IA sul tuo computer Linux, con **Modifica** sull’obiettivo ti viene chiesto anche il **Repository GitHub del sito web**. I nuovi test apportano le modifiche al codice del tuo sito web, pronte per il merge.

Possono cambiare solo i file delle pagine, come testi, stili e template, mai pacchetti, script o impostazioni. I file che contengono chiavi non vengono letti.

**Codice per** nell’attività mostra ogni riga. **Fai il merge e avvia** crea una pull request con esattamente quel codice e la unisce quando i controlli vengono superati, secondo le impostazioni del tuo repository. Se è necessaria una revisione, la pull request resta in attesa. Se il tuo repository usa una coda di merge, devi unire tu la pull request. Se un controllo non viene superato, non viene unito nulla e un’attività spiega il motivo.

Il codice viene applicato alla versione più recente del tuo sito web. Se nel frattempo uno degli stessi file è stato modificato, rinominato o eliminato, non viene unito nulla e ricevi una nuova proposta. Nel raro caso in cui succeda proprio durante il merge, un’attività te lo segnala e non viene misurato nulla.

Il merge pubblica anche le modifiche, se il tuo repository lo prevede. La misurazione inizia quando GitHub segnala che il tuo sito web è aggiornato, oppure quando premi **È online**.

## Accantonane uno

**Proponine un altro** accantona il test e ne propone uno diverso. **Non serve** lo accantona definitivamente: lo stesso test non verrà riproposto finché l’obiettivo o i dati non cambiano davvero. Le proposte che lasci in sospeso scompaiono dopo due settimane.

Ogni avvio viene mostrato in [Movimenti](activity.md) e genera una notifica, così puoi accorgerti se ne è stato avviato uno senza il tuo intervento.

## Risultati

Dopo sei settimane, un’attività ti dice se il test ha funzionato, non è stato utile o non è possibile stabilirlo. Le prime due settimane non vengono conteggiate, perché prima la pagina deve essere trovata. Il test termina prima se gli argomenti con una nuova pagina calano in modo evidente. **Cosa ho imparato** sull’obiettivo conserva tutti i risultati e le proposte successive ne tengono conto.

Se ci sono pochi argomenti, potrebbe proporti un test più piccolo. Questo può indicare che i tuoi argomenti sono cresciuti più degli altri, ma non che siano state le pagine a farli crescere.

## Quando non è possibile fare un test

L’obiettivo spiega il motivo: nessuna integrazione collegata tiene traccia dei dati, lo storico è troppo breve, monitori troppo poche domande oppure non conosce il sito web del tuo brand. In tal caso, aggiungi l’indirizzo all’obiettivo. Se le domande sono poche, **Domande da monitorare per prime** elenca quelle da aggiungere in Rankshift o Trakkr.

## Metti in pausa o interrompi

**Metti in pausa** sull’obiettivo: non verranno avviati nuovi test, ma quelli in corso continueranno a essere misurati. **Ferma** interrompe un test. Se in quel momento è in corso un merge, te lo segnala, perché non è più possibile interromperlo. Deseleziona **Avvia esperimenti** in **Modifica** per interromperli tutti. È anche il modo per disattivare la funzione su un obiettivo che non può ancora avviare test: in quel caso non c’è nulla da mettere in pausa.

## Cosa non può fare

Un esperimento non può inviare o spendere nulla. Può unire solo il codice che hai approvato e nessun’altra IA o agente può avviarne uno tramite The Machine. C’è un limite se usi il tuo computer: una normale attività [Fallo](do-it.md) o un passaggio a un agente di programmazione viene eseguito con le tue autorizzazioni, quindi potrebbe premere al posto tuo, proprio come potrebbe già modificare i tuoi file. La notifica serve a segnalartelo.
