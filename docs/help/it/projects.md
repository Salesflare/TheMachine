---
title: Progetti
area: graph
summary: Quello che succede, trovato nei tuoi messaggi o aggiunto a mano, su bacheche con fasi come le trattative in un CRM.
code: graph.py, crm.py, dashboard.html
order: 4
translated: 8a8e10b9688ac34c
---
La tua Machine dà un nome ai progetti in base agli argomenti dei tuoi messaggi. I messaggi che sembrano collegati a un progetto appaiono come «probabilmente collegato». Se rinomini un progetto con il nome di un altro progetto dalla sua pagina, i due si uniscono; con **Modifica**, invece, ti viene detto che il nome è già in uso. Puoi anche gestire i progetti a mano, come le trattative in un CRM.

## Aggiungere un progetto

**Nuovo progetto** in cima a una bacheca, **+ Aggiungi** sotto una fase, **Nuovo progetto** in cima all’elenco, **+** nella barra in alto sul telefono o dalla pagina di una persona o di un’organizzazione.

Assegna un nome al progetto, scegli una bacheca e una fase (oppure **+ Nuova bacheca**: assegnale un nome, controlla le fasi che la tua Machine ti suggerisce, rimuovine una o aggiungine altre. Quando salvi, il progetto viene inserito nella prima fase), un’organizzazione (cercala nel tuo Graph oppure **Aggiungi** per crearne una), un valore, una data di chiusura prevista, persone e note. I progetti già presenti nel tuo Graph con un nome simile vengono mostrati per primi.

## Modificare, vincere o perdere un progetto

- **Modifica** nella pagina del progetto, oppure **Modifica** nel menu **⋯** della bacheca (o premi E), ti permette di modificare tutto quanto sopra. **Salva** si attiva quando apporti una modifica. Se un progetto non è su nessuna bacheca, nella sua pagina trovi **Mettilo su una bacheca**; se non hai ancora bacheche, ne viene creata una.
- **Vinto** o **Perso**, con il motivo, per una trattativa: un progetto con un valore o una chiusura prevista, o su una bacheca che ne ha uno. Vinto lo sposta nell’ultima fase della bacheca, Perso in «In stallo» o «Rifiutato». Per gli altri progetti, usa **Fatto**. **Riapri** annulla l’operazione.
- **Archivia** rimuove il progetto dalla bacheca e dagli elenchi; un nuovo messaggio sul progetto lo ripristina.
- **Elimina** lo rimuove definitivamente, ma i messaggi e le persone restano.

## Descrizione

Una o due frasi sotto il nome del progetto, che spiegano di cosa si tratta e a che punto è. La tua Machine la scrive usando i messaggi, le attività, le promesse, i fatti e la fase del progetto, e la aggiorna quando cambia qualcosa, per esempio quando arriva un nuovo messaggio, il progetto passa a un’altra fase o viene vinto o perso. Se non ha ancora niente di specifico da dire, non mostra nulla.

Puoi modificarla in **Descrizione**, dentro **Modifica** del progetto. Da quel momento è tua: compare «Modificata da te» e la tua Machine non la tocca. Con **Tienila aggiornata**, sotto la descrizione o in **Modifica**, la affidi di nuovo alla tua Machine. Se la salvi vuota, non viene mostrato nulla.

In un progetto Work condiviso, il tuo team vede la descrizione solo se gli sono stati condivisi tutti gli elementi su cui si basa. La modifica che fai tu resta visibile solo a te.

## Spostare un progetto

Trascinalo su un’altra colonna, anche molto in basso in una colonna lunga. Se ti avvicini al bordo di una bacheca con scorrimento orizzontale, la bacheca scorre. Sul telefono o usando la tastiera, scegli **⋯**, **Sposta in**. Lo spostamento resta finché un messaggio più recente non sposta di nuovo il progetto.

**Fasi**, in cima a una bacheca, mostra solo le fasi che selezioni, per ogni bacheca. **Cancella** le mostra di nuovo tutte.

«4 senza risposta da più di 10 giorni» sotto una fase: tocca per mostrare solo quei progetti, nella bacheca e nell’elenco. Tocca di nuovo per mostrarli tutti.

Ogni scheda mostra il prossimo passo, il motivo dello spostamento con la data e, nell’angolo, da quanto tempo non hai contatti, per esempio «3g» o «oggi». Un nome che inizia come tanti altri, per esempio «Vendita: Acme» con Acme come organizzazione, viene mostrato come «Acme».

## Dividere un progetto

Se un progetto contiene più di una cosa, **Dividi…** nel menu **⋯** chiede alla tua Machine di creare da due a quattro nuovi progetti, ciascuno con un nome, una riga che spiega di cosa si tratta e l’indicazione di dove spostare conversazioni, attività e persone. Per ora non cambia nulla: rinomina i progetti, sposta gli elementi in un’altra parte, lasciali nel progetto o rimuovili, poi conferma.

