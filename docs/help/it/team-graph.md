---
title: Graph del team
area: fleet
summary: Sperimentale. Condividi il lavoro con i clienti con la tua Fleet di lavoro, come in un CRM. Scopri cosa viene condiviso, cosa resta privato e come mantenere qualcosa per te.
covers: team-graph
code: shared_graph.py, machine/fleet/trust.py, dashboard.html
order: 2
translated: 09ca7d67ba09ed54
---
In una Fleet di lavoro, la tua Machine può condividere il lavoro con i clienti con le Machine dei tuoi colleghi, come in un CRM condiviso. La funzione è **Sperimentale** ed è disattivata per impostazione predefinita.

## Attivarla

Un amministratore attiva **Condividi il Graph in questa Fleet** in **Cosa è condiviso** e conferma che l’azienda può condividere questa email e che ne ha informato le persone. Tutti possono vedere se la funzione è attiva.

Anche rendere obbligatori l’email di lavoro o il calendario di lavoro di tutti attiva la funzione. Poi, ogni persona sceglie cos’altro condividere in **Le tue connessioni**. La prima condivisione di un nuovo collega attende un’ora, così può mantenere private alcune cose prima di condividere.

## Le tue connessioni

In **Le tue connessioni**, sotto **Cosa è condiviso**, trovi ogni connessione con un interruttore. Le connessioni di lavoro con il dominio della tua Fleet sono attive per impostazione predefinita. Quelle con il dominio di un’altra azienda sono disattivate e indicano «Altra azienda, non condivisa». Lo stesso vale per le connessioni della tua azienda se la Fleet è quella di un cliente. Le connessioni personali non vengono mai condivise. Se ne disattivi una, i contenuti che ha condiviso vengono ritirati.

Il calendario di un’altra persona, se lo leggi accedendo con il tuo account, appare con il suo nome ed è considerato personale.

Anche per una connessione attiva, ogni conversazione viene classificata separatamente. Lo Slack della tua azienda include solo i colleghi. Solo una chat di Slack Connect con un’altra azienda può riguardare il lavoro con i clienti. Le conversazioni personali, solo con colleghi, sensibili e automatizzate restano escluse, a meno che tu non le condivida direttamente.

## Richiesto dalla Fleet

Un amministratore può rendere obbligatori per tutti **Email di lavoro** e **Calendario di lavoro** con il dominio della Fleet, nella sezione **Richiesto dalla Fleet**, dopo aver confermato che l’azienda ne ha informato le persone. Le email di lavoro appartengono all’azienda, come in qualsiasi CRM. Le connessioni obbligatorie indicano «Richiesto dalla» tua Fleet e non possono essere disattivate. Le conversazioni che mantieni private restano private.

## Cosa viene condiviso con il team

