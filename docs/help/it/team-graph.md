---
title: Graph del team
area: fleet
summary: Sperimentale. Condividi il lavoro con i clienti con la tua Fleet di lavoro, come in un CRM. Scopri cosa viene condiviso, cosa no e come mantenere qualcosa privato.
covers: team-graph
code: shared_graph.py, machine/fleet/trust.py, dashboard.html
order: 2
translated: 3820d1429a4f9fa0
---
In una Fleet di lavoro, la tua Machine può condividere il lavoro con i clienti con le Machine dei tuoi colleghi, come in un CRM condiviso. La funzione è **Sperimentale** ed è disattivata all’inizio.

## Attivarla

Un amministratore attiva **Condividi il Graph in questa Fleet** in **Cosa è condiviso** e conferma che l’azienda può condividere queste email e ha informato le persone interessate. Tutti possono vedere se la funzione è attiva.

Se si rende obbligatorio l’uso dell’email o del calendario di lavoro di tutti, la funzione si attiva. Poi ognuno sceglie cos’altro condividere in **Le tue connessioni**. La prima condivisione di un nuovo collega viene ritardata di un’ora, così può prima mantenere qualcosa privato.

## Le tue connessioni

**Le tue connessioni** in **Cosa è condiviso** elenca tutte le connessioni con un interruttore. Le connessioni di lavoro con il dominio della tua Fleet sono attive all’inizio. Quelle con il dominio di un’altra azienda sono disattivate e riportano «Altra azienda, non condivisa». Le connessioni personali non vengono mai condivise. Se ne disattivi una, i contenuti già condivisi vengono ritirati.

Il calendario di un’altra persona, che leggi accedendo con il tuo account, compare con il suo nome e come personale.

Anche all’interno di una connessione attiva, ogni conversazione viene classificata. Lo Slack della tua azienda include solo i colleghi; solo una chat Slack Connect con un’altra azienda può riguardare il lavoro con i clienti. Le conversazioni personali, solo tra colleghi, sensibili e automatiche restano escluse, a meno che non ne condividi una personalmente.

## Richiesto dalla Fleet

In **Richiesto dalla Fleet**, un amministratore può rendere obbligatori per tutti **Email di lavoro** e **Calendario di lavoro** con il dominio della Fleet, dopo aver confermato che l’azienda ha informato le persone interessate. Come in qualsiasi CRM, le email di lavoro appartengono all’azienda. Le connessioni obbligatorie riportano «Richiesto dalla» tua Fleet e non possono essere disattivate. Le conversazioni che mantieni private restano private.

## Cosa viene condiviso con il team