I nuovi progetti restano sulla stessa bacheca e nella stessa fase e vengono condivisi con le stesse persone del progetto originale, mai con altre. Nella pagina viene indicato in quali progetti è stato diviso, con **Annulla**, che ripristina tutto.

## Un progetto per ogni attività

Un progetto riguarda un’unica attività con le stesse persone o un unico obiettivo, come una trattativa con il partner e il cliente oppure una festa. Messaggi dello stesso tipo rivolti a persone diverse, come inviti, proposte o candidature, non formano un unico progetto: ogni persona che risponde ha il proprio progetto e i messaggi a cui nessuno ha risposto restano fuori dai progetti.

La tua Machine non aggiunge una nuova conversazione a un progetto che contiene già diversi contatti separati di questo tipo, con cui non condivide nessuno. Inoltre, se un controllo individua un nuovo progetto per un messaggio o una conversazione Slack già presente in un progetto su una bacheca, la conversazione resta lì: una conversazione, una scheda. Le tue scelte hanno sempre la precedenza.

Quando un progetto contiene già molti contatti separati, nella pagina viene indicato, per esempio: «Contiene 40 contatti separati, 35 non hanno mai risposto». In quel caso, **Dividi…** propone un progetto per ogni contatto che ha risposto, aggiungendolo al suo progetto se ne ha già uno, e rimuove i messaggi a cui nessuno ha risposto. Non viene eliminato nulla e **Annulla** ripristina tutto. **Mantieni unito** lascia il progetto com’è.

## Attività di un progetto

Un’attività può appartenere a un solo progetto. La tua Machine la assegna quando la conversazione o le persone a cui si riferisce sono in un unico progetto aperto; il nome del progetto appare sotto il titolo dell’attività. **Progetto** in **Dettagli** dell’attività, oppure **Metti su un progetto** nel menu dei comandi (Ctrl K), permette di cambiarlo o rimuoverlo. La scelta resta.

