---
title: Progetti
area: graph
summary: Quello che succede, trovato nei tuoi messaggi o aggiunto a mano, su bacheche con fasi come le trattative in un CRM.
code: machine/graph/core.py, machine/people/crm.py, dashboard.html
order: 4
translated: 15f12f6a021257ba
---
La tua Machine assegna un nome ai progetti in base all’argomento dei tuoi messaggi. I messaggi che sembrano collegati a un progetto vengono indicati come «probabilmente collegati». Se rinomini un progetto con il nome di un altro progetto dalla sua pagina, i due si uniscono. In caso contrario, **Modifica** ti avvisa che il nome è già in uso. Puoi anche gestire i progetti a mano, come le trattative in un CRM.

## Aggiungere un progetto

**Nuovo progetto** in cima a una bacheca, **+ Aggiungi** sotto una fase, **Nuovo progetto** in cima all’elenco, **+** nella barra in alto sul telefono oppure dalla pagina di una persona o di un’organizzazione.

Assegna un nome al progetto e scegli una bacheca e una fase. In alternativa, seleziona **+ Nuova bacheca**, assegnale un nome, controlla le fasi suggerite dalla Machine e rimuovine una o aggiungine altre. Quando salvi, il progetto passa alla prima fase. Puoi anche scegliere un’organizzazione, cercandola nel tuo Graph oppure selezionando **Aggiungi** per crearne una nuova, un valore, una data di chiusura prevista, persone e note. I progetti già presenti nel tuo Graph con un nome simile vengono mostrati per primi.

## Modificare, vincere o perdere un progetto

- **Modifica** nella pagina di un progetto, oppure **Modifica** nel menu **⋯** della bacheca (o premi E), ti permette di cambiare tutti i dati indicati sopra. **Salva** si attiva quando apporti una modifica. Se un progetto non è in una bacheca, nella sua pagina trovi **Mettilo su una bacheca**. Se non hai ancora creato bacheche, ne viene creata una nuova.
- Per una trattativa, puoi selezionare **Vinto** o **Perso** e indicare il motivo. Le trattative sono i progetti con un valore o una data di chiusura prevista, oppure quelli che si trovano in una bacheca che ne contiene uno. Vinto sposta il progetto all’ultima fase della bacheca, mentre Perso lo sposta in «In stallo» o «Rifiutato». Per gli altri progetti, seleziona **Fatto**. **Riapri** annulla l’operazione.
- **Archivia** rimuove il progetto dalla bacheca e dagli elenchi. Un nuovo messaggio sul progetto lo fa ricomparire.
- **Elimina** rimuove il progetto definitivamente, ma i messaggi e le persone restano.

## Descrizione

Una o due frasi sotto il nome del progetto per spiegare di cosa si tratta e a che punto è. La tua Machine la scrive in base ai messaggi, alle attività, alle promesse, ai fatti e alla fase del progetto, e la aggiorna quando qualcosa cambia, per esempio quando arriva un nuovo messaggio, il progetto passa a un’altra fase o viene vinto o perso. Se non ha ancora informazioni specifiche da indicare, non mostra nulla.

Puoi modificarla in **Descrizione**, nella sezione **Modifica** del progetto. Da quel momento, la descrizione è tua: viene indicato «Modificata da te» e la tua Machine non la modifica. Seleziona **Tienila aggiornata**, sotto la descrizione o in **Modifica**, per restituirla alla tua Machine. Se la salvi vuota, non viene mostrato nulla.

In un progetto Work condiviso, il tuo team vede la descrizione solo se vede anche tutte le informazioni su cui si basa. Le modifiche che fai tu restano visibili solo a te.

## Spostare un progetto

Trascina il progetto in qualsiasi punto della colonna di un’altra fase, anche molto in basso in una colonna lunga. Se trascini vicino al bordo di una bacheca a scorrimento orizzontale, anche la bacheca scorre. Sul telefono o usando la tastiera, apri **⋯** e seleziona **Sposta in**. La fase che scegli resta quella del progetto finché un messaggio più recente non lo sposta.

