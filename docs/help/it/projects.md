---
title: Progetti
area: graph
summary: Quello che succede, individuato nei tuoi messaggi o aggiunto a mano, organizzato in bacheche con fasi come le trattative in un CRM.
code: machine/graph/core.py, machine/people/crm.py, dashboard.html
order: 4
translated: c7aba56e6076f28e
---
La tua Machine assegna un nome ai progetti in base all’argomento dei tuoi messaggi. I messaggi che sembrano appartenere a un progetto vengono indicati come «probabilmente collegati». Se rinomini un progetto con il nome di un altro progetto nella sua pagina, i due vengono uniti; **Modifica** ti avvisa invece che il nome è già in uso. Puoi anche gestirli a mano, come le trattative in un CRM.

## Aggiungere un progetto

**Nuovo progetto** in cima a una bacheca, **+ Aggiungi** sotto una fase, **Nuovo progetto** in cima all’elenco, **+** nella barra superiore del telefono, oppure dalla pagina di una persona o di un’organizzazione.

Assegna un nome al progetto e scegli una bacheca e una fase (oppure **+ Nuova bacheca**: assegnale un nome, controlla le fasi che The Machine ti suggerisce, rimuovine una o aggiungine una personalizzata. Quando salvi, il progetto viene inserito nella prima fase), un’organizzazione (cercala nel tuo Graph oppure seleziona **Aggiungi** per crearne una), un valore, una data di chiusura prevista, persone e note. I progetti già presenti nel tuo Graph con un nome simile vengono mostrati per primi.

## Modificare, vincere o perdere un progetto

- **Modifica** nella pagina di un progetto, oppure **Modifica** nel menu **⋯** della bacheca (o premi E), ti permette di modificare tutti i dati elencati sopra. **Salva** si attiva quando apporti una modifica. Se un progetto non è in una bacheca, nella sua pagina trovi **Mettilo su una bacheca**; se non hai ancora bacheche, ne viene creata una nuova.
- **Vinto** o **Perso**, con il motivo, per una trattativa: per i progetti con un valore o una data di chiusura prevista, oppure che si trovano in una bacheca che ne contiene uno. Vinto sposta il progetto nell’ultima fase della bacheca, Perso in Bloccato o Rifiutato. Per gli altri progetti, scegli **Fatto**. **Riapri** annulla l’azione.
- **Archivia** rimuove il progetto dalla bacheca e dagli elenchi; un nuovo messaggio sul progetto lo ripristina.
- **Elimina** lo rimuove definitivamente, ma i messaggi e le persone restano.

## Descrizione

Una o due frasi sotto il nome del progetto, che spiegano di cosa si tratta e a che punto è. La tua Machine la scrive usando i messaggi, le attività, le promesse, i fatti e la fase del progetto. La aggiorna quando qualcosa cambia, per esempio quando arriva un nuovo messaggio, il progetto passa a un’altra fase oppure viene vinto o perso. Se non ci sono ancora informazioni specifiche da indicare, non mostra alcuna descrizione.

Puoi modificarla da **Descrizione** in **Modifica** nel progetto. Da quel momento è tua: compare «Modificata da te» e la tua Machine non la cambia. Con **Tienila aggiornata**, sotto la descrizione o in **Modifica**, gliela affidi di nuovo. Se la salvi vuota, non viene mostrata.

In un progetto di lavoro condiviso, il tuo team vede la descrizione solo se anche tutte le informazioni su cui si basa sono state condivise con loro. Le modifiche che fai tu restano private.

## Spostare un progetto

Trascinalo su un’altra colonna, anche in fondo a una colonna lunga. Se ti avvicini al bordo di una bacheca che scorre in orizzontale, la bacheca scorre con te. Sul telefono o con la tastiera, usa **⋯**, poi **Sposta in**. La fase che scegli resta quella attiva finché un messaggio più recente non sposta di nuovo il progetto.

