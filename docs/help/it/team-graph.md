---
title: Graph del team
area: fleet
summary: Sperimentale. Condividi il lavoro con i clienti con la tua Fleet di lavoro, come in un CRM. Scopri cosa viene condiviso, cosa resta sempre privato e come mantenere qualcosa riservato.
covers: team-graph
code: shared_graph.py, machine/fleet/trust.py, machine/app/teammate_line.py, dashboard.html
order: 2
translated: ace098b382312a56
---
In una Fleet di lavoro, la tua Machine può condividere il lavoro con i clienti con le Machine dei tuoi colleghi, come in un CRM condiviso. È **Sperimentale** ed è disattivato per impostazione predefinita.

## Attivarlo

Un amministratore attiva **Condividi il Graph in questa Fleet** in **Cosa è condiviso** e conferma che l’azienda può condividere queste email e che ne ha informato le persone. Tutti possono vedere se la condivisione è attiva.

Anche rendere obbligatoria l’email o il calendario di lavoro di tutti attiva la condivisione. Poi ogni persona sceglie cos’altro condividere in **Le tue connessioni**. La prima condivisione di un nuovo collega attende un’ora, così può prima mantenere privato ciò che vuole.

## Le tue connessioni

**Le tue connessioni** in **Cosa è condiviso** mostra ogni connessione con un interruttore. Quelle di lavoro con il dominio della tua Fleet sono attive per impostazione predefinita. Quelle con il dominio di un’altra azienda sono disattivate e indicano «Altra azienda, non condivisa». Lo stesso vale per quelle della tua azienda se la Fleet appartiene a un cliente. Le connessioni personali non vengono mai condivise. Se ne disattivi una, i contenuti già condivisi vengono ritirati.

Il calendario di un’altra persona che consulti con il tuo accesso compare con il suo nome, come personale.

Anche quando una connessione è attiva, ogni thread viene classificato singolarmente. Lo Slack della tua azienda include solo le conversazioni con i colleghi. Solo una chat Slack Connect con un’altra azienda può essere lavoro con un cliente. I thread personali, con soli colleghi, sensibili o automatici restano esclusi, a meno che non ne condivida uno tu.

## Richiesto dalla Fleet

Un amministratore può rendere obbligatorie l’**Email di lavoro** e il **Calendario di lavoro** di tutti con il dominio della Fleet, in **Richiesto dalla Fleet**, dopo aver confermato che l’azienda ha informato le persone. La posta di lavoro appartiene all’azienda, come in qualsiasi CRM. Le connessioni obbligatorie indicano «Richiesto dalla Fleet» e non possono essere disattivate. I thread che mantieni privati restano privati.

## Cosa viene condiviso con il team