**Fasi**, in cima a una bacheca, mostra solo le fasi che scegli per quella bacheca. Seleziona **Cancella** per mostrarle di nuovo tutte.

Sotto una fase, «4 senza risposta da più di 10 giorni»: toccala per mostrare solo quei progetti, nella bacheca e nell’elenco. Toccala di nuovo per mostrarli tutti.

Ogni scheda mostra il prossimo passaggio, il motivo e la data dello spostamento, e nell’angolo quanto tempo è passato dall’ultimo contatto, per esempio «3g» o «oggi». Se molti nomi iniziano allo stesso modo, per esempio «Vendita: Acme», con Acme come organizzazione, la scheda mostra solo «Acme».

Quando viene prenotata una chiamata per il progetto, la data della chiamata sostituisce il prossimo passaggio precedente. Dopo la chiamata, la tua Machine controlla le note e i messaggi più recenti per trovare il prossimo passaggio. Quello precedente resta nascosto mentre la tua Machine controlla. Se sposti il progetto, la fase che hai scelto resta invariata, ma il controllo può comunque aggiornare il prossimo passaggio.

Il conteggio dei messaggi senza risposta parte dall’ultimo messaggio che hai inviato sul progetto. Una nuova risposta azzera il conteggio.

## Dividere un progetto

Se un progetto comprende più attività distinte, seleziona **Dividi…** nel menu **⋯**. La tua Machine propone da due a quattro nuovi progetti, ognuno con un nome, una breve descrizione e l’indicazione delle conversazioni, delle attività e delle persone da assegnare. Per ora non cambia nulla: rinomina i progetti, sposta gli elementi da una parte all’altra, lasciali nel progetto originale o rimuovili, poi conferma.

I nuovi progetti vengono creati nella stessa bacheca e fase dell’originale e condivisi con le stesse persone, mai con altre. La pagina indica poi in quali progetti è stato diviso quello originale e mostra **Annulla**, che ripristina tutto.

## Un progetto per ogni attività

Un progetto riguarda un’attività con le stesse persone o un unico obiettivo, come una trattativa con un partner e un cliente o una festa. Messaggi dello stesso tipo inviati a molte persone diverse, come inviti, proposte o candidature, non costituiscono un unico progetto. Ogni persona che risponde ha un progetto a sé, mentre i messaggi senza risposta non vengono inclusi nei progetti.

La tua Machine non aggiunge una nuova conversazione a un progetto che contiene già più contatti distinti tra loro, senza persone in comune. Inoltre, quando un controllo assegna un nuovo progetto a un’email o a una conversazione Slack già inclusa in un progetto su una bacheca, la conversazione resta in quel progetto: una conversazione, una scheda. Le tue scelte hanno sempre la precedenza.

Se due progetti in una bacheca sembrano uguali, scegli **Unisci** o **Tienili entrambi**. Unire i progetti combina messaggi, persone, attività e spostamenti. Mantiene la fase che hai scelto, se ne hai scelta una, e il prossimo passaggio più recente. **Annulla** ripristina i due progetti.

Se un progetto contiene già molti contatti distinti, la sua pagina lo indica, per esempio «Include 40 contatti distinti, 35 senza risposta». **Dividi…** propone un progetto per ogni contatto che ha risposto, aggiungendolo al suo progetto se ne ha già uno, e rimuove i messaggi senza risposta. Non viene eliminato nulla e **Annulla** ripristina tutto. Seleziona **Mantieni unito** per lasciarlo com’è.

## Attività di un progetto

Un’attività può appartenere a un solo progetto. La tua Machine la assegna quando la conversazione o le persone a cui si riferisce sono incluse in un unico progetto aperto. Il nome del progetto appare sotto il titolo dell’attività. **Progetto**, in **Dettagli** dell’attività, oppure **Metti su un progetto** nel menu dei comandi (Ctrl K), ti permette di cambiare progetto o rimuoverlo. La scelta resta invariata.