**Fasi**, in cima a una bacheca, mostra solo le fasi che scegli, per quella bacheca. **Cancella** le mostra di nuovo tutte.

«4 senza risposta da oltre 10 giorni» sotto una fase: toccalo per mostrare solo quei progetti, nella bacheca e nell’elenco. Toccalo di nuovo per mostrarli tutti.

Ogni scheda mostra il prossimo passo, il motivo e la data dello spostamento e, nell’angolo, quanto tempo è passato dall’ultimo contatto, per esempio «3g» o «oggi». Se il nome di un progetto inizia come quello di molti altri, per esempio «Vendita: Acme» con Acme come organizzazione, viene mostrato come «Acme».

Quando è stata fissata una chiamata per il progetto, la sua data sostituisce il prossimo passo precedente. Dopo la chiamata, la tua Machine controlla le note e i messaggi più recenti per individuare il prossimo passo. Mentre controlla, il vecchio passo non viene mostrato. Se sposti tu un progetto, la fase che hai scelto resta quella attiva, ma un controllo può comunque aggiornare il prossimo passo.

Il conteggio dei messaggi senza risposta parte dall’ultimo messaggio che hai inviato sul progetto. Una risposta più recente azzera il conteggio.

## Dividere un progetto

Se un progetto contiene più attività diverse, **Dividi…** nel menu **⋯** chiede alla tua Machine di creare da due a quattro nuovi progetti. Per ognuno propone un nome, una breve descrizione e indica quali conversazioni, attività e persone assegnarvi. Per ora non cambia nulla: puoi rinominare i progetti, spostare gli elementi da una parte all’altra, lasciarli nel progetto originale o rimuoverli, poi confermare.

I nuovi progetti vengono inseriti nella stessa bacheca e fase e condivisi con le stesse persone del progetto originale, mai con altre. Nella pagina del progetto originale viene poi indicato in quali progetti è stato diviso, con **Annulla** per ripristinare tutto.

## Un progetto per ogni attività

Un progetto riguarda una sola attività con le stesse persone oppure un solo obiettivo, come una trattativa con un partner e un cliente o una festa. Lo stesso tipo di messaggio inviato a molte persone diverse, come inviti, proposte o candidature, non è un unico progetto: ogni persona che risponde ha il proprio progetto e i messaggi senza risposta restano fuori dai progetti.

La tua Machine non aggiunge una nuova conversazione a un progetto che contiene già diversi contatti separati tra loro, con cui non ha persone in comune. Inoltre, quando un controllo individua un nuovo progetto per un’email o una conversazione Slack che è già collegata a un progetto in una bacheca, la conversazione resta in quel progetto: una conversazione, una scheda. Le scelte che fai tu hanno sempre la precedenza.

Se due progetti in una bacheca sembrano uguali, scegli **Unisci** o **Tienili entrambi**. Unendoli, vengono riuniti i messaggi, le persone, le attività e gli spostamenti. Viene mantenuta la fase che hai scelto, se ne hai scelta una, e il prossimo passo più recente. **Annulla** ripristina i due progetti.

Se un progetto contiene già molti contatti separati, nella sua pagina viene indicato, per esempio: «Contiene 40 contatti separati, 35 non hanno mai risposto». **Dividi…** propone di creare un progetto per ogni contatto che ha risposto, aggiungendolo al suo progetto se ne ha già uno, e rimuove i messaggi senza risposta. Non viene eliminato nulla e **Annulla** ripristina tutto. **Mantieni unito** lascia il progetto com’è.

## Attività di un progetto

Un’attività può appartenere a un solo progetto. La tua Machine la assegna quando la conversazione o le persone a cui si riferisce appartengono a un unico progetto aperto. Il nome del progetto compare sotto il titolo dell’attività. **Progetto** in **Dettagli** dell’attività, oppure **Metti su un progetto** nel menu dei comandi (Ctrl K), ti permette di cambiarlo o rimuoverlo. La scelta che fai resta attiva.