- Thread con i clienti: email di lavoro con persone esterne all’azienda, allegati inclusi. Se la tua casella di posta non può fornire un allegato, il thread viene condiviso senza e indica «non disponibile».
- Riunioni con i clienti: una breve voce nella Cronologia, non la riunione stessa.
- Persone, organizzazioni e progetti di lavoro, con una breve cronologia. In **Cronologia**, **Miei** mostra le tue copie. **Team** aggiunge quelle che i colleghi hanno condiviso con te. Le copie dello stesso messaggio contano una sola volta e la tua copia conserva le sue azioni. Passa il puntatore o tocca **via … +3** per vedere tutti i colleghi che hanno condiviso il messaggio.
- Una piccola copia del logo di un’organizzazione e della foto di lavoro di una persona, provenienti da una ricerca, Slack, LinkedIn, X, Salesflare o Microsoft. Mai immagini dai Contatti Google, WhatsApp, Telegram o Facebook, né immagini che hai modificato o rimosso.
- In una bacheca Team, le riunioni di un progetto, le note di Zoom, le conversazioni di Intercom e le chat. I contenuti sensibili, come le trattative, e le chat con soli colleghi restano esclusi.
- Il numero e le date delle attività nel [brief del team](fleet.md#brief-requests) di un collega.
- Le risposte quando un collega chiede chi conosce qualcuno o vuole informazioni su una riunione. Vedi [Fleet](fleet.md#answered-by-itself-in-a-work-fleet).
- [Apprendimenti del team](fleet.md#team-learnings): come lavora il team, senza nomi né dettagli sui clienti.

## Prima di scrivere a qualcuno

Quando scrivi a un cliente con cui un collega ha appena avuto contatti, sopra il campo del messaggio compare una breve nota, per esempio «Ada gli ha scritto ieri». Compare quando rispondi dalla tua [Posta in arrivo](inbox.md), nella bozza di un’attività e quando scrivi una [nuova email](email-composer.md). Tocca la nota per leggere ciò che il collega ha condiviso. Non ti impedirà mai di inviare il messaggio.

La nota compare se un collega è stato l’ultimo del team a scrivere o incontrare quella persona negli ultimi 7 giorni, in una conversazione a cui non partecipi. Scompare dopo che le hai scritto o l’hai incontrata.

Una riunione viene considerata solo se tutto il team può leggere i dettagli, per esempio perché si trova su una bacheca condivisa, e il collega era invitato.

La nota si basa solo su informazioni già disponibili a tutto il team, negli account di lavoro dell’azienda della Fleet. Una conversazione che hai spostato in Personale non genera una nota. Se due Fleet usano lo stesso dominio email, la nota compare solo negli account che hai assegnato all’azienda di quella Fleet. Un thread privato, personale, sensibile o condiviso con persone specifiche non genera una nota. Lo stesso vale per un collega che ha lasciato la Fleet o ha smesso di condividere, o se la condivisione della Fleet è disattivata.

## Esclusi dalla condivisione automatica

- Thread sensibili: acquisto o vendita di un’azienda, investimenti, trattative, risorse umane e assunzioni, questioni legali, salute, denaro e sicurezza. Non viene condiviso nemmeno il fatto che esistano.
- Email automatiche: ricevute, fatture, avvisi, newsletter e fatture dei fornitori.
- Thread con soli colleghi, email personali e contenuti di account personali. I contenuti personali non vengono mai condivisi, nemmeno se tocchi Team.
- Tutto ciò che hai contrassegnato con **Mantieni privato**, e le bacheche e i progetti impostati su Solo tu.
- Una persona che per te è personale, come un familiare o un amico, e le sue email. Un progetto a cui partecipa viene comunque condiviso con la sua bacheca, ma senza includerla.

Ogni thread viene valutato in base al suo contenuto, ma la valutazione può essere sbagliata. Controlla cosa verrebbe condiviso e usa Mantieni privato per correggere la selezione. Se condividi un thread tu, con il team o con persone specifiche, la condivisione prevale sull’etichetta di contenuto sensibile. Controlla quindi chi potrà accedervi.

## Condividere una bacheca con persone specifiche

Nel menu **⋯** di una bacheca, tocca **Condividi bacheca…** e scegli i colleghi. Solo loro vedranno i progetti con la cronologia completa: email, riunioni e note di Zoom, conversazioni di Intercom, chat, attività e spostamenti. Verranno condivisi anche i contenuti sensibili, come le trattative.

I thread personali e quelli con soli colleghi restano esclusi, così come i contenuti dei tuoi familiari e amici, le email automatiche e le connessioni che non hai selezionato.

- Anche i progetti aggiunti in seguito alla bacheca vengono condivisi. Quelli rimossi dalla bacheca vengono ritirati.
- Se rimuovi una persona o non selezioni nessuno, i contenuti vengono ritirati dalla sua Machine.
- Per condividere un singolo thread con persone specifiche, tocca la sua etichetta, poi **Condividi con…**. Puoi includere email di lavoro sensibili o automatiche, ma mai thread personali o con soli colleghi.

## Se non è chiaro, aspetta

Quando la tua Machine non è sicura, non condivide. I thread in dubbio attendono in **Condividere questi?**, suddivisi per tipo, per esempio «Scambi con partner e annunci», e accompagnati da un suggerimento:

- **Condividi con il team**: tutte le persone nella Fleet.
- **Condividi con…**: solo i colleghi che scegli, per esempio una persona della bacheca per le trattative con gli investitori.
- **Mantieni privato**: resta visibile solo a te.

Basta un tocco per decidere per un intero gruppo. Apri un gruppo per deselezionare i thread che vuoi valutare uno per uno.

Le conversazioni sull’acquisto, la vendita o gli investimenti in un’azienda e le questioni del consiglio di amministrazione sono sensibili, quindi non vengono messe in attesa qui. Il normale lavoro con un’azienda partner viene considerato lavoro con un cliente.

## Prima della prima condivisione

La tua prima condivisione parte automaticamente un’ora dopo che la tua Machine te lo comunica. Entro quell’ora, apri **Fleet**, poi **Cosa è condiviso** per vedere i thread con i clienti che verrebbero condivisi, raggruppati per organizzazione. Tocca **Mantieni privato** su quelli da escludere oppure **Condividi ora** per inviarli subito. Gli amministratori possono vedere chi non ha ancora condiviso.

## Cosa è condiviso

Mentre la condivisione è attiva, in **Fleet** › **Cosa è condiviso** trovi tutto: il numero di elementi per tipo, ogni thread condiviso e il motivo, i thread in **Condividere questi?** e ciò che mantieni privato. Tocca un oggetto per leggere il thread. Anche **Impostazioni** e l’etichetta di ogni thread rimandano a questa pagina.

Un nuovo thread con un cliente attende un’ora prima di essere condiviso, così hai il tempo di cambiare idea. Dopo quell’ora, viene condiviso entro mezz’ora. Le modifiche per annullare una condivisione o mantenere un contenuto privato raggiungono il team entro 5 minuti.

## Annullare una condivisione

Tocca l’etichetta **Team** su un thread, poi **Annulla condivisione**. La Machine di ogni collega elimina il thread, i suoi allegati e le relative voci nella cronologia, oppure lo farà quando tornerà online. Qualcuno potrebbe averlo già letto.

Se tocchi **Mantieni privato** su una persona, un’organizzazione o un progetto, ne annulli la condivisione completa.

Se mantieni privati due thread con la stessa azienda, la tua Machine ti chiede una volta se vuoi mantenere sempre privata quell’azienda.

## Chi può vedere i contenuti

Solo le Machine dei tuoi colleghi. I contenuti sono crittografati end-to-end. The Machine Network li trasmette, ma non può leggerli.

## Aggiungere persone e nuovi dispositivi

Un amministratore autorizza ogni persona una sola volta. La richiesta compare in **Attività** per tutti gli amministratori e vale la prima risposta. Da quel momento, non servono altre approvazioni per condividere.

Fino ad allora, il Graph e la Fleet della nuova persona indicano quali amministratori devono ancora rispondere. **Miei** e **Team** compaiono pochi secondi dopo l’approvazione, senza dover ricaricare la pagina.

Dopo 24 ore, la nuova Machine di una persona già ammessa riceve il Graph del team. Nel frattempo, gli amministratori possono toccare **Non suo** per escluderla.

## Quando una persona lascia il team

Da quel momento non riceve più nulla di nuovo. Ciò che ha condiviso resta al team. Un amministratore può anche **Escludi** una persona e **Condividi di nuovo** in seguito.

## Disattivare la condivisione per tutti

Un amministratore disattiva **Condividi il Graph in questa Fleet** in **Cosa è condiviso**. Non viene condiviso più nulla e la pagina lo indica.

**Disattiva** lascia ciò che i colleghi hanno già ricevuto. **Disattiva e rimuovi i dati condivisi** li fa eliminare da ogni Machine. Quando la condivisione viene riattivata, ogni persona deve prima ricontrollare i contenuti.

## Interrompere la condivisione del proprio lavoro

Disattiva le connessioni in **Le tue connessioni**, a meno che la Fleet non le renda obbligatorie. I contenuti già condivisi vengono ritirati.

Vedi anche [Fleet](fleet.md) e [Sicurezza e privacy](security-and-privacy.md).