- Conversazioni con i clienti: email di lavoro con persone esterne alla tua azienda, allegati inclusi. Se la tua casella di posta non può fornire un allegato, la conversazione viene condivisa senza e indica «non disponibile».
- Riunioni con i clienti: una breve riga nella Cronologia, non la riunione stessa.
- Persone, organizzazioni e progetti di lavoro, con una breve cronologia. In **Cronologia**, **Miei** mostra le tue copie. **Team** aggiunge quelle condivise con te dai colleghi. Le copie dello stesso messaggio vengono conteggiate una sola volta e la tua copia conserva le sue azioni. Passa il puntatore o tocca **tramite … +3** per vedere tutti i colleghi che hanno condiviso quel messaggio.
- Una piccola copia del logo di un’organizzazione e della foto di lavoro di una persona, ottenuta da una ricerca, Slack, LinkedIn, X, Salesflare o Microsoft. Mai immagini dai contatti Google, da WhatsApp, Telegram o Facebook, né immagini che hai modificato o rimosso.
- In una bacheca Team, le riunioni di un progetto, le note di Zoom, le conversazioni di Intercom e le chat. Le conversazioni sensibili, come quelle sugli accordi, e quelle solo con colleghi restano escluse.
- Conteggi e date del [brief del team](fleet.md#brief-requests) di un collega.
- Risposte alle richieste di un collega su chi conosce una persona o per avere il contesto di una riunione. Vedi [Fleet](fleet.md#answered-by-itself-in-a-work-fleet).
- [Apprendimenti del team](fleet.md#team-learnings): come lavora il team, senza nomi né dettagli sui clienti.

## Escluso dalla condivisione automatica

- Conversazioni sensibili: acquisto o vendita di un’azienda, investimenti, trattative, risorse umane e assunzioni, questioni legali, salute, denaro e sicurezza. Non viene condiviso nemmeno il fatto che esistano.
- Email automatiche: ricevute, fatture, avvisi, newsletter e fatture dei fornitori.
- Conversazioni solo con colleghi, email personali e contenuti di account personali. I contenuti personali non vengono mai condivisi, nemmeno se tocchi Team.
- Tutto ciò che hai contrassegnato con **Mantieni privato**, oltre alle bacheche e ai progetti impostati su Solo tu.
- Le persone che per te sono Personali, come la tua famiglia o i tuoi amici, e le loro email. Un progetto a cui partecipano viene comunque condiviso con la relativa bacheca, ma senza di loro.

Ogni conversazione viene classificata in base al suo contenuto, ma la classificazione può essere errata. Controlla cosa verrebbe condiviso e usa Mantieni privato per correggere eventuali errori. Se condividi una conversazione con il team o con persone specifiche, la condivisione prevale sull’etichetta di contenuto sensibile. Controlla quindi chi può accedervi.

## Condividere una bacheca con le persone che scegli

Nel menu **⋯** di una bacheca, tocca **Condividi bacheca…** e scegli i colleghi. Solo loro riceveranno i progetti della bacheca con la cronologia completa: email, riunioni e note di Zoom, conversazioni di Intercom, chat, attività e spostamenti. Verranno condivisi anche i contenuti sensibili, come quelli sugli accordi.

Le conversazioni personali e quelle solo con colleghi restano escluse. Lo stesso vale per la tua famiglia e i tuoi amici, le email automatiche e le connessioni che non hai selezionato.

- Anche i progetti aggiunti in seguito alla bacheca vengono condivisi. Quelli rimossi vengono ritirati.
- Se rimuovi una persona o non ne selezioni nessuna, i contenuti vengono ritirati dalla sua Machine.
- Per condividere una singola conversazione con persone specifiche, tocca la sua etichetta e poi **Condividi con…**. Puoi includere email di lavoro sensibili o automatiche, ma mai conversazioni personali o solo con colleghi.

## Se hai dubbi, aspetta

Quando la tua Machine non è sicura, non condivide. Le conversazioni in dubbio restano in **Condividere questi?**, raggruppate per tipo, per esempio «Scambi con partner e annunci», e ognuna ha un suggerimento:

- **Condividi con il team**: tutti nella Fleet.
- **Condividi con…**: solo i colleghi che scegli, come un membro della bacheca per le trattative con gli investitori.
- **Mantieni privato**: resta solo a te.

Basta un tocco per decidere per un intero gruppo. Apri un gruppo per deselezionare le conversazioni che vuoi decidere una per una.

Le conversazioni sull’acquisto, la vendita o l’investimento in un’azienda e quelle relative alle bacheche sono sensibili, quindi non vengono mostrate qui. Le normali attività con un’azienda partner riguardano il lavoro con i clienti.

## Prima della prima condivisione

La prima condivisione viene inviata automaticamente un’ora dopo che la tua Machine ti avvisa. Durante quell’ora, apri **Fleet** e poi **Cosa è condiviso** per vedere, organizzate per azienda, le conversazioni con i clienti che verrebbero condivise. Tocca **Mantieni privato** su quelle da escludere oppure **Condividi ora** per inviarle subito. Gli amministratori possono vedere chi non ha ancora condiviso.

## Cosa è condiviso

Quando la condivisione è attiva, **Fleet** › **Cosa è condiviso** mostra tutto: il conteggio per tipo, ogni conversazione condivisa e il motivo, quelle in **Condividere questi?** e ciò che mantieni privato. Tocca l’oggetto per leggere una conversazione. Anche **Impostazioni** e l’etichetta di ogni conversazione rimandano a questa sezione.

Una nuova conversazione con un cliente attende un’ora prima di essere condivisa, così hai il tempo di cambiare idea. Poi viene condivisa entro mezz’ora. Le modifiche alla condivisione e **Mantieni privato** vengono applicate al team entro 5 minuti.

## Annullare la condivisione

Tocca l’etichetta **Team** di una conversazione, poi **Annulla condivisione**. La Machine di ogni collega elimina la conversazione, i suoi allegati e le relative righe della cronologia, subito oppure al successivo collegamento. Qualcuno potrebbe averla già letta.

Se scegli **Mantieni privato** per una persona, un’organizzazione o un progetto, viene annullata la condivisione di tutti i relativi contenuti.

Se mantieni private due conversazioni con la stessa azienda, la tua Machine ti chiede una volta se vuoi mantenere sempre privata quell’azienda.

## Chi può vedere i contenuti

Solo le Machine dei tuoi colleghi. I contenuti sono crittografati end-to-end. The Machine Network li inoltra, ma non può leggerli.

## Nuove persone e nuovi dispositivi

Un amministratore autorizza una sola volta l’accesso di ogni persona. La richiesta appare in **Attività** per ogni amministratore e viene presa in considerazione la prima risposta. In seguito, per condividere non servono altre conferme.

Fino a quel momento, il Graph della nuova persona e la Fleet indicano quali amministratori devono ancora autorizzarla. **Miei** e **Team** appaiono pochi secondi dopo l’autorizzazione, senza dover ricaricare la pagina.

Una nuova Machine di una persona già iscritta riceve il Graph del team dopo 24 ore. Nel frattempo, gli amministratori possono toccare **Non suo** per escluderlo.

## Quando qualcuno se ne va

Da quel momento, la persona non riceve più nuovi contenuti. Quelli che ha condiviso restano al team. Un amministratore può anche **Escludi** una persona e poi **Condividi di nuovo**.

## Disattivare la condivisione per tutti

Un amministratore disattiva **Condividi il Graph in questa Fleet** in **Cosa è condiviso**. Non viene più condiviso nulla di nuovo e la pagina lo indica.

**Disattiva** mantiene i contenuti già ricevuti dai colleghi. **Disattiva e rimuovi i dati condivisi** li elimina da ogni Machine. Quando la condivisione viene riattivata, ogni persona deve prima ricontrollare i contenuti.

## Smettere di condividere il proprio lavoro

Disattiva le connessioni in **Le tue connessioni**, a meno che la Fleet non le renda obbligatorie. I contenuti condivisi tramite queste connessioni vengono ritirati.

Vedi anche [Fleet](fleet.md) e [Sicurezza e privacy](security-and-privacy.md).
