---
title: Graph del team
area: fleet
summary: Sperimentale. Condividi il lavoro con i clienti con la tua Fleet di lavoro, come in un CRM. Scopri cosa condividere, cosa no e come mantenere qualcosa privato.
covers: team-graph
code: shared_graph.py, machine/fleet/trust.py, dashboard.html
order: 2
translated: c7a14ee99dea7de4
---
In una Fleet di lavoro, la tua Machine può condividere il lavoro con i clienti con le Machine dei tuoi colleghi, come in un CRM condiviso. La funzione è **Sperimentale** ed è disattivata per impostazione predefinita.

## Attivarla

Un amministratore attiva **Condividi il Graph in questa Fleet** in **Cosa è condiviso** e conferma che l’azienda può condividere queste email e ha informato le persone interessate. Tutti possono vedere se la condivisione è attiva.

Anche rendere obbligatorie le email o il calendario di lavoro di tutti la attiva. Poi ognuno sceglie cos’altro condividere in **Le tue connessioni**. La prima condivisione di una nuova persona nel team attende un’ora, così può decidere prima cosa mantenere privato.

## Le tue connessioni

In **Cosa è condiviso**, **Le tue connessioni** elenca ogni connessione con un interruttore. Le connessioni di lavoro con il dominio della tua Fleet sono attive per impostazione predefinita. Quelle con il dominio di un’altra azienda sono disattivate e indicano «Altra azienda, non condivisa». Lo stesso vale per le connessioni della tua azienda quando la Fleet è di un cliente. Le connessioni personali non vengono mai condivise. Se ne disattivi una, i contenuti già condivisi vengono ritirati.

Il calendario di un’altra persona che consulti con il tuo accesso appare con il proprio nome, come personale.

Anche all’interno di una connessione attiva, ogni conversazione viene classificata separatamente. Lo Slack della tua azienda conta solo come comunicazione con i colleghi. Solo una chat Slack Connect con un’altra azienda può riguardare il lavoro con un cliente. Le conversazioni personali, solo tra colleghi, sensibili e automatiche restano escluse, a meno che tu non ne condivida una manualmente.

## Richiesto dalla Fleet

In **Richiesto dalla Fleet**, un amministratore può rendere obbligatorie le **Email di lavoro** e il **Calendario di lavoro** di tutti con il dominio della Fleet, dopo aver confermato che l’azienda ha informato le persone interessate. Le email di lavoro appartengono all’azienda, come in qualsiasi CRM. Le connessioni obbligatorie indicano «Richiesto dalla Fleet» e non possono essere disattivate. Le conversazioni che mantieni private restano private.

## Cosa viene condiviso con il team

