---
title: Graph del team
area: fleet
summary: Sperimentale. Condividi il lavoro con i clienti con la tua Fleet di lavoro, come in un CRM. Scopri cosa viene condiviso, cosa resta sempre privato e come mantenere qualcosa privato.
covers: team-graph
code: machine/shared_graph/core.py, machine/fleet/trust.py, machine/app/teammate_line.py, dashboard.html
order: 2
translated: 578b076d925bf7b5
---
In una Fleet di lavoro, la tua Machine può condividere il lavoro con i clienti con le Machine delle altre persone del team, come in un CRM condiviso. È **Sperimentale** e all’inizio è disattivata.

## Attivarla

Chi amministra attiva **Condividi il Graph in questa Fleet** in **Cosa è condiviso** e conferma che l’azienda può condividere queste email e ha informato le persone interessate. Tutti possono vedere se la condivisione è attiva.

Anche rendere obbligatori l’email o il calendario di lavoro di tutti attiva la condivisione. Poi ogni persona sceglie cos’altro condividere in **Le tue connessioni**. La prima condivisione di una nuova persona del team attende un’ora, così può prima mantenere qualcosa privato.

## Le tue connessioni

In **Cosa è condiviso**, **Le tue connessioni** elenca ogni connessione con un interruttore. Quelle di lavoro con il dominio della Fleet sono attive in partenza. Quelle con il dominio di un’altra azienda sono disattivate in partenza e riportano “Altra azienda, non condivisa”. Lo stesso vale per quelle con il dominio della tua azienda se la Fleet appartiene a un cliente. Le connessioni personali non vengono mai condivise. Se ne disattivi una, i contenuti che ha condiviso vengono ritirati.

Il calendario di un’altra persona che leggi accedendo con il tuo account appare con il suo nome ed è considerato personale.

Anche all’interno di una connessione attiva, ogni conversazione viene classificata. Lo Slack della tua azienda include solo le conversazioni con i colleghi. Solo una chat Slack Connect con un’altra azienda può riguardare il lavoro con i clienti. Le conversazioni personali, solo con colleghi, sensibili e automatiche restano escluse, a meno che tu non ne condivida una personalmente.

## Richiesto dalla Fleet

Chi amministra può rendere obbligatori **Email di lavoro** e **Calendario di lavoro** di tutti, con il dominio della Fleet, in **Richiesto dalla Fleet**, dopo aver confermato che l’azienda ha informato le persone interessate. Le email di lavoro appartengono all’azienda, come in qualsiasi CRM. Le connessioni obbligatorie sono indicate come "Richiesto dalla" tua Fleet e non possono essere disattivate. Le conversazioni che mantieni private restano private.

## Cosa viene condiviso con il team