La pagina di un progetto elenca le sue attività in **Attività**, prima quelle aperte, e la bacheca indica quante sono ancora aperte. In **Documenti** trovi i file e i link presenti nei suoi messaggi, oltre a documenti e note che portano il suo nome o lo riguardano ([Documenti](docs.md#on-people-and-projects)). Collegare un’attività a un progetto condiviso non condivide altro: il tuo team continua a vedere solo ciò che proviene dai messaggi condivisi.

Una volta alla settimana, la tua Machine cerca i progetti fermi: nessuna novità da almeno 10 giorni, nessuna attività aperta e nessuna promessa. Per non più di tre progetti, aggiunge un’attività con un prossimo passo concreto, per esempio «Invia a Sam il modulo d’ordine firmato», collegandola al messaggio da cui riprende. Se non trova un passo chiaro, non aggiunge nulla. Se scarti un suggerimento, il progetto non viene proposto di nuovo per quattro settimane.

Se il passo consiste in qualcosa che ti hanno chiesto per iscritto, come un piano o delle risposte, l’attività viene indicata come **Preparata**. Non viene inviato nulla finché non approvi. Tutto il resto, come una scelta o qualcosa da fare di persona, resta a tuo carico.

## Organizzazione di un progetto

Ogni progetto può essere collegato a un’organizzazione. Il suo nome e un link vengono mostrati nella pagina, nell’elenco e nella bacheca.

Se nessuno ne ha scelta una, la tua Machine la assegna in base alle persone del progetto e ai suoi messaggi, escludendo i tuoi colleghi. Lo fa solo se è chiaro quale organizzazione rappresenta l’altra parte: un indirizzo email personale, come Gmail, non conta mai e un progetto con più aziende resta senza organizzazione. Nel modulo del progetto compare allora «Dalle persone del progetto».

Aspetta anche che tu abbia scritto a qualcuno di quell’organizzazione o l’abbia incontrato, così un’email ricevuta da una persona sconosciuta non assegna la sua organizzazione al progetto.

Un controllo verifica poi che l’organizzazione corrisponda all’argomento del progetto: se è solo il posto in cui lavora una persona coinvolta, per esempio il datore di lavoro di un amico che organizza un concerto, viene rimossa.

La scelta che fai in **Modifica** resta sempre attiva, anche se rimuovi l’organizzazione. **Stessa organizzazione di…** sposta i progetti di un’organizzazione insieme, mentre **Separa** li sposta di nuovo nelle rispettive bacheche.

## Bacheche

Progetti dello stesso tipo organizzati in fasi, come in una pipeline di valutazione. **⋯** su una bacheca: **Modifica bacheca** (nome, fasi e progetti inclusi), **Apri su questa bacheca** e **Nuova bacheca**.

I controlli continuano ad aggiungere i progetti adatti e a inserirli in una fase. Se non sono sicuri, la bacheca mostra «2 progetti potrebbero appartenere a questa bacheca»: scegli **Aggiungi** oppure **Escludi**. Seleziona alcuni progetti o **Seleziona tutto** per gestirli insieme. Se cambi idea, puoi usare subito **Annulla**. Quando aggiungi un progetto che raggruppa diverse controparti, viene creato un progetto per ogni controparte.

Una nuova bacheca, oppure una bacheca suggerita che salvi, esamina una volta tutta la tua cronologia. Crea un progetto per ogni organizzazione adatta e lo inserisce in una fase. Mentre lavora, nell’intestazione compare «Analisi della cronologia in corso…»; al termine, mostra quanti progetti ha aggiunto e quanti aspettano una tua conferma. I progetti trovati in una bacheca Solo tu restano visibili solo a te.

**Ricontatti…** nel menu **⋯** di una bacheca invia automaticamente un sollecito se qualcuno non risponde. Scopri di più in [Ricontatti](follow-ups.md).

## Fatto quando

**Fatto quando**, in **Modifica** su qualsiasi progetto, dentro o fuori da una bacheca, indica in parole semplici cosa lo conclude e quale prova lo dimostra: **Una pagina online** (The Machine apre il link ricevuto nel messaggio e verifica che rimandi a te) oppure **Il loro messaggio**. Per gli annunci di partner, i controlli suggeriscono un’opzione.

Un controllo sposta un progetto all’ultima fase solo quando trova la prova indicata, che viene collegata nella sua pagina. Se il progetto non è in una bacheca, viene invece contrassegnato come fatto. Puoi usare **Annulla** nel menu **⋯**, sotto Modifiche recenti.

Se in seguito modifichi **Fatto quando** e la prova non corrisponde più a un progetto completato, il progetto viene riaperto e la sua attività si aggiorna di conseguenza. Puoi sempre scegliere manualmente **Fatto** o **Vinto**. Nella pagina vengono mostrati anche gli ostacoli, per esempio nessuna risposta da oltre 10 giorni o una promessa scaduta, e viene aggiunta un’attività se il progetto non ne ha già una. Il controllo viene eseguito ogni giorno lavorativo, anche se non sono arrivati nuovi messaggi. Non viene inviato nulla senza il tuo consenso.

## Pipeline

**Pipeline**, in cima a una bacheca, somma il valore dei progetti aperti per fase e mostra quanto ci si aspetta di concludere ogni mese, in base alle date di chiusura. I progetti vinti, persi o bloccati non sono aperti; il valore dei progetti vinti questo mese viene mostrato a parte.

I valori sono in euro, a meno che la tua Machine non sia impostata su un’altra valuta. Se in **Filtro** attivi **Proprietario**, vengono conteggiati solo i tuoi progetti.

## Bacheca di un membro del team

In **Team**, le bacheche che i tuoi colleghi condividono compaiono accanto alle tue, a partire da quelle con più progetti che ti riguardano. Nell’intestazione trovi il nome della persona a cui appartiene la bacheca e con chi è condivisa: con tutto il team («Bacheca di Ada, condivisa con il team») oppure solo con le persone scelte («Ada ha condiviso questa bacheca con te»).

Ogni progetto mostra l’ultimo aggiornamento e la relativa data: la riga più recente condivisa con il team oppure il suo ultimo spostamento, se avvenuto dopo. In una bacheca con progetti di più colleghi, la riga termina con il nome della persona a cui appartiene («di Ada»).

La bacheca di un collega può contenere meno progetti di quelli che vede: un progetto che ha tenuto privato, o che contiene una conversazione personale, non lascia mai la sua Machine. Una persona che per lui è un contatto personale resta esclusa dai progetti condivisi. Nella tua bacheca, l’intestazione indica «Condivisa con il team» e quanti progetti restano privati; questi progetti hanno un lucchetto.

**Miei**, **Tocca a me** e **Tutti** determinano cosa mostra una bacheca condivisa e cosa compare nell’elenco dei progetti del team. Miei mostra i progetti che ti riguardano: una conversazione, un progetto di cui sei proprietario o una tua attività. Tocca a me mostra ciò che richiede il tuo intervento: un’attività aperta sul progetto oppure una conversazione in cui l’ultimo messaggio è stato scritto a te.

Ogni progetto viene mostrato come nella bacheca della persona a cui appartiene, nello stesso ordine: organizzazione, tempo trascorso dall’ultima riga condivisa, prossimo passo e «Nessuna risposta da N giorni». Un prossimo passo o un motivo ricavati da un messaggio che resta privato non vengono mostrati. Il resto di una fase è raccolto in **Mostra altri N**. Nulla di tutto questo modifica ciò che è condiviso.

In qualsiasi bacheca, un progetto che ha lo stesso nome della bacheca viene mostrato senza quel nome. Per esempio, «Annunci: Acme» compare come «Acme» nella bacheca Annunci.
