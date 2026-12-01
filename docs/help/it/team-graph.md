---
title: Graph del team
area: fleet
summary: Sperimentale. Condividi il lavoro con i clienti con la tua Fleet di lavoro, come in un CRM. Scopri cosa viene condiviso, cosa resta privato e come mantenere privati alcuni contenuti.
covers: team-graph
code: shared_graph.py, fleet_trust.py, dashboard.html
order: 2
translated: d47f3e35290a3617
---
In una Fleet di lavoro, la tua Machine può condividere il lavoro con i clienti con le Machines dei tuoi colleghi, come in un CRM condiviso. La funzione è **Sperimentale** ed è disattivata per impostazione predefinita.

## Attivarla

Un amministratore attiva **Condividi il Graph in questa Fleet** in **Cosa è condiviso** e conferma che l’azienda può condividere queste email e ha informato le persone interessate. Tutti possono vedere se la condivisione è attiva.

Anche rendere obbligatorio l’uso dell’email o del calendario di lavoro di tutti attiva la condivisione. Poi ognuno sceglie cos’altro condividere in **Le tue connessioni**. La prima condivisione di un nuovo collega viene posticipata di un’ora, così può prima mantenere privati alcuni contenuti.

## Le tue connessioni

In **Cosa è condiviso**, **Le tue connessioni** elenca ogni connessione con un interruttore. Quelle di lavoro con il dominio della Fleet sono attive per impostazione predefinita. Quelle con il dominio di un’altra azienda sono disattivate e indicano «Altra azienda, non condivisa». Le connessioni personali non vengono mai condivise. Se ne disattivi una, i contenuti già condivisi vengono ritirati.

I calendari di altre persone che leggi accedendo con il tuo account appaiono con il loro nome e sono considerati personali.

Anche all’interno di una connessione attiva, ogni conversazione viene classificata separatamente. Lo Slack della tua azienda include solo le conversazioni con i colleghi. Solo una chat Slack Connect con un’altra azienda può riguardare il lavoro con i clienti. Le conversazioni personali, solo con colleghi, sensibili o automatizzate restano escluse, a meno che non ne condividi una manualmente.

## Richieste dalla Fleet

In **Richiesto dalla Fleet**, un amministratore può rendere obbligatorio l’uso dell’**Email di lavoro** e del **Calendario di lavoro** di tutti con il dominio della Fleet, dopo aver confermato che l’azienda ha informato le persone interessate. Le email di lavoro appartengono all’azienda, come in qualsiasi CRM. Accanto alle connessioni obbligatorie appare «Richiesto dalla Fleet» e non è possibile disattivarle. Le conversazioni che mantieni private restano private.

## Cosa viene condiviso con il team