La pagina di un progetto mostra le sue attività in **Attività**, prima quelle aperte. La bacheca indica quante attività sono aperte. In **Documenti** trovi i documenti collegati dai suoi messaggi o che riportano il suo nome ([Documenti](docs.md#on-people-and-projects)). Collegare un’attività a un progetto condiviso non condivide altro: il tuo team continua a vedere solo ciò che proviene dai messaggi condivisi.

Una volta a settimana, la tua Machine cerca i progetti inattivi: nessuna novità da almeno 10 giorni, nessuna attività aperta e nessuna promessa. Per al massimo tre progetti aggiunge un’attività con un prossimo passaggio specifico, per esempio «Invia a Sam il modulo d’ordine firmato», collegata al messaggio da cui ha ricavato l’informazione. Se non trova un passaggio chiaro, non aggiunge nulla. Seleziona **Scarta** per non ricevere altri suggerimenti per quel progetto per quattro settimane.

Se il passaggio consiste in qualcosa che ti hanno chiesto per iscritto, come un piano o delle risposte, l’attività viene contrassegnata come **Preparata**. Non viene inviato nulla finché non approvi. Tutto il resto, come una decisione o un’attività da svolgere di persona, resta a te.

## Organizzazione di un progetto

Ogni progetto può essere collegato a un’organizzazione. La pagina del progetto, l’elenco e la bacheca la mostrano con un link.

Se non ne hai scelta una, la tua Machine la assegna in base alle persone e ai messaggi del progetto, escludendo i tuoi colleghi. Lo fa solo quando è chiaro che un’organizzazione rappresenta l’altra parte. Gli indirizzi email personali, come Gmail, non vengono mai considerati e un progetto con diverse aziende non viene collegato a nessuna. Nel modulo del progetto compare allora «Dalle sue persone».

La tua Machine aspetta anche che tu abbia scritto a qualcuno di quell’organizzazione o l’abbia incontrato, così un’email di una persona sconosciuta non assegna la sua organizzazione al progetto.

Poi un controllo verifica che l’organizzazione corrisponda all’argomento del progetto. Se è solo il luogo in cui lavora una persona coinvolta, per esempio il datore di lavoro di un amico che organizza un concerto, viene rimossa.

La scelta che fai in **Modifica** resta invariata, anche se rimuovi l’organizzazione. **Stessa organizzazione di…** raggruppa i progetti di un’organizzazione, mentre **Separa** li divide di nuovo.

## Bacheche

Raggruppa i progetti dello stesso tipo in fasi, come in una pipeline di valutazione. Il menu **⋯** di una bacheca contiene **Modifica bacheca** (nome, fasi e progetti inclusi), **Apri su questa bacheca** e **Nuova bacheca**.

I controlli continuano ad aggiungere i progetti pertinenti e ad assegnarli a una fase. Se la tua Machine non è sicura, la bacheca mostra «2 progetti potrebbero essere adatti»: seleziona **Aggiungi** o **Escludi**. Seleziona alcune caselle o **Seleziona tutto** per gestire più progetti insieme. Se cambi idea, seleziona subito **Annulla**. Quando aggiungi un progetto che comprende più controparti, viene creato un progetto per ciascuna.

Una nuova bacheca, o una bacheca suggerita che salvi, esamina una volta tutta la tua cronologia. Crea un progetto per ogni organizzazione pertinente e lo assegna a una fase. Mentre lavora, nell’intestazione compare «Esame della cronologia…», poi viene indicato quanti progetti ha aggiunto e quanti sono in attesa di una tua decisione. Una bacheca Solo tu mantiene privati i progetti che trova.

**Ricontatti…** nel menu **⋯** di una bacheca invia automaticamente un messaggio di ricontatto se qualcuno non risponde. Consulta [Ricontatti](follow-ups.md).

## Completamento

**Fatto quando**, nella sezione **Modifica** di qualsiasi progetto, anche se non è in una bacheca, descrive in parole semplici quando il progetto è completo e quale prova lo conferma: **Una pagina online** (la Machine apre il link ricevuto nel messaggio e controlla che rimandi a te) oppure **Il loro messaggio**. I controlli suggeriscono un criterio per le inserzioni dei partner.

Un controllo sposta un progetto all’ultima fase solo quando trova la prova indicata, che viene collegata alla pagina del progetto. Se il progetto non è in una bacheca, viene invece contrassegnato come fatto. Puoi selezionare **Annulla** nel menu **⋯** del progetto, in Modifiche recenti.

Se in seguito modifichi **Fatto quando** e la prova di un progetto completato non corrisponde più, il progetto viene riaperto e la sua attività segue il nuovo criterio. Puoi comunque selezionare manualmente **Fatto** o **Vinto**. La pagina mostra anche cosa impedisce di completare il progetto, per esempio nessuna risposta da più di 10 giorni o una promessa scaduta, e aggiunge un’attività al riguardo se non ce n’è già una. Il controllo viene eseguito ogni giorno lavorativo, anche se non sono arrivati nuovi messaggi. Non viene inviato nulla senza la tua approvazione.

## Pipeline

**Pipeline**, in cima a una bacheca, somma il valore dei progetti aperti per fase e mostra l’importo che dovrebbe chiudersi ogni mese, in base alle date di chiusura previste. I progetti vinti, persi o in stallo non sono considerati aperti. Il valore dei progetti vinti questo mese viene mostrato separatamente.

I valori sono espressi in euro, a meno che la tua Machine non sia impostata su un’altra valuta. Se in Filtri selezioni **Proprietario**, vengono conteggiati solo i tuoi progetti.

## Bacheca di un collega

In **Team**, le bacheche condivise dai tuoi colleghi compaiono accanto alle tue. Vengono mostrate per prime quelle con più progetti in comune con te. Nell’intestazione trovi il nome della persona a cui appartiene la bacheca e con chi è condivisa: con tutto il team («Bacheca di Ada, condivisa con il team») oppure solo con i colleghi scelti («Ada ha condiviso questa bacheca con te»).

Ogni progetto mostra l’ultimo aggiornamento e la relativa data: l’ultima riga condivisa con il team oppure, se è più recente, l’ultimo spostamento. In una bacheca con progetti di più colleghi, la riga indica anche a chi appartiene il progetto («di Ada»).

La bacheca di un collega può contenere meno progetti di quanti ne veda lui: un progetto mantenuto privato o con una conversazione personale non lascia mai la sua Machine. Una persona che per lui è Personale non viene inclusa nei progetti condivisi. Nella tua bacheca, l’intestazione mostra «Condivisa con il team» e quanti progetti restano visibili solo a te. Questi progetti hanno un lucchetto.

**Miei**, **Tocca a me** e **Tutti** determinano quali progetti mostra una bacheca condivisa e cosa appare nell’elenco dei progetti di Team. Miei mostra i progetti che ti riguardano: una conversazione, un progetto di cui sei proprietario o una tua attività. Tocca a me mostra i progetti in attesa di un tuo intervento: quelli con un’attività aperta o una conversazione in cui l’ultimo messaggio è stato scritto a te.

Ogni progetto appare come nella bacheca del proprietario, nello stesso ordine: organizzazione, tempo trascorso dall’ultima riga condivisa, prossimo passaggio e «Nessuna risposta da N giorni». I prossimi passaggi e i motivi ricavati da messaggi privati non vengono mostrati. Le altre fasi sono raccolte sotto **Mostra altri N**. Nulla di tutto questo modifica ciò che viene condiviso.

In qualsiasi bacheca, se un progetto ha lo stesso nome della bacheca, il nome della bacheca non viene mostrato nella scheda. Per esempio, «Inserzioni: Acme» appare come «Acme» nella bacheca Inserzioni.