La pagina di un progetto elenca le attività in **Attività**, prima quelle aperte, e sulla bacheca viene indicato quante sono aperte. I suoi **Documenti** sono quelli a cui rimandano i messaggi del progetto o che ne riportano il nome ([Documenti](docs.md#on-people-and-projects)). Collegare un’attività a un progetto condiviso non condivide altro: il tuo team continua a vedere solo ciò che proviene dai messaggi condivisi.

Una volta alla settimana, la tua Machine cerca progetti rimasti inattivi: non ci sono novità da almeno 10 giorni, attività aperte o promesse. Per un massimo di tre progetti, aggiunge un’attività con un prossimo passo specifico, per esempio «Invia a Sam il modulo d’ordine firmato», collegata al messaggio da cui riparte. Se non trova un passo chiaro, non aggiunge nulla. Se scarti un suggerimento, il progetto non viene più proposto per quattro settimane.

Se il passo consiste in qualcosa che ti hanno chiesto per iscritto, come un piano o delle risposte, l’attività risulta **Preparata**; non viene inviato nulla finché non approvi. Tutto il resto, per esempio una scelta o qualcosa da fare di persona, resta a te.

## Organizzazione di un progetto

Ogni progetto può essere collegato a un’organizzazione. Il collegamento appare nella pagina del progetto, nell’elenco e sulla bacheca.

Se nessuno ne ha scelta una, la tua Machine la imposta in base alle persone del progetto e ai suoi messaggi, escludendo i tuoi colleghi. Lo fa solo quando è chiaro quale organizzazione è la controparte: le email personali, come Gmail, non contano e i progetti con diverse aziende restano senza organizzazione. Nel modulo del progetto compare allora «Dalle persone».

Aspetta anche che tu abbia scritto a una persona di quell’organizzazione o che l’abbia incontrata, così un messaggio di uno sconosciuto non assegna la sua organizzazione a un progetto.

Un controllo verifica poi che l’organizzazione corrisponda all’argomento del progetto: viene rimossa se è solo il luogo in cui lavora una persona coinvolta, per esempio il datore di lavoro di un amico che organizza un concerto.

La scelta fatta in **Modifica** resta sempre, anche se rimuovi l’organizzazione. **Stessa organizzazione di…** sposta insieme i progetti di un’organizzazione, mentre **Separa** li separa.

## Bacheche

Progetti dello stesso tipo suddivisi in fasi, come una pipeline di valutazione. Il menu **⋯** di una bacheca contiene **Modifica bacheca** (nome, fasi e progetti inclusi), **Apri su questa bacheca** e **Nuova bacheca**.

I controlli continuano ad aggiungere i progetti adatti e a inserirli in una fase. Se non sono sicuri, sulla bacheca compare «2 progetti potrebbero appartenere qui»: scegli **Aggiungi** o **Escludi**. Seleziona alcuni progetti o **Seleziona tutto** per gestirli insieme. Se cambi idea, puoi usare subito **Annulla**. Quando aggiungi un progetto che raggruppa diverse controparti, viene suddiviso in un progetto per ogni controparte.

Una nuova bacheca, oppure una bacheca suggerita che salvi, esamina una volta tutta la cronologia. Crea un progetto per ogni organizzazione adatta e lo inserisce in una fase. Mentre è al lavoro, nell’intestazione compare «Esame della cronologia in corso…»; al termine, viene indicato quanti progetti ha aggiunto e quanti sono in attesa. Una bacheca Solo tu mantiene visibili solo a te i progetti trovati.

**Ricontatti…** nel menu **⋯** di una bacheca gestisce automaticamente i ricontatti quando qualcuno non risponde. Scopri di più sui [Ricontatti](follow-ups.md).

## Fatto quando

**Fatto quando**, in **Modifica** di un progetto, con o senza bacheca, indica in parole semplici cosa lo conclude e quale prova lo dimostra: **Una pagina online** (la Machine apre il link dal loro messaggio e controlla che rimandi a te) oppure **Il loro messaggio**. I controlli suggeriscono un’opzione per gli annunci dei partner.

Un controllo sposta un progetto all’ultima fase solo quando trova la prova, collegata alla pagina del progetto. Se il progetto non è su una bacheca, viene contrassegnato come completato; puoi usare **Annulla** nel menu **⋯** del progetto, in «Modifiche recenti».

Se in seguito modifichi **Fatto quando** e un progetto completato non soddisfa più il nuovo criterio, viene riaperto; la sua attività viene aggiornata di conseguenza. Puoi comunque usare **Fatto** o **Vinto** manualmente. Nella pagina viene anche indicato cosa lo blocca, per esempio una risposta in ritardo di oltre 10 giorni o una promessa scaduta, e viene aggiunta un’attività se non ce n’è già una. Il controllo avviene ogni giorno lavorativo, anche se non sono arrivati nuovi messaggi. Non viene inviato nulla senza il tuo consenso.

## Pipeline

**Pipeline**, in cima a una bacheca, somma il valore dei progetti aperti in ogni fase e mostra quelli che dovrebbero concludersi in ciascun mese, in base alle date di chiusura. I progetti vinti, persi o in stallo non sono aperti; quelli vinti nel mese sono mostrati a parte.

I valori sono in euro, a meno che la tua Machine non sia impostata su un’altra valuta. Con **Proprietario** nei filtri, vengono conteggiati solo i tuoi progetti.

## Bacheca di un membro del team

In **Team**, accanto alle tue, trovi le bacheche condivise dai membri del tuo team, a partire da quelle con più progetti in comune con te. Nell’intestazione sono indicati il proprietario della bacheca e le persone con cui è condivisa: tutto il team («Bacheca di Ada, condivisa con il team») oppure solo le persone scelte da chi l’ha creata («Ada ha condiviso questa bacheca con te»).

Ogni progetto mostra l’ultimo aggiornamento e la data: l’ultima riga condivisa con il team, oppure l’ultimo spostamento se è avvenuto dopo. In una bacheca con progetti di più membri del team, la riga termina con il nome della persona a cui appartiene («di Ada»).

La bacheca di un membro del team può contenere meno progetti di quelli che vede: un progetto che ha mantenuto privato o che include una conversazione personale non esce mai dalla sua Machine. Una persona che per lui è personale non compare nei progetti condivisi. Nella tua bacheca, l’intestazione indica «Condivisa con il team» e quanti progetti restano visibili solo a te; su questi progetti compare un lucchetto.

**Miei**, **Tocca a me** e **Tutti** selezionano cosa mostra una bacheca condivisa e l’elenco dei progetti del team. Miei mostra i progetti in cui sei coinvolto: una loro conversazione, un progetto di cui sei proprietario o una tua attività collegata. Tocca a me mostra quelli che aspettano una tua risposta: un’attività aperta collegata oppure una conversazione in cui l’ultimo messaggio è stato scritto a te.

Ogni progetto appare come sulla bacheca del proprietario e nello stesso ordine: organizzazione, tempo trascorso dall’ultimo aggiornamento condiviso, prossimo passo e «Nessuna risposta da N giorni». Non viene mostrato un prossimo passo o un motivo che proviene da un messaggio rimasto privato. Le altre fasi vengono raccolte sotto **Mostra altri N**. Nulla di tutto questo modifica ciò che è condiviso.

In qualsiasi bacheca, se il nome di un progetto inizia con quello della bacheca, il nome della bacheca non viene mostrato («Annunci: Acme» appare come «Acme» in Annunci).