- Conversazioni con i clienti: email di lavoro con persone esterne all’azienda, inclusi gli allegati.
- Riunioni con i clienti: una breve voce nella **Cronologia**, non la riunione stessa.
- Persone, organizzazioni e progetti di lavoro, con una breve cronologia. In **Cronologia**, **Miei** mostra le tue copie. **Team** aggiunge quelle che i colleghi hanno condiviso con te. Le copie dello stesso messaggio vengono conteggiate una volta sola e la tua copia mantiene le sue azioni. Passa il cursore o tocca **via … +3** per vedere tutti i colleghi che hanno condiviso il messaggio.
- Una piccola copia del logo di un’organizzazione e della foto di lavoro di una persona, recuperati da una ricerca, Slack, LinkedIn, X, Salesflare o Microsoft. Mai un’immagine di Google Contacts, WhatsApp, Telegram o Facebook, né un’immagine che hai modificato o rimosso.
- Su una bacheca Team, le riunioni di un progetto, le note di Zoom, le conversazioni di Intercom e le chat. Le conversazioni sensibili, come quelle sulle trattative, e le chat solo tra colleghi restano escluse.
- Conteggi e date del [riepilogo del team](fleet.md#brief-requests) di un collega.
- Le risposte quando un collega chiede chi conosce una persona o vuole informazioni di contesto su una riunione. Vedi [Fleet](fleet.md#answered-by-itself-in-a-work-fleet).
- [Apprendimenti del team](fleet.md#team-learnings): come lavora il team, senza nomi né dettagli sui clienti.

## Escluso dalla condivisione automatica

- Conversazioni sensibili: acquisto o vendita di un’azienda, investimenti, trattative, risorse umane e assunzioni, questioni legali, salute, denaro e sicurezza. Non viene condiviso nemmeno il fatto che esistano.
- Email automatiche: ricevute, fatture, avvisi, newsletter e fatture dei fornitori.
- Conversazioni solo tra colleghi, email personali e qualsiasi contenuto proveniente da un account personale. I contenuti personali non vengono mai condivisi, nemmeno se tocchi Team.
- Tutto ciò che hai contrassegnato con **Mantieni privato**, oltre a bacheche e progetti impostati su «Solo tu».
- Le persone che per te sono personali, come i familiari o gli amici, e le loro email. Un progetto a cui partecipano viene comunque condiviso con la relativa bacheca, ma senza di loro.

Ogni conversazione viene classificata in base al contenuto, ma la classificazione può essere sbagliata. Controlla cosa verrebbe condiviso e usa Mantieni privato per correggere eventuali errori. Se condividi tu una conversazione con il team o con persone specifiche, la condivisione prevale sull’etichetta di contenuto sensibile. Controlla quindi chi potrà vederla.

## Condividere una bacheca con persone specifiche

Nel menu **⋯** di una bacheca, tocca **Condividi bacheca…** e scegli i colleghi. Solo loro riceveranno i progetti della bacheca con la cronologia completa: email, riunioni e note di Zoom, conversazioni di Intercom, chat, attività e spostamenti. Verranno condivisi anche i contenuti sensibili, come quelli sulle trattative.

Le conversazioni personali e quelle solo tra colleghi restano escluse, così come familiari e amici, le email automatiche e le connessioni che non hai selezionato.

- Anche un progetto aggiunto in seguito alla bacheca verrà condiviso. Se viene spostato fuori dalla bacheca, la condivisione viene ritirata.
- Se rimuovi una persona o non selezioni nessuno, i contenuti vengono ritirati dalla sua Machine.
- Per condividere una singola conversazione con persone specifiche, tocca la relativa etichetta e poi **Condividi con…**. Puoi includere email di lavoro sensibili o automatiche, ma mai conversazioni personali o solo tra colleghi.

## Non sei sicuro? Aspetta

Se la tua Machine non è sicura, non condivide. Le conversazioni restano in **Condividere questi?**, raggruppate per tipo, per esempio «Scambi con partner e annunci», e ognuna include un suggerimento:

- **Condividi con il team**: con tutti nella Fleet.
- **Condividi con…**: solo con i colleghi che scegli, per esempio un membro della bacheca per le trattative con gli investitori.
- **Mantieni privato**: i contenuti restano visibili solo a te.

Basta un tocco per decidere per un intero gruppo. Apri un gruppo per deselezionare le conversazioni che vuoi decidere una per una.

Le conversazioni sull’acquisto, la vendita o gli investimenti in un’azienda e le questioni del consiglio di amministrazione sono sensibili, quindi non restano in attesa qui. Il lavoro quotidiano con un’azienda partner riguarda i clienti.

## Prima della prima condivisione

La prima condivisione avviene automaticamente un’ora dopo che la tua Machine te lo comunica. Durante quell’ora, apri **Fleet** e poi **Cosa è condiviso** per vedere, organizzate per azienda, le conversazioni con i clienti che verrebbero condivise. Tocca **Mantieni privato** su quelle che vuoi escludere oppure **Condividi ora** per inviarle subito. Gli amministratori possono vedere chi non ha ancora condiviso.

## Cosa è condiviso

**Fleet** › **Cosa è condiviso** mostra tutto: il conteggio per tipo, ogni conversazione condivisa e il motivo della condivisione, quelle in **Condividere questi?** e ciò che mantieni privato. Tocca l’oggetto per leggere una conversazione. Anche **Impostazioni** e l’etichetta di ogni conversazione rimandano qui.

Una nuova conversazione con un cliente resta in attesa per un’ora prima di essere condivisa, così hai il tempo di cambiare idea. Dopo, viene condivisa entro mezz’ora. La revoca della condivisione e l’impostazione **Mantieni privato** raggiungono il team entro 5 minuti.

## Revocare la condivisione

Tocca l’etichetta **Team** su una conversazione e poi **Annulla condivisione**. La Machine di ogni collega elimina la conversazione, i suoi allegati e le relative voci della cronologia, oppure lo fa quando torna online. Qualcuno potrebbe averla già letta.

Se imposti **Mantieni privato** su una persona, un’organizzazione o un progetto, ne viene revocata la condivisione completa.

Se mantieni private due conversazioni con la stessa azienda, la tua Machine ti chiede una volta se vuoi mantenere sempre privata quell’azienda.

## Chi può vedere i contenuti

Solo le Machine dei tuoi colleghi. I dati sono crittografati end-to-end. The Machine Network li trasmette, ma non può leggerli.

## Nuovi membri e nuovi dispositivi

Un amministratore autorizza ogni persona una sola volta. La richiesta compare in **Attività** per tutti gli amministratori e conta la prima risposta. Dopo, non servono altre conferme per condividere.

Nel frattempo, il Graph e la Fleet della nuova persona indicano quali amministratori devono ancora rispondere. **Miei** e **Team** compaiono pochi secondi dopo la conferma, senza ricaricare la pagina.

Una nuova Machine di una persona già iscritta riceve il Graph del team dopo 24 ore. Nel frattempo, gli amministratori possono toccare **Non suo** per impedirne l’inclusione.

## Quando una persona lascia il team

Da quel momento non riceve più nulla di nuovo. I contenuti che ha condiviso restano al team. Un amministratore può anche **Escludi** una persona e poi **Condividi di nuovo**.

## Disattivare la condivisione per tutti

Un amministratore disattiva **Condividi il Graph in questa Fleet** in **Cosa è condiviso**. Non vengono condivisi altri contenuti.

**Disattiva** mantiene i contenuti già ricevuti dai colleghi. **Disattiva e rimuovi i dati condivisi** fa sì che ogni Machine li elimini. Quando la condivisione viene riattivata, ognuno deve prima controllare di nuovo i contenuti.

## Smettere di condividere il proprio lavoro

Disattiva le connessioni in **Le tue connessioni**, a meno che non siano obbligatorie per la Fleet. I contenuti condivisi tramite queste connessioni vengono ritirati.

Vedi anche [Fleet](fleet.md) e [Sicurezza e privacy](security-and-privacy.md).
