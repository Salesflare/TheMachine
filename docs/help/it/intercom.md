---
title: Intercom
area: connections
summary: Conversazioni con i clienti nel tuo workspace Intercom. Risponde a tuo nome solo dopo che invii il messaggio.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 8b1935d7768bf2cc
---
## Cosa legge

Le conversazioni con i clienti nel tuo workspace Intercom: quelle degli ultimi 7 giorni al momento della connessione e poi le nuove man mano che arrivano. Legge anche a quale workspace e membro del team appartiene l’accesso e, per una conversazione avviata dal tuo team, a quale cliente è stata inviata, così può mostrare il suo nome.

## Cosa può fare

Se usi il tuo account con **Accedi con Intercom**, può rispondere a tuo nome in una conversazione, ma solo dopo che premi **Invia** su quel testo preciso. Non assegna, chiude o contrassegna le conversazioni e non scrive note. Un account Intercom condiviso con te tramite Fleet è solo in lettura.

## Attività da Intercom

Un’attività da Intercom mostra il cliente. **Leggi il messaggio** apre la conversazione e include un link alla conversazione su Intercom. Ogni messaggio è attribuito a chi l’ha scritto: da una parte il cliente, dall’altra il tuo team e il suo bot. Questo vale anche se la conversazione è stata avviata da un membro del team o da una campagna. La risposta viene inviata nella conversazione, a meno che tu non chieda di inviarla via email.

Solo le conversazioni assegnate a te, o ancora non assegnate, diventano attività. Quando un membro del team se ne occupa su Intercom, l’attività si chiude da sola e puoi usare **Annulla**. Su un account Intercom condiviso con te, le tue conversazioni sono quelle assegnate al membro del team a cui scrivi.

Un’attività Intercom si chiude da sola anche quando qualcuno del team chiude la conversazione su Intercom o risponde e il cliente non scrive più, se l’attività chiedeva solo di rispondere. Vale anche se hai risposto poco prima che arrivasse l’attività, prima che The Machine leggesse la tua risposta. Una nota, un posticipo o una risposta del bot non contano.

Se la tua Machine non può rispondere su Intercom (l’account è condiviso con te in sola lettura, le risposte non sono attive o non è connesso), la bozza viene inviata via email. L’attività spiega il motivo e chiede **Inviare via email invece?** Per rispondere su Intercom, tocca **Collega il tuo Intercom** nell’attività e accedi. A quel punto l’attività viene riscritta come risposta su Intercom. Non viene inviato nulla prima che tu lo invii.

Il tuo account Intercom e un account condiviso con te per lo stesso workspace non leggono entrambi le conversazioni: quello condiviso resta inattivo e le sue conversazioni passano al tuo, una volta ciascuna.

## Connetti Intercom

1. Nella dashboard: **Connessioni**, **Clienti**, Intercom. Oppure, nella pagina di configurazione di una Machine ospitata, su app.themachine.computer/setup: **Altre fonti**, Intercom. Se usi il tuo computer, abbinalo prima al tuo account.
2. Premi **Accedi con Intercom**.
3. Approva The Machine (creata da Salesflare) su Intercom. Tornerai alla pagina da cui hai iniziato.

Se accedi a un altro workspace, aggiungi un secondo account Intercom.

Hai effettuato la connessione prima di dicembre 2026? Una conversazione avviata dal tuo team potrebbe non mostrare il cliente finché non accedi di nuovo. In tal caso, un’attività ti chiederà di **Riconnetti** una volta. In seguito, anche le conversazioni già importate mostreranno il nome del cliente, alcune alla volta.

Intercom viene sempre considerato lavoro, per l’azienda indicata nel nome del suo workspace.

## Rimuovi Intercom

- Nella dashboard: **Connessioni**, apri Intercom, **Dettagli**, poi **Disconnetti**. Intercom smette di leggere le conversazioni. Quelle già importate restano.
- Su una Machine ospitata, puoi anche premere **Rimuovi** accanto a Intercom nella pagina di configurazione.

## Disinstalla Intercom

Su Intercom, apri Impostazioni, App, App installate e rimuovi The Machine.
