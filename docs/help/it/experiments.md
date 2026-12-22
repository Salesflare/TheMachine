---
title: Esperimenti
area: cards
summary: Verifica cosa fa sì che l’IA ti nomini più spesso nelle risposte. The Machine trova gli argomenti e scrive le pagine, tu avvii ogni test e ti dice con sincerità com’è andata.
covers: experiments
code: machine/experiments, goals_app.py, dashboard/todos-experiment.js
translated: 88d588fcb945aa4b
---
Un obiettivo può eseguire esperimenti: piccoli test per capire cosa lo fa progredire. Al momento è possibile farlo per un solo tipo di obiettivo: essere nominati più spesso nelle risposte di assistenti IA come ChatGPT, con [Rankshift](rankshift.md) o [Trakkr](trakkr.md) collegati.

Stiamo provando gli esperimenti prima su alcune Machine, quindi potresti non vederli ancora.

## Attivali

In **Imparato**, apri **Obiettivi**, premi **Modifica** su un obiettivo, seleziona **Avvia esperimenti** e salva. **IA che potrebbe usare** imposta quanta parte del tuo modello IA può usare ogni settimana: **Poco**, **Normale** o **Molto**.

Circa una volta alla settimana, controlla i tuoi dati per trovare gli argomenti in cui vengono nominati i concorrenti e tu quasi mai. Quando un test può darti informazioni utili, ricevi un’attività con le pagine che ha scritto, basate solo su ciò che dice il tuo sito web.

## Avviane uno

L’attività mostra il test completo: cosa cambierebbe, cosa ha rilevato e come verrà valutato. Gli argomenti a cui assegnare una pagina vengono scelti a sorte; gli altri restano invariati, per poterli usare come termine di confronto.

1. Apri ogni pagina, premi **Copia** e incollala sul tuo sito web. Le intestazioni e il testo in grassetto vengono copiati insieme alla pagina.
2. Premi **È online**. In questo modo avvii solo la misurazione. The Machine non pubblica né invia nulla.

**Proponine un altro** mette da parte il test in favore di un altro. **Non serve** lo mette da parte definitivamente: lo stesso test non verrà riproposto finché l’obiettivo o i dati non cambiano davvero. Le proposte che ignori scompaiono dopo due settimane.

Ogni avvio compare in [Movimenti](activity.md) e genera una notifica, così puoi accorgerti se ne è stato avviato uno senza il tuo consenso.

## Risultati

Dopo sei settimane, un’attività indica se il test ha funzionato, non è servito o non è possibile stabilirlo. Le prime due settimane non vengono conteggiate, perché prima la pagina deve essere trovata. Il test termina in anticipo se i risultati degli argomenti con una nuova pagina calano chiaramente. **Cosa ho imparato** nell’obiettivo conserva tutti i risultati e le proposte successive ne tengono conto.

Se gli argomenti sono pochi, può proporti un test più piccolo. Questo può indicare che i tuoi argomenti sono cresciuti più degli altri, ma non che siano state le pagine a farlo.

## Quando non ci sono test

L’obiettivo spiega perché: nessun servizio collegato lo misura, ci sono pochi dati storici, monitori troppe poche domande oppure non conosce il sito web del tuo brand. In quel caso, aggiungi l’indirizzo all’obiettivo. Se le domande sono troppo poche, **Domande da monitorare per prime** elenca quelle da aggiungere in Rankshift o Trakkr.

## Metti in pausa o ferma

**Metti in pausa** sull’obiettivo: non verranno avviati nuovi test, ma quelli in corso continueranno a essere misurati. **Ferma** termina un test. Deseleziona **Avvia esperimenti** in **Modifica** per terminarli tutti. È anche il modo per disattivare gli esperimenti su un obiettivo che non può ancora eseguirne: non c’è nulla da mettere in pausa.

## Cosa non può fare

Un esperimento non può inviare, pubblicare, unire o spendere nulla, e nessun’altra IA o agente può avviarne uno tramite The Machine. C’è un’unica eccezione sul tuo computer: un normale [Fallo](do-it.md) o un passaggio a un agente di programmazione viene eseguito come se fossi tu. Quindi potrebbe premere al posto tuo, proprio come potrebbe già modificare i tuoi file. L’avviso serve a questo.
