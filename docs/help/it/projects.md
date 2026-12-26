---
title: Progetti
area: graph
summary: Quello che sta succedendo, trovato nei tuoi messaggi o aggiunto a mano, su bacheche con fasi come le trattative in un CRM.
code: machine/graph/core.py, machine/people/crm.py, dashboard.html
order: 4
translated: 896b0887ab069929
---
La tua Machine dà un nome ai progetti in base all’argomento dei tuoi messaggi. I messaggi che sembrano collegati vengono indicati come «probabilmente collegati». Se rinomini un progetto con il nome di un altro progetto dalla sua pagina, i due vengono uniti; **Modifica** ti avvisa che il nome è già in uso. Puoi anche gestirli a mano, come le trattative in un CRM.

## Aggiungere un progetto

**Nuovo progetto** in cima a una bacheca, **+ Aggiungi** sotto una fase, **Nuovo progetto** in cima all’elenco, **+** nella barra superiore sul telefono, oppure dalla pagina di una persona o di un’organizzazione.

Assegna un nome, scegli una bacheca e una fase (oppure **+ Nuova bacheca**: dalle un nome, controlla le fasi suggerite dalla Machine, rimuovine una o aggiungine altre. Quando salvi, il progetto passa alla prima fase), un’organizzazione (cercala nel tuo Graph oppure **Aggiungi** una nuova), un valore, una data di chiusura prevista, persone e note. I progetti già presenti nel tuo Graph con un nome simile vengono mostrati per primi.

## Modificare, vincere o perdere un progetto

- **Modifica** nella pagina di un progetto, oppure **Modifica** nel menu **⋯** sulla bacheca (o premi E), permette di cambiare tutto quanto sopra. **Salva** si attiva quando apporti una modifica. Nella pagina di un progetto che non si trova su una bacheca trovi **Mettilo su una bacheca**; se non hai ancora bacheche, ne viene creata una nuova.
- **Vinto** o **Perso**, indicando il motivo, per una trattativa: un progetto con un valore o una data di chiusura prevista, oppure su una bacheca che ne ha uno. Vinto lo sposta all’ultima fase della bacheca, Perso a In stallo o Rifiutato. Gli altri progetti terminano con **Fatto**. **Riapri** annulla l’operazione.
- **Archivia** lo rimuove dalla bacheca e dagli elenchi; un nuovo messaggio a riguardo lo fa ricomparire.
- **Elimina** lo rimuove definitivamente; i messaggi e le persone restano.

## Descrizione

Una o due frasi sotto il nome del progetto, che spiegano di cosa si tratta e a che punto è. La tua Machine la scrive usando i messaggi, le attività, le promesse, i fatti e la fase del progetto, e la aggiorna quando qualcosa cambia, per esempio con un nuovo messaggio, un cambio di fase o una vittoria o una sconfitta. Se non ha ancora nulla di specifico da dire, non mostra una descrizione.

Puoi modificarla in **Descrizione**, nella sezione **Modifica** del progetto. Da quel momento la descrizione è tua: appare la dicitura «Modificata da te» e la tua Machine non la tocca. Con **Tienila aggiornata**, sotto la descrizione o in **Modifica**, la affidi di nuovo alla Machine. Se la salvi vuota, non viene mostrata.

In un progetto condiviso di lavoro, il team vede la descrizione solo se ha ricevuto tutto ciò su cui si basa. Le modifiche che fai tu restano visibili solo a te.

## Spostare un progetto

Trascinalo su un’altra colonna, anche molto in basso in una colonna lunga. Se trascini vicino al bordo di una bacheca con scorrimento orizzontale, la bacheca scorre. Sul telefono o con la tastiera, usa **⋯**, **Sposta in**. Lo spostamento resta finché un messaggio più recente non lo sposta.

**Fasi**, in cima a una bacheca, mostra solo le fasi che scegli, per ogni bacheca. **Cancella** le mostra di nuovo tutte.

«4 senza risposta da oltre 10 giorni» sotto una fase: tocca per mostrare solo quei progetti, nella bacheca e nell’elenco. Tocca di nuovo per mostrarli tutti.

Ogni scheda mostra il prossimo passo, il motivo dello spostamento con la data e, nell’angolo, quanto tempo è passato dall’ultimo contatto, per esempio «3d» o «oggi». Un nome che inizia come molti altri, come «Vendita: Acme» con Acme come organizzazione, viene mostrato come «Acme».

Quando è fissata una chiamata per questo progetto, la sua data sostituisce il prossimo passo precedente. Dopo la chiamata, la tua Machine controlla gli appunti e i messaggi più recenti per trovare il prossimo passo. Il passo precedente non viene mostrato mentre la Machine controlla. Se sposti tu un progetto, la fase che hai scelto resta invariata, ma il controllo può comunque aggiornare il prossimo passo.

Il conteggio dei messaggi senza risposta parte dall’ultimo messaggio che hai inviato sul progetto. Una risposta più recente azzera il conteggio.

## Dividere un progetto

