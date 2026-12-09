---
title: Intercom
area: connections
summary: Conversazioni con i clienti nel tuo spazio di lavoro Intercom. Risponde a tuo nome solo dopo che invii il messaggio.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: f9a54fc30297158e
---
## Cosa legge

Le conversazioni con i clienti nel tuo spazio di lavoro Intercom: quelle degli ultimi 7 giorni quando colleghi l’account, poi le nuove man mano che arrivano. Legge anche a quale spazio di lavoro e a quale teammate è associato l’accesso. Se la conversazione è stata avviata dal tuo team, legge anche a quale cliente è stata inviata, per mostrarne il nome.

## Cosa può fare

Se accedi con il tuo account tramite **Accedi con Intercom**, può rispondere a tuo nome in una conversazione, ma solo dopo che premi **Invia** su quel testo. Non assegna, chiude o tagga le conversazioni e non scrive note. Un account Intercom condiviso con te tramite la tua Fleet può solo leggere.

## Attività da Intercom

Un’attività da Intercom mostra il cliente e, con **Leggi il messaggio**, apre la conversazione con un link per visualizzarla su Intercom. Ogni messaggio indica chi l’ha scritto: da una parte il cliente, dall’altra il tuo team e il suo bot. Questo vale anche se la conversazione è stata avviata da un teammate o da una campagna. La risposta viene inviata nella conversazione, a meno che tu non chieda di inviarla via email.

Le conversazioni assegnate a te, o ancora non assegnate, diventano attività. Quando un teammate se ne occupa su Intercom, l’attività si chiude da sola e puoi usare **Annulla**. Su un account Intercom condiviso con te, le tue conversazioni sono quelle assegnate al teammate a cui scrivi.

Un’attività di Intercom si chiude da sola anche quando qualcuno del team chiude la conversazione su Intercom oppure risponde e il cliente non scrive più, se l’attività chiedeva solo una risposta. Vale anche se hai risposto poco prima che arrivasse l’attività, prima che The Machine leggesse la tua risposta. Una nota, un posticipo o la risposta di un bot non valgono.

Se la tua Machine non può rispondere su Intercom perché l’account è condiviso con te in sola lettura, le risposte non sono attive o l’account non è collegato, la bozza viene inviata via email. L’attività spiega il motivo e chiede **Inviare via email invece?** Per rispondere su Intercom, tocca **Collega il tuo Intercom** nell’attività e accedi. L’attività viene quindi riscritta come risposta su Intercom. Non viene inviato nulla prima che tu invii la risposta.

Il tuo account Intercom e un account condiviso con te per lo stesso spazio di lavoro non leggono entrambi le conversazioni: quello condiviso resta inattivo e le sue conversazioni passano al tuo, una sola volta ciascuna.

## Collega Intercom

1. Nella dashboard: **Connessioni**, **Clienti**, Intercom. Oppure, nella pagina di configurazione di una Machine ospitata su app.themachine.computer/setup: **Altre fonti**, Intercom. Se usi il tuo computer, associalo prima al tuo account.
2. Premi **Accedi con Intercom**.
3. Autorizza The Machine (realizzata da Salesflare) su Intercom. Tornerai alla pagina da cui hai iniziato.

Se accedi a un altro spazio di lavoro, aggiungi un secondo account Intercom.

Hai collegato Intercom prima di dicembre 2026? Una conversazione avviata dal tuo team potrebbe non mostrare il cliente finché non accedi di nuovo. In tal caso, un’attività ti chiede di **Riconnetti** una volta.

Intercom viene sempre considerato lavoro, per l’azienda indicata nel nome del suo spazio di lavoro.

## Rimuovi Intercom

- Nella dashboard: **Connessioni**, apri Intercom, **Dettagli**, poi **Disconnetti**. Intercom smette di leggere. I contenuti già importati restano.
- Su una Machine ospitata puoi anche premere **Rimuovi** accanto a Intercom nella pagina di configurazione.

## Disinstalla Intercom

Su Intercom, apri Settings, Apps, Installed apps e rimuovi The Machine.
