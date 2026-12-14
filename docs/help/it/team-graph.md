---
title: Graph del team
area: fleet
summary: Sperimentale. Condividi il lavoro con i clienti con la tua Fleet di lavoro, come in un CRM. Scopri cosa viene condiviso, cosa resta sempre privato e come mantenere qualcosa riservato.
covers: team-graph
code: shared_graph.py, fleet_trust.py, dashboard.html
order: 2
translated: e2d66f14a5d59c2c
---
In una Fleet di lavoro, la tua Machine può condividere il lavoro con i clienti con le Machines dei tuoi colleghi, come in un CRM condiviso. La funzionalità è **Sperimentale** e all’inizio è disattivata.

## Attivarla

Un amministratore attiva **Condividi il Graph in questa Fleet** nella sezione **Cosa è condiviso** e conferma che l’azienda può condividere queste email e ha informato le persone interessate. Tutti possono vedere se la funzionalità è attiva.

Se si rendono obbligatorie le email o i calendari di lavoro di tutti, la funzionalità si attiva. Poi ogni persona sceglie cos’altro condividere in **Le tue connessioni**. La prima condivisione di un nuovo collega viene attesa per un’ora, così ha il tempo di mantenere qualcosa di privato.

## Le tue connessioni

**Le tue connessioni** nella sezione **Cosa è condiviso** mostra ogni connessione con un interruttore. Le connessioni di lavoro con il dominio della tua Fleet sono attive fin dall’inizio. Quelle con il dominio di un’altra azienda sono disattivate e indicate come «Altra azienda, non condivisa». Le connessioni personali non vengono mai condivise. Disattivandone una, i dati che ha condiviso vengono ritirati.

Il calendario di un’altra persona che leggi dal tuo account viene mostrato con il suo nome e considerato personale.

Anche all’interno di una connessione attiva, ogni conversazione viene classificata separatamente. Lo Slack della tua azienda include solo i colleghi. Solo una chat di Slack Connect con un’altra azienda può essere considerata lavoro con i clienti. Le conversazioni personali, solo tra colleghi, sensibili e automatiche restano escluse, a meno che non ne condivida una tu.

## Richiesto dalla Fleet

Un amministratore può rendere obbligatorie le **Email di lavoro** e il **Calendario di lavoro** di tutti con il dominio della Fleet, in **Richiesto dalla Fleet**, dopo aver confermato che l’azienda ha informato le persone interessate. Come in qualsiasi CRM, le email di lavoro appartengono all’azienda. Le connessioni obbligatorie indicano «Obbligatoria per» seguito dal nome della tua Fleet e non possono essere disattivate. Le conversazioni che mantieni private restano private.

## Cosa viene condiviso con il team