Quando un progetto contiene più attività, **Dividi…** nel menu **⋯** chiede alla tua Machine di creare da due a quattro nuovi progetti, ciascuno con un nome, una breve descrizione e l’indicazione delle conversazioni, delle attività e delle persone da assegnare. Per ora non cambia nulla: rinomina i progetti, sposta gli elementi da una parte all’altra, lasciali nel progetto o rimuovili, poi conferma.

I nuovi progetti restano sulla stessa bacheca e nella stessa fase e vengono condivisi con le stesse persone dell’originale, mai con altre. La pagina indica in quali progetti è stato diviso quello originale e offre **Annulla**, che ripristina tutto. Entrambi i progetti vengono mostrati subito. Mentre la tua Machine cerca altri messaggi da collegare, il progetto mostra «ancora in fase di organizzazione nel tuo Graph»; la dicitura scompare da sola.

## Un progetto per ogni attività

Un progetto riguarda una singola attività con le stesse persone o un unico obiettivo, come una trattativa con il partner e il cliente o una festa. Un messaggio simile inviato a molte persone diverse, come inviti, proposte o candidature, non costituisce un unico progetto: chi risponde riceve un progetto personale e i messaggi senza risposta restano fuori dai progetti.

La tua Machine non collega una nuova conversazione a un progetto che contiene già diversi contatti separati che non hanno persone in comune. Inoltre, quando un controllo individua un nuovo progetto per un’email o una conversazione Slack che è già contenuta in un progetto su una bacheca, la conversazione resta in quel progetto: una conversazione, una scheda. Le tue scelte hanno sempre la precedenza.

Quando due progetti su una bacheca sembrano uguali, scegli **Unisci** o **Tienili entrambi**. Unendoli, i messaggi, le persone, le attività e gli spostamenti vengono riuniti. Se hai scelto una fase, viene mantenuta quella; resta anche il prossimo passo più recente. **Annulla** ripristina i due progetti.

Quando un progetto contiene già molti contatti separati, la sua pagina lo indica, per esempio: «Include 40 contatti separati, 35 non hanno mai risposto». **Dividi…** propone un progetto per ogni contatto che ha risposto, aggiungendolo al suo progetto se ne ha già uno, e rimuove i messaggi senza risposta. Non viene eliminato nulla e **Annulla** ripristina tutto. **Mantieni unito** lascia il progetto com’è.

## Attività di un progetto

Un’attività può appartenere a un progetto. La tua Machine la assegna quando la conversazione o le persone a cui si riferisce si trovano in un unico progetto aperto; il nome del progetto appare sotto il titolo dell’attività. **Progetto** in **Dettagli** dell’attività, oppure **Metti su un progetto** nel menu dei comandi (Ctrl K), permette di cambiarne o rimuoverne il progetto. La tua scelta resta invariata.