- Conversazioni con i clienti: email di lavoro con persone esterne alla tua azienda, allegati inclusi. Se la tua casella email non consente di allegarli, la conversazione viene condivisa senza e indica "non disponibile".
- Riunioni con i clienti: una breve nota nella **Cronologia**, non la riunione vera e propria.
- Persone, organizzazioni e progetti di lavoro, con una breve cronologia. In **Cronologia**, **Miei** mostra le tue copie. **Team** aggiunge i contenuti condivisi con te dalle altre persone del team. Le copie dello stesso messaggio vengono conteggiate una sola volta e la tua copia mantiene le sue azioni. Passa il puntatore o tocca **via … +3** per vedere tutte le persone del team che hanno condiviso quel messaggio.
- Una piccola copia del logo di un’organizzazione e della foto di lavoro di una persona, presa da una ricerca, da Slack, LinkedIn, X, Salesflare o Microsoft. Mai immagini dai contatti Google, da WhatsApp, Telegram o Facebook, né immagini che hai modificato o rimosso.
- In una bacheca Team, le riunioni di un progetto, le note Zoom, le conversazioni Intercom e le chat. Le conversazioni sensibili, come quelle sugli accordi, e le chat solo con colleghi restano escluse.
- Il numero e le date delle attività del [brief del team](fleet.md#brief-requests) di una persona del team.
- Le risposte quando una persona del team chiede chi conosce qualcuno o vuole informazioni su una riunione. Scopri di più in [Fleet](fleet.md#answered-by-itself-in-a-work-fleet).
- [Apprendimenti del team](fleet.md#team-learnings): come lavora il team, senza nomi né dettagli sui clienti.

## Prima di scrivere a qualcuno

Quando scrivi a un cliente con cui una persona del team ha appena avuto uno scambio, sopra il campo del messaggio compare una nota discreta, per esempio "Ada gli ha scritto ieri". La nota appare nelle risposte della tua [Posta in arrivo](inbox.md), nelle bozze delle attività e nelle [nuove email](email-composer.md). Toccala per leggere cosa è stato condiviso. Non ritarda mai l’invio del messaggio.

La nota appare se una persona del team è stata l’ultima del gruppo a scrivere o incontrare quel cliente, negli ultimi 7 giorni, in una conversazione a cui non partecipi. Scompare dopo che gli hai scritto o l’hai incontrato.

Una riunione viene considerata solo se tutto il team può leggere la riunione stessa, per esempio perché si trova su una bacheca condivisa, e la persona del team è stata invitata.

La funzione usa solo ciò che è già disponibile a tutto il team negli account di lavoro dell’azienda della Fleet. Se sposti una conversazione in Personale, la nota non appare. Se due Fleet usano lo stesso dominio email, la nota appare solo negli account che hai assegnato all’azienda di quella Fleet. Per le conversazioni private, personali, sensibili o condivise con persone specifiche la nota non appare. Non appare nemmeno per chi ha lasciato il team o ha smesso di condividere, né se la condivisione della Fleet è disattivata.

## Esclusi dalla condivisione automatica

- Conversazioni sensibili: acquisto o vendita di un’azienda, investimenti, trattative, risorse umane e assunzioni, questioni legali, salute, denaro e sicurezza. Non viene condiviso nemmeno il fatto che esistano.
- Email automatiche: ricevute, fatture, avvisi, newsletter e fatture dei fornitori.
- Conversazioni solo con colleghi, email personali e contenuti provenienti da account personali. I contenuti personali non vengono mai condivisi, nemmeno se tocchi Team.
- Tutto ciò che hai contrassegnato con **Mantieni privato**, oltre a bacheche e progetti impostati su Solo tu.
- Una persona che per te è personale, come un familiare o un’amicizia, e le sue email. Un progetto a cui partecipa viene comunque condiviso insieme alla sua bacheca, senza includere la persona.

Ogni conversazione viene classificata in base al contenuto, ma la classificazione può essere sbagliata. Controlla cosa verrebbe condiviso e usa **Mantieni privato** per correggere eventuali errori. Se condividi tu una conversazione con il team o con persone specifiche, questa scelta prevale sull’etichetta di contenuto sensibile. Controlla quindi chi può vederla.

## Condividere una bacheca con persone specifiche

Nel menu **⋯** di una bacheca, tocca **Condividi bacheca…** e scegli le persone del team. Solo loro riceveranno i progetti della bacheca con la cronologia completa: email, riunioni e note Zoom, conversazioni Intercom, chat, attività e spostamenti. Verranno condivise anche le conversazioni sensibili, come quelle sugli accordi.

Le conversazioni personali e quelle solo con colleghi restano escluse, così come i tuoi familiari e le tue amicizie, le email automatiche e le connessioni che non hai selezionato.

- Anche i progetti aggiunti in seguito alla bacheca vengono condivisi. Se un progetto viene rimosso dalla bacheca, la condivisione viene ritirata.
- Se rimuovi una persona o non selezioni nessuno, la condivisione viene ritirata dalla sua Machine.
- Per condividere una singola conversazione con persone specifiche, tocca la sua etichetta, poi **Condividi con…**. Puoi includere email di lavoro sensibili o automatiche, ma non conversazioni personali o solo con colleghi.

## In caso di dubbio, aspetta

Se la tua Machine non è sicura, non condivide. Le conversazioni in dubbio restano in **Condividere questi?**, raggruppate per tipo, per esempio "Scambi con partner e annunci", ciascuna con una proposta:

- **Condividi con il team**: tutte le persone della Fleet.
- **Condividi con…**: solo le persone del team che scegli, per esempio una persona della bacheca per le trattative con investitori.
- **Mantieni privato**: la conversazione resta solo tua.

Basta un tocco per decidere per un intero gruppo. Apri il gruppo per deselezionare le conversazioni che vuoi decidere una per una.

Le conversazioni su acquisto, vendita o investimenti in un’azienda e le questioni relative al consiglio di amministrazione sono sensibili, quindi non restano in attesa qui. Le normali attività con un’azienda partner riguardano il lavoro con i clienti.

## Prima della prima condivisione

La prima condivisione avviene automaticamente un’ora dopo che la tua Machine te lo comunica. Durante quell’ora, apri **Fleet** e poi **Cosa è condiviso** per vedere, per organizzazione, i thread con i clienti che verrebbero condivisi. Tocca **Mantieni privato** per uno di essi oppure **Condividi ora** per condividerli subito. Chi amministra può vedere chi non ha ancora condiviso.

## Cosa è condiviso

Quando la condivisione è attiva, **Fleet** › **Cosa è condiviso** mostra tutto: il numero di elementi per tipo, ogni thread condiviso e il motivo della condivisione, quelli in **Condividere questi?** e ciò che mantieni privato. Tocca un oggetto per leggerlo. Puoi aprire questa pagina anche da **Impostazioni** e dall’etichetta di ogni thread.

Una nuova conversazione con un cliente attende un’ora prima di essere condivisa, così hai il tempo di cambiare idea. Dopo, viene condivisa entro mezz’ora. La revoca della condivisione e l’opzione **Mantieni privato** vengono applicate al team entro 5 minuti.

## Annullare la condivisione

Tocca l’etichetta **Team** su una conversazione, poi **Annulla condivisione**. La Machine di ogni persona del team elimina la conversazione, i suoi allegati e le relative voci nella cronologia, oppure lo fa quando torna online. Qualcuno potrebbe averla già letta.

Se selezioni **Mantieni privato** per una persona, un’organizzazione o un progetto, ne annulli la condivisione completa.

Se mantieni private due conversazioni con la stessa azienda, la tua Machine ti chiede una volta se vuoi mantenere sempre privata quell’azienda.

## Chi può vederlo

Solo le Machine delle altre persone del team. I contenuti sono crittografati end-to-end. The Machine Network li trasmette, ma non può leggerli.

## Accesso di nuove persone e nuovi dispositivi

Chi amministra autorizza ogni persona una sola volta. La richiesta appare in **Attività** per tutte le persone che amministrano, e vale la prima risposta. Dopo, non servono altre approvazioni per condividere.

Nel frattempo, nel Graph e nella Fleet della nuova persona viene indicato quali persone che amministrano devono ancora approvare la richiesta. **Miei** e **Team** appaiono pochi secondi dopo l’approvazione, senza ricaricare la pagina.

Una nuova Machine di una persona già nel team riceve il Graph del team dopo 24 ore. Nel frattempo, chi amministra può toccare **Non suo** per escluderlo.

## Quando una persona lascia il team

Da quel momento non riceve più nuovi contenuti. Quelli che ha condiviso restano al team. Chi amministra può anche **Escludi** una persona e **Condividi di nuovo** in seguito.

## Disattivare la condivisione per tutti

Chi amministra disattiva **Condividi il Graph in questa Fleet** in **Cosa è condiviso**. Non verranno condivisi nuovi contenuti e la pagina lo indicherà.

**Disattiva** mantiene i contenuti già ricevuti dalle altre persone del team. **Disattiva e rimuovi i dati condivisi** fa sì che ogni Machine li elimini. Quando la condivisione viene riattivata, ogni persona controlla di nuovo i contenuti prima che vengano condivisi.

## Smettere di condividere il proprio lavoro

Disattiva le connessioni in **Le tue connessioni**, a meno che la Fleet non le renda obbligatorie. I contenuti che hanno condiviso vengono ritirati.

Vedi anche [Fleet](fleet.md) e [Sicurezza e privacy](security-and-privacy.md).