- Conversazioni con i clienti: email di lavoro con persone esterne alla tua azienda, allegati inclusi.
- Riunioni con i clienti: una breve voce nella **Cronologia**, non la riunione stessa.
- Persone, organizzazioni e progetti di lavoro, con una breve cronologia. In **Cronologia**, **Miei** mostra le tue copie. **Team** aggiunge ciò che i colleghi hanno condiviso con te. Le copie dello stesso messaggio contano una sola volta e la tua copia mantiene le sue azioni. Passa il puntatore o tocca **tramite … +3** per vedere tutti i colleghi che hanno condiviso il messaggio.
- Una piccola copia del logo di un’organizzazione e della foto di lavoro di una persona, se provengono da una ricerca, Slack, LinkedIn, X, Salesflare o Microsoft. Mai immagini dei contatti Google, di WhatsApp, Telegram o Facebook, né immagini che hai modificato o rimosso.
- In una bacheca del Team, le riunioni di un progetto, le note di Zoom, le conversazioni di Intercom e le chat. Le conversazioni sensibili, come quelle sulle trattative, e quelle solo tra colleghi restano escluse.
- Il numero e le date del [brief del team](fleet.md#brief-requests) di un collega.
- Le risposte a un collega che chiede chi conosce una persona o cerca informazioni su una riunione. Scopri di più su [Fleet](fleet.md#answered-by-itself-in-a-work-fleet).
- [Apprendimenti del team](fleet.md#team-learnings): come lavora il team, senza nomi né dettagli sui clienti.

## Escluso dalla condivisione automatica

- Conversazioni sensibili: acquisto o vendita di un’azienda, investimenti, trattative, risorse umane e assunzioni, questioni legali, salute, denaro e sicurezza. Non viene condiviso nemmeno il fatto che esistano.
- Email automatiche: ricevute, fatture, avvisi, newsletter e fatture dei fornitori.
- Conversazioni solo tra colleghi, email personali e tutto ciò che proviene da un account personale. I contenuti personali non vengono mai condivisi, nemmeno se tocchi Team.
- Tutto ciò che hai contrassegnato con **Mantieni privato**, oltre alle bacheche e ai progetti impostati su Solo tu.
- Le persone che per te sono personali, come Familiari o Amici, e le loro email. Un progetto a cui partecipano viene comunque condiviso con la sua bacheca, ma senza includerle.

Ogni conversazione viene valutata in base al suo contenuto, ma la valutazione può essere sbagliata. Controlla cosa verrebbe condiviso e usa Mantieni privato per correggere eventuali errori. Se condividi tu una conversazione con il team o con persone specifiche, la condivisione prevale sull’etichetta di contenuto sensibile. Controlla quindi chi potrà vederla.

## Condividere una bacheca con persone specifiche

Nel menu **⋯** di una bacheca, tocca **Condividi bacheca…** e scegli i colleghi. Solo loro riceveranno i progetti della bacheca con le cronologie complete: email, riunioni e note di Zoom, conversazioni di Intercom, chat, attività e spostamenti. Verranno condivisi anche i contenuti sensibili, come le trattative.

Le conversazioni personali e quelle solo tra colleghi restano escluse, così come i tuoi Familiari e Amici, le email automatiche e le connessioni che non hai selezionato.

- Verranno condivisi anche i progetti aggiunti alla bacheca in seguito. Se un progetto viene rimosso, la condivisione viene ritirata.
- Se rimuovi una persona o non selezioni nessuno, il contenuto viene ritirato dalla sua Machine.
- Per condividere una singola conversazione con persone specifiche, tocca la sua etichetta, poi **Condividi con…**. Può includere email di lavoro sensibili o automatiche, ma mai conversazioni personali o solo tra colleghi.

## In caso di dubbio, aspetta

Se la tua Machine non è sicura, non condivide. Le conversazioni vengono messe in attesa in **Condividere questi?**, raggruppate per tipo, ad esempio «Scambi con partner e annunci», e ognuna include un suggerimento:

- **Condividi con il team**: tutte le persone della Fleet.
- **Condividi con…**: solo i colleghi che scegli, ad esempio una persona nella bacheca per le trattative con gli investitori.
- **Mantieni privato**: resta solo per te.

Basta un tocco per decidere per un intero gruppo. Apri un gruppo per deselezionare le conversazioni da valutare una alla volta.

Le conversazioni sull’acquisto, la vendita o l’investimento in un’azienda e le questioni che riguardano il consiglio di amministrazione sono sensibili, quindi non vengono messe in attesa qui. Il normale lavoro con un’azienda partner è considerato lavoro con i clienti.

## Prima della prima condivisione

La tua prima condivisione viene inviata automaticamente un’ora dopo che la tua Machine te lo comunica. Nel frattempo, apri **Fleet**, poi **Cosa è condiviso** per vedere, organizzate per azienda, le conversazioni con i clienti che verrebbero condivise. Tocca **Mantieni privato** su quelle che vuoi escludere oppure **Condividi ora** per inviarle subito. Gli amministratori possono vedere chi non ha ancora condiviso.

## Cosa è condiviso

**Fleet** › **Cosa è condiviso** mostra tutto: il numero di elementi per tipo, ogni conversazione condivisa e il motivo della condivisione, quelle in **Condividere questi?** e ciò che mantieni privato. Tocca un oggetto per leggere la conversazione. Anche **Impostazioni** e l’etichetta di ogni conversazione rimandano qui.

Una nuova conversazione con un cliente aspetta un’ora prima di essere condivisa, così hai il tempo di cambiare idea. Dopodiché viene condivisa entro mezz’ora. L’annullamento della condivisione e l’opzione **Mantieni privato** raggiungono il team entro 5 minuti.

## Annullare la condivisione

Tocca l’etichetta **Team** di una conversazione, poi **Annulla condivisione**. La Machine di ogni collega elimina la conversazione, gli allegati e le voci della cronologia, oppure lo fa non appena torna online. È possibile che qualcuno l’abbia già letta.

Se usi **Mantieni privato** per una persona, un’organizzazione o un progetto, ne annulli tutta la condivisione.

Se mantieni private due conversazioni con la stessa azienda, la tua Machine ti chiede se vuoi mantenere sempre privata quell’azienda.

## Chi può vedere i contenuti

Solo le Machines dei tuoi colleghi. I contenuti sono crittografati end-to-end. The Machine Network li trasmette, ma non può leggerli.

## Aggiungere persone e nuovi dispositivi

Un amministratore autorizza ogni persona una sola volta. La richiesta appare in **Attività** per tutti gli amministratori e vale la prima risposta. Dopo di che, per condividere non servono altre conferme.

Fino ad allora, il Graph e la Fleet della nuova persona indicano quali amministratori devono ancora autorizzarla. **Miei** e **Team** vengono mostrati dopo pochi secondi dall’autorizzazione, senza ricaricare la pagina.

La nuova Machine di una persona già inclusa riceve il Graph del team dopo 24 ore. Nel frattempo, gli amministratori possono toccare **Non suo** per escluderla.

## Quando una persona lascia il team

Da quel momento non riceve più nuovi contenuti. Quelli che ha condiviso restano al team. Un amministratore può anche **Escludi** una persona e **Condividi di nuovo** in seguito.

## Disattivare la condivisione per tutti

Un amministratore disattiva **Condividi il Graph in questa Fleet** nella sezione **Cosa è condiviso**. Non verranno condivisi nuovi contenuti.

**Disattiva** mantiene ciò che i colleghi hanno già ricevuto. **Disattiva e rimuovi i dati condivisi** fa eliminare i contenuti da ogni Machine. Quando la condivisione viene riattivata, ogni persona li controlla di nuovo prima di condividerli.

## Smettere di condividere il proprio lavoro

Disattiva le connessioni in **Le tue connessioni**, a meno che non siano obbligatorie per la Fleet. I contenuti che hanno condiviso vengono ritirati.

Vedi anche [Fleet](fleet.md) e [Sicurezza e privacy](security-and-privacy.md).