- Conversazioni con i clienti: email di lavoro con persone esterne all’azienda, inclusi gli allegati.
- Riunioni con i clienti: una breve nota nella **Cronologia**, non la riunione vera e propria.
- Persone, organizzazioni e progetti di lavoro, con una breve cronologia. In **Cronologia**, **Miei** mostra le tue copie. **Team** aggiunge i contenuti condivisi con te dai colleghi. Le copie dello stesso messaggio vengono contate una sola volta e la tua copia mantiene le proprie azioni. Passa il cursore o tocca **tramite … +3** per vedere tutti i colleghi che hanno condiviso quel messaggio.
- Una piccola copia del logo di un’organizzazione e della foto di lavoro di una persona, recuperata da una ricerca, Slack, LinkedIn, X, Salesflare o Microsoft. Mai una foto da contatti Google, WhatsApp, Telegram o Facebook, né una foto che hai modificato o rimosso.
- In una bacheca Team, le riunioni di un progetto, le note di Zoom, le conversazioni di Intercom e le chat. Le conversazioni sensibili, come quelle sulle trattative, e quelle solo tra colleghi restano escluse.
- Il numero e le date del [brief del team](fleet.md#brief-requests) di un collega.
- Le risposte a un collega che chiede chi conosce una persona o vuole informazioni su una riunione. Scopri di più sulle [Fleet](fleet.md#answered-by-itself-in-a-work-fleet).
- Gli [apprendimenti del team](fleet.md#team-learnings): come lavora il team, senza nomi né dettagli dei clienti.

## Cosa resta escluso dalla condivisione automatica

- Conversazioni sensibili: acquisto o vendita di un’azienda, investimenti, trattative, risorse umane e selezione del personale, questioni legali, salute, denaro e sicurezza. Non viene condiviso nemmeno il fatto che esistano.
- Email automatiche: ricevute, fatture, avvisi, newsletter e fatture dei fornitori.
- Conversazioni solo tra colleghi, email personali e qualsiasi contenuto proveniente da un account personale. I contenuti personali non vengono mai condivisi, nemmeno se tocchi Team.
- Tutto ciò che hai contrassegnato con **Mantieni privato**, oltre alle bacheche e ai progetti impostati su Solo tu.
- Una persona che per te è personale, come un familiare o un amico, e le sue email. Un progetto a cui partecipa viene comunque condiviso con la sua bacheca, ma senza includerla.

Ogni conversazione viene valutata in base al suo contenuto, ma la valutazione può essere sbagliata. Controlla cosa verrà condiviso e usa Mantieni privato per correggere eventuali errori. Se condividi una conversazione manualmente con il team o con persone specifiche, la condivisione prevale sull’etichetta di contenuto sensibile. Controlla quindi chi la riceverà.

## Condividere una bacheca con persone specifiche

Nel menu **⋯** di una bacheca, tocca **Condividi bacheca…** e scegli i colleghi. Solo loro riceveranno i progetti della bacheca con la cronologia completa: email, riunioni e note di Zoom, conversazioni di Intercom, chat, attività e spostamenti. Verranno condivisi anche i contenuti sensibili, come le trattative.

Le conversazioni personali e quelle solo tra colleghi restano escluse, così come i tuoi familiari e amici, le email automatiche e le connessioni che non hai selezionato.

- Anche i progetti aggiunti in seguito alla bacheca verranno condivisi. Se un progetto viene spostato fuori dalla bacheca, la condivisione viene ritirata.
- Se rimuovi una persona o non selezioni nessuno, i contenuti vengono ritirati dalla sua Machine.
- Per condividere una singola conversazione con persone specifiche, tocca la relativa etichetta e poi **Condividi con…**. Puoi includere email di lavoro sensibili o automatiche, ma mai conversazioni personali o solo tra colleghi.

## Non sai cosa scegliere? Può aspettare

Se la tua Machine non è sicura, non condivide. Le conversazioni in sospeso appaiono in **Condividere questi?**, raggruppate per tipo, ad esempio «Scambi con partner e annunci», ognuna con un suggerimento:

- **Condividi con il team**: tutte le persone della Fleet.
- **Condividi con…**: solo i colleghi che scegli, ad esempio un membro della bacheca per le trattative con gli investitori.
- **Mantieni privato**: i contenuti restano solo a te.

Basta un tocco per decidere su un intero gruppo. Apri un gruppo per deselezionare le conversazioni che vuoi valutare una per una.

Le conversazioni sull’acquisto, la vendita o l’investimento in un’azienda e le questioni del consiglio di amministrazione sono sensibili, quindi non restano in sospeso qui. Le normali attività di lavoro con un’azienda partner riguardano i clienti.

## Prima della prima condivisione

La prima condivisione viene inviata automaticamente un’ora dopo che la tua Machine te ne ha informato. Durante quell’ora, apri **Fleet** e poi **Cosa è condiviso** per vedere, per organizzazione, le conversazioni con i clienti che verrebbero condivise. Tocca **Mantieni privato** su quelle da escludere oppure **Condividi ora** per inviarle subito. Gli amministratori possono vedere chi non ha ancora condiviso.

## Cosa è condiviso

In **Fleet** › **Cosa è condiviso** puoi vedere tutto: il numero di elementi per tipo, ogni conversazione condivisa e il motivo della condivisione, quelle in **Condividere questi?** e i contenuti che mantieni privati. Tocca un oggetto per leggerlo. Anche **Impostazioni** e l’etichetta di ogni conversazione rimandano qui.

Una nuova conversazione con un cliente resta in sospeso per un’ora prima di essere condivisa, così hai il tempo di cambiare idea. Poi viene condivisa entro mezz’ora. La condivisione viene ritirata e i contenuti contrassegnati con **Mantieni privato** vengono aggiornati per il team entro 5 minuti.

## Annullare la condivisione

Tocca l’etichetta **Team** di una conversazione, poi **Annulla condivisione**. La Machine di ogni collega elimina la conversazione, i relativi allegati e le voci nella cronologia, subito o quando torna online. La conversazione potrebbe essere già stata letta.

Se contrassegni una persona, un’organizzazione o un progetto con **Mantieni privato**, ne annulli la condivisione completa.

Se mantieni private due conversazioni con la stessa azienda, la tua Machine ti chiede una volta se vuoi mantenere sempre privata quell’azienda.

## Chi può vedere i contenuti

Solo le Machine dei tuoi colleghi. I contenuti sono crittografati end-to-end. The Machine Network li trasmette, ma non può leggerli.

## Nuove persone e nuovi dispositivi

Un amministratore autorizza ogni persona una sola volta. La richiesta appare in **Attività** per ogni amministratore e vale la prima risposta. Da quel momento, la condivisione non richiede altre conferme.

Fino ad allora, il Graph della nuova persona e la Fleet indicano quali amministratori devono ancora approvare la richiesta. **Miei** e **Team** appaiono pochi secondi dopo l’approvazione, senza dover ricaricare la pagina.

Una nuova Machine di una persona già presente riceve il Graph del team dopo 24 ore. Nel frattempo, gli amministratori possono toccare **Non suo** per escluderla.

## Quando qualcuno lascia il team

Da quel momento non riceve più nuovi contenuti. Quelli che ha condiviso restano al team. Un amministratore può anche **Escludi** una persona e **Condividi di nuovo** in seguito.

## Disattivare la condivisione per tutti

Un amministratore disattiva **Condividi il Graph in questa Fleet** in **Cosa è condiviso**. Non verranno condivisi nuovi contenuti.

**Disattiva** mantiene i contenuti già ricevuti dai colleghi. **Disattiva e rimuovi i dati condivisi** li elimina da ogni Machine. Quando la condivisione viene riattivata, ognuno controlla prima i contenuti.

## Interrompere la condivisione del tuo lavoro

Disattiva le connessioni in **Le tue connessioni**, a meno che non siano obbligatorie per la Fleet. I contenuti che avevano condiviso vengono ritirati.

Vedi anche [Fleet](fleet.md) e [Sicurezza e privacy](security-and-privacy.md).