- Conversazioni con i clienti: email di lavoro con persone esterne alla tua azienda, compresi gli allegati.
- Riunioni con i clienti: una breve voce nella **Cronologia**, non la riunione stessa.
- Persone, organizzazioni e progetti di lavoro, con una breve cronologia. Nella **Cronologia** di una pagina, **Team** mostra ogni evento una sola volta, nella lingua in cui la Machine di un collega l’ha scritto, con l’indicazione di chi l’ha condiviso: «tramite Sam, Kim e Lee».
- Una piccola copia del logo di un’organizzazione e della foto di lavoro di una persona, ricavata da una ricerca, Slack, LinkedIn, X, Salesflare o Microsoft. Mai un’immagine dei contatti Google, di WhatsApp, Telegram o Facebook, né un’immagine che hai modificato o rimosso.
- In una bacheca del Team, le riunioni di un progetto, le note di Zoom, le conversazioni di Intercom e le chat. Le conversazioni sensibili, come quelle sulle trattative, e quelle solo con colleghi restano escluse.
- Il numero e le date del [brief del team](fleet.md#brief-requests) di un collega.
- Le risposte a un collega che chiede chi conosce una persona o vuole informazioni su una riunione. Consulta [Fleet](fleet.md#answered-by-itself-in-a-work-fleet).
- [Apprendimenti del team](fleet.md#team-learnings): come lavora il team, senza nomi o dettagli dei clienti.

## Cosa non viene condiviso automaticamente

- Conversazioni sensibili: acquisto o vendita di un’azienda, investimenti, trattative, risorse umane e assunzioni, questioni legali, salute, denaro e sicurezza. Non viene condiviso nemmeno il fatto che esistano.
- Email automatiche: ricevute, fatture, avvisi, newsletter e fatture dei fornitori.
- Conversazioni solo con colleghi, email personali e qualsiasi contenuto proveniente da un account personale. I contenuti personali non vengono mai condivisi, nemmeno se tocchi Team.
- Tutto ciò che hai contrassegnato con **Mantieni privato**, oltre a bacheche e progetti impostati su Solo tu.
- Persone che per te sono personali, come la tua famiglia o i tuoi amici, e le loro email. Un progetto a cui partecipano viene comunque condiviso insieme alla bacheca, ma senza includerli.

Ogni conversazione viene classificata in base al suo contenuto, ma la classificazione può essere sbagliata. Controlla cosa verrebbe condiviso e usa Mantieni privato per correggere eventuali errori. Se condividi una conversazione manualmente con il team o con persone specifiche, questa scelta prevale sull’etichetta di contenuto sensibile. Controlla quindi chi potrà vederla.

## Condividere una bacheca con persone specifiche

Nel menu **⋯** di una bacheca, tocca **Condividi bacheca…** e scegli i colleghi. Solo loro riceveranno i progetti della bacheca con la cronologia completa: email, riunioni e note di Zoom, conversazioni di Intercom, chat, attività e modifiche. Saranno incluse anche le conversazioni sensibili, come quelle sulle trattative.

Le conversazioni personali e quelle solo con colleghi restano escluse, così come la tua famiglia e i tuoi amici, le email automatiche e le connessioni che non hai selezionato.

- Anche i progetti aggiunti alla bacheca in seguito verranno condivisi. Se un progetto viene spostato fuori dalla bacheca, la condivisione viene ritirata.
- Se rimuovi una persona o non selezioni nessuno, i contenuti vengono ritirati dalla sua Machine.
- Per condividere una singola conversazione con persone specifiche, tocca la sua etichetta, poi **Condividi con…**. Puoi includere email di lavoro sensibili o automatiche, ma mai conversazioni personali o solo con colleghi.

## Non sai cosa scegliere? Aspetta

Se la tua Machine non è sicura, non condivide il contenuto. Le conversazioni in questione restano in **Condividere questi?**, raggruppate per tipo, ad esempio «Scambi con partner e inserzioni», con un suggerimento per ciascun gruppo:

- **Condividi con il team**: tutte le persone della Fleet.
- **Condividi con…**: solo i colleghi che scegli, ad esempio un membro della bacheca per le trattative con investitori.
- **Mantieni privato**: il contenuto resta solo tuo.

Basta un tocco per decidere per un intero gruppo. Apri un gruppo per deselezionare le conversazioni che vuoi valutare singolarmente.

Le conversazioni sull’acquisto, la vendita o l’investimento in un’azienda e quelle relative alle riunioni del consiglio sono sensibili, quindi non vengono mostrate qui. Le normali attività di lavoro con un’azienda partner riguardano i clienti.

## Prima della prima condivisione

La prima condivisione avviene automaticamente un’ora dopo che la tua Machine te lo comunica. Durante quell’ora, apri **Fleet**, poi **Cosa è condiviso** per vedere le conversazioni con i clienti che verrebbero condivise, suddivise per organizzazione. Tocca **Mantieni privato** su quelle che vuoi escludere oppure **Condividi ora** per inviarle subito. Gli amministratori possono vedere chi non ha ancora condiviso.

## Cosa è condiviso

In **Fleet** › **Cosa è condiviso** trovi tutto: il numero di elementi per tipo, ogni conversazione condivisa e il motivo, quelle in **Condividere questi?** e i contenuti che mantieni privati. Tocca l’oggetto di una conversazione per leggerla. Anche **Impostazioni** e l’etichetta di ogni conversazione rimandano qui.

Una nuova conversazione con un cliente aspetta un’ora prima di essere condivisa, così hai il tempo di cambiare idea. La condivisione avviene entro mezz’ora da quel momento. L’annullamento della condivisione e l’opzione **Mantieni privato** vengono applicati al team entro 5 minuti.

## Annullare una condivisione

Tocca l’etichetta **Team** su una conversazione, poi **Annulla condivisione**. La Machine di ogni collega elimina la conversazione, gli allegati e le relative voci nella cronologia. Se è offline, lo farà quando tornerà online. Qualcuno potrebbe aver già letto il contenuto.

Seleziona **Mantieni privato** per una persona, un’organizzazione o un progetto per annullarne tutta la condivisione.

Se mantieni private due conversazioni con la stessa azienda, la tua Machine ti chiede una volta se vuoi mantenere sempre privata quell’azienda.

## Chi può vederlo

Solo le Machines dei tuoi colleghi. I contenuti sono crittografati end-to-end. The Machine Network li trasmette, ma non può leggerli.

## Nuovi membri e nuovi dispositivi

Un amministratore autorizza ogni persona una sola volta. La richiesta appare in **Attività** per tutti gli amministratori e vale la prima risposta. Dopo di che, per condividere non serve più alcuna autorizzazione.

Fino ad allora, il Graph e la Fleet della nuova persona indicano quali amministratori devono ancora rispondere. **Miei** e **Team** appaiono pochi secondi dopo l’autorizzazione, senza bisogno di ricaricare la pagina.

Una nuova Machine di una persona già iscritta riceve il Graph del team dopo 24 ore. Nel frattempo, gli amministratori possono toccare **Non suo** per escluderla.

## Quando una persona se ne va

Da quel momento non riceve più nulla di nuovo. I contenuti che ha condiviso restano al team. Un amministratore può anche **Escludi** la persona e **Condividi di nuovo** in seguito.

## Disattivare la condivisione per tutti

Un amministratore disattiva **Condividi il Graph in questa Fleet** in **Cosa è condiviso**. Non verranno condivisi altri contenuti.

**Disattiva** mantiene i contenuti che i colleghi hanno già ricevuto. **Disattiva e rimuovi i dati condivisi** li elimina da tutte le Machines. Quando la condivisione viene riattivata, ogni persona deve prima rivedere i contenuti.

## Smettere di condividere il proprio lavoro

Disattiva le connessioni in **Le tue connessioni**, a meno che non siano obbligatorie per la Fleet. I contenuti già condivisi vengono ritirati.

Vedi anche [Fleet](fleet.md) e [Sicurezza e privacy](security-and-privacy.md).