La pagina di un progetto mostra le sue attività in **Attività**, prima quelle ancora aperte, e la bacheca indica quante sono aperte. I suoi **Documenti** sono i file e i link nei messaggi, oltre ai documenti e agli appunti che portano il suo nome o che lo riguardano ([Documenti](docs.md#on-people-and-projects)). Collegare un’attività a un progetto condiviso non condivide altro: il team continua a vedere solo ciò che proviene dai messaggi condivisi.

Una volta alla settimana, la tua Machine cerca i progetti che non hanno avuto novità: niente di nuovo da almeno 10 giorni, nessuna attività aperta e nessuna promessa. Per un massimo di tre progetti, aggiunge un’attività con un prossimo passo specifico, come «Invia a Sam il modulo d’ordine firmato», collegata al messaggio da cui riprende. Se non trova un passo chiaro, non ne aggiunge. Se scarti un suggerimento, quel progetto non verrà proposto di nuovo per quattro settimane.

Se il passo consiste in qualcosa che ti hanno chiesto per iscritto, come un piano o delle risposte, viene contrassegnato come **Preparata**; non viene inviato nulla finché non approvi. Tutto il resto, per esempio una scelta o qualcosa da fare di persona, resta a te.

## Organizzazione di un progetto

Ogni progetto può essere collegato a un’organizzazione. L’organizzazione viene mostrata nella pagina, nell’elenco e sulla bacheca, con un link.

Se non ne hai scelta una, la tua Machine la assegna in base alle persone del progetto e ai suoi messaggi, escludendo i colleghi. Lo fa solo quando è chiaro che si tratta dell’altra parte: un indirizzo email personale come Gmail non viene mai considerato e un progetto con diverse aziende non viene associato a nessuna. Nel modulo del progetto compare quindi «Dalle persone».

La Machine aspetta anche che tu abbia scritto o incontrato qualcuno di quell’organizzazione, così un messaggio di uno sconosciuto non fa sì che il progetto venga associato alla sua organizzazione.

Un controllo verifica poi che l’organizzazione corrisponda all’argomento del progetto: se indica solo dove lavora una persona coinvolta, come il datore di lavoro di un amico a un concerto, viene rimossa.

La tua scelta in **Modifica** resta sempre invariata, anche se rimuovi l’organizzazione. **Stessa organizzazione di…** sposta insieme i progetti di un’organizzazione, mentre **Separa** li divide di nuovo.

## Bacheche

Progetti dello stesso tipo organizzati per fasi, come una pipeline di valutazione. Il menu **⋯** di una bacheca contiene **Modifica bacheca** (nome, fasi e progetti inclusi), **Apri su questa bacheca** e **Nuova bacheca**.

I controlli continuano ad aggiungere i progetti adatti e a inserirli in una fase. Se la Machine non è sicura, sulla bacheca appare «2 progetti potrebbero essere adatti»: scegli **Aggiungi** o **Escludi**. Selezionane alcuni o usa **Seleziona tutto** per gestirli insieme, poi scegli **Annulla** subito dopo se cambi idea. Quando aggiungi un progetto che raggruppa più interlocutori, viene creato un progetto per ciascuno.

Una nuova bacheca o una bacheca suggerita che salvi controlla una volta tutta la cronologia. Crea un progetto per ogni organizzazione pertinente e lo inserisce in una fase. Mentre lavora, nell’intestazione appare «Controllo della cronologia…»; alla fine indica quanti progetti ha aggiunto e quanti sono in attesa di una tua decisione. Una bacheca solo tua mantiene per te ciò che trova.

**Ricontatti…** nel menu **⋯** di una bacheca invia automaticamente un ricontatto quando qualcuno non risponde. Vedi [Ricontatti](follow-ups.md).

## Fatto quando

**Fatto quando**, in **Modifica** di qualsiasi progetto, che sia su una bacheca o meno, indica con parole semplici cosa lo conclude e quale prova serve: **Una pagina online** (la Machine apre il link nel loro messaggio e controlla che rimandi a te) oppure **Il loro messaggio**. I controlli ne suggeriscono uno per gli annunci di partner.

Un controllo sposta un progetto all’ultima fase solo quando trova la prova, che viene collegata alla pagina del progetto. Se il progetto non è su una bacheca, viene invece segnato come completato. Puoi annullare con **Annulla** nel menu **⋯** del progetto, sotto Modifiche recenti.

Se in seguito modifichi **Fatto quando** e la prova di un progetto completato non è più valida, il progetto viene riaperto; la sua attività segue il nuovo criterio. Puoi comunque usare **Fatto** o **Vinto** manualmente. La pagina mostra anche cosa lo blocca (nessuna risposta da oltre 10 giorni, una promessa scaduta) e aggiunge un’attività se non ce n’è già una. Il controllo avviene ogni giorno lavorativo, anche se non sono arrivati nuovi messaggi. Non viene inviato nulla senza il tuo consenso.

## Pipeline

**Pipeline**, in cima a una bacheca, somma il valore dei progetti aperti per fase e mostra il valore previsto delle chiusure per mese, in base alle date di chiusura. I progetti vinti, persi o in stallo non sono considerati aperti; il valore dei progetti vinti nel mese è mostrato a parte.

I valori sono in euro, a meno che la tua Machine non sia impostata su un’altra valuta. Se nel filtro scegli **Proprietario**, vengono conteggiati solo i tuoi progetti.

## Bacheca di un membro del team

In **Team**, le bacheche condivise dai tuoi colleghi vengono mostrate accanto alle tue, a partire da quelle con più progetti in comune con te. L’intestazione indica di chi è la bacheca e con chi è condivisa: con tutto il team («Bacheca di Ada, condivisa con il team») o solo con i colleghi scelti («Ada ha condiviso questa bacheca con te»).

Ogni progetto indica l’ultimo aggiornamento con la relativa data: l’ultima nota condivisa con il team oppure il suo ultimo spostamento, se più recente. In una bacheca con progetti di più membri del team, la nota termina con il nome di chi se ne occupa («di Ada»).

La bacheca di un collega può contenere meno progetti di quelli che vede: i progetti che ha mantenuto privati o che includono una conversazione personale non lasciano mai la sua Machine. Le persone impostate come Personal restano escluse dai progetti condivisi. Sulla tua bacheca, l’intestazione indica «Condivisa con il team» e quanti progetti restano privati; questi progetti mostrano un lucchetto.

**Miei**, **Tocca a me** e **Tutti** permettono di scegliere cosa mostra una bacheca condivisa e l’elenco dei progetti del team. Miei mostra i progetti a cui partecipi: una loro conversazione, un progetto di cui sei responsabile o una tua attività che li riguarda. Tocca a me mostra ciò che aspetta un tuo intervento: un’attività aperta che li riguarda o una conversazione in cui l’ultimo messaggio è stato scritto a te.

Ogni progetto viene mostrato come sulla bacheca della persona a cui appartiene, nello stesso ordine: organizzazione, tempo trascorso dall’ultimo aggiornamento condiviso, prossimo passo e «Nessuna risposta da N giorni». Non viene mostrato un prossimo passo o un motivo che deriva da un messaggio rimasto privato. Le altre fasi vengono raccolte sotto **Mostra altri N**. Nulla di tutto questo modifica ciò che è condiviso.

Su qualsiasi bacheca, un progetto che prende il nome dalla bacheca viene mostrato senza il nome della bacheca («Annunci: Acme» viene visualizzato come «Acme» su Annunci).
