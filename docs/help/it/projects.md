---
title: Progetti
area: graph
summary: Scopri cosa sta succedendo nei tuoi messaggi o aggiungilo a mano, su bacheche con fasi come le trattative in un CRM.
code: machine/graph/core.py, crm.py, dashboard.html
order: 4
translated: 7f7b295697e98605
---
La tua Machine dà un nome ai progetti in base agli argomenti dei tuoi messaggi. I messaggi che sembrano farne parte vengono indicati come «probabilmente collegati». Se rinomini un progetto con il nome di un altro progetto nella sua pagina, i due si uniscono. Con **Modifica**, invece, ti viene detto che il nome è già in uso. Puoi anche gestire i progetti a mano, come le trattative in un CRM.

## Aggiungere un progetto

**Nuovo progetto** in cima a una bacheca, **+ Aggiungi** sotto una fase, **Nuovo progetto** in cima all’elenco, **+** nella barra in alto sul telefono oppure dalla pagina di una persona o di un’organizzazione.

Assegna un nome al progetto, scegli una bacheca e una fase (oppure **+ Nuova bacheca**: assegnale un nome, controlla le fasi suggerite dalla tua Machine, rimuovine una o aggiungine altre. Quando salvi, il progetto viene inserito nella prima fase), un’organizzazione (cercala nel tuo Graph oppure **Aggiungi** un’organizzazione), un valore, una data di chiusura prevista, persone e note. I progetti già presenti nel tuo Graph con un nome simile vengono mostrati per primi.

## Modificare, vincere o perdere un progetto

- **Modifica** nella pagina di un progetto, oppure **Modifica** nel menu **⋯** della bacheca (o premi E), permette di cambiare tutte le informazioni indicate sopra. **Salva** si attiva quando apporti una modifica. Se un progetto non è su nessuna bacheca, nella sua pagina trovi **Mettilo su una bacheca**. Se non hai ancora bacheche, ne viene creata una nuova.
- **Vinto** o **Perso**, con il motivo, per una trattativa: un progetto con un valore o una data di chiusura prevista, o su una bacheca che ne ha uno. Vinto sposta il progetto nell’ultima fase della bacheca; Perso lo sposta in Bloccato o Rifiutato. Gli altri progetti si concludono con **Fatto**. **Riapri** annulla l’operazione.
- **Archivia** rimuove il progetto dalla bacheca e dagli elenchi. Un nuovo messaggio sul progetto lo ripristina.
- **Elimina** lo rimuove definitivamente. I messaggi e le persone restano.

## Descrizione

Una o due frasi sotto il nome del progetto, che spiegano di cosa si tratta e a che punto è. La tua Machine la scrive usando i messaggi, le attività, le promesse, i fatti e la fase del progetto, e la aggiorna quando cambia qualcosa, per esempio quando arriva un nuovo messaggio, cambia la fase o il progetto viene vinto o perso. Se non c’è ancora nulla di specifico da dire, non viene mostrata.

Puoi modificarla in **Descrizione**, nella sezione **Modifica** del progetto. Da quel momento è tua: viene indicato «Modificata da te» e la tua Machine non la tocca. Con **Tienila aggiornata**, sotto la descrizione o in **Modifica**, la lasci di nuovo alla tua Machine. Se la salvi vuota, non viene mostrata.

In un progetto di lavoro condiviso, il tuo team vede la descrizione solo se vede anche tutto ciò su cui si basa. Le modifiche che fai tu restano private.

## Spostare un progetto

Trascina un progetto su un’altra colonna per spostarlo in una fase diversa, anche in fondo a una colonna lunga. Quando ti avvicini al bordo di una bacheca che scorre di lato, anche la bacheca scorre. Sul telefono o con la tastiera, usa **⋯**, poi **Sposta in**. Lo spostamento resta finché un messaggio più recente non lo cambia.

**Fasi**, in cima a una bacheca, mostra solo le fasi che scegli per quella bacheca. **Cancella** le mostra di nuovo tutte.

«4 senza risposta da più di 10 giorni» sotto una fase: tocca la frase per mostrare solo quei progetti, nella bacheca e nell’elenco. Toccala di nuovo per mostrarli tutti.

Ogni scheda mostra il prossimo passo, il motivo dello spostamento e la data. Nell’angolo indica quanto tempo è passato dall’ultimo contatto, per esempio «3g» o «oggi». Se il nome inizia come molti altri, come «Vendita: Acme» con Acme come organizzazione, viene mostrato solo «Acme».

Quando è fissata una chiamata per il progetto, la sua data sostituisce il prossimo passo precedente. Dopo la chiamata, la tua Machine controlla gli appunti e i messaggi più recenti per trovare il prossimo passo. Nel frattempo, il passo precedente non viene mostrato. Se sposti tu il progetto, la fase che hai scelto resta invariata, mentre il controllo può comunque aggiornare il prossimo passo.

Il conteggio dei messaggi senza risposta parte dall’ultimo messaggio che hai inviato sul progetto. Una nuova risposta azzera il conteggio.

## Dividere un progetto

Quando un progetto include più di un’attività, **Dividi…** nel menu **⋯** chiede alla tua Machine di creare da due a quattro nuovi progetti. Per ciascuno propone un nome, una frase che lo descrive e i thread, le attività e le persone da assegnargli. Per ora non cambia nulla: rinomina i progetti, sposta gli elementi da una parte all’altra, lasciali nel progetto o rimuovili, poi conferma.

I nuovi progetti vengono inseriti nella stessa bacheca e fase dell’originale e condivisi con le stesse persone, mai con altre. Nella pagina viene poi indicato in quali progetti è stato diviso l’originale, con **Annulla** per ripristinare tutto.

## Un progetto per ogni attività

Un progetto rappresenta un’attività con le stesse persone o un unico obiettivo, come una trattativa con un partner e un cliente oppure una festa. Lo stesso tipo di messaggio inviato a molte persone diverse, come inviti, proposte o candidature, non corrisponde a un unico progetto: ogni persona che risponde ha il proprio progetto e i messaggi senza risposta non vengono inclusi nei progetti.

La tua Machine non aggiunge una nuova conversazione a un progetto che contiene già diversi contatti separati che non hanno nessuno in comune. Inoltre, quando un controllo individua un nuovo progetto per un messaggio o un thread Slack già associato a un progetto su una bacheca, il thread resta in quel progetto: una conversazione, una scheda. Le scelte che fai tu hanno sempre la precedenza.

Se due progetti su una bacheca sembrano uguali, scegli **Unisci** o **Tienili entrambi**. Unendo i progetti, riunisci messaggi, persone, attività e spostamenti. Se avevi scelto una fase, viene mantenuta quella; viene mantenuto anche il prossimo passo più recente. **Annulla** ripristina i due progetti.

Se un progetto contiene già molti contatti separati, nella sua pagina viene indicato, per esempio: «Include 40 contatti separati, 35 non hanno mai risposto». **Dividi…** propone un progetto per ogni contatto che ha risposto. Se il contatto ha già un progetto, viene aggiunto lì. I messaggi senza risposta vengono rimossi dal progetto. Non viene eliminato nulla e **Annulla** ripristina tutto. **Mantieni unito** lascia il progetto com’è.

## Attività di un progetto

Un’attività può appartenere a un solo progetto. La tua Machine la assegna al progetto quando il suo thread o le persone a cui si riferisce compaiono in un unico progetto aperto. Il nome del progetto appare sotto il titolo dell’attività. **Progetto** nella sezione **Dettagli** dell’attività, oppure **Metti su un progetto** nel menu dei comandi (Ctrl K), permette di cambiare progetto o rimuovere l’attività. La scelta che fai resta.

La pagina di un progetto mostra le sue attività in **Attività**, con quelle aperte in cima. Sulla bacheca è indicato il numero di attività aperte. I **Documenti** sono i documenti a cui rimandano i messaggi del progetto o che ne riportano il nome ([Documenti](docs.md#on-people-and-projects)). Collegare un’attività a un progetto condiviso non comporta altre condivisioni: il tuo team vede solo ciò che proviene dai messaggi condivisi.

Una volta alla settimana, la tua Machine controlla se ci sono progetti fermi: nessuna novità da almeno 10 giorni, nessuna attività aperta e nessuna promessa. Per un massimo di tre progetti, aggiunge un’attività con un prossimo passo specifico, come «Invia a Sam il modulo d’ordine firmato», collegata al messaggio da cui riparte. Se non trova un passo chiaro, non ne aggiunge. Se scarti un suggerimento, quel progetto non viene proposto di nuovo per quattro settimane.

Se il passo è qualcosa che ti hanno chiesto per iscritto, come un piano o delle risposte, l’attività viene contrassegnata come **Preparata**. Non viene inviato nulla finché non approvi. Tutto il resto, come una scelta o qualcosa da fare di persona, resta a te.

## Organizzazione di un progetto

Ogni progetto può essere collegato a un’organizzazione. L’organizzazione è mostrata nella pagina, nell’elenco e sulla bacheca, con un link.

Se non ne hai scelta una, la tua Machine la assegna in base alle persone e ai messaggi del progetto, escludendo i tuoi colleghi. Lo fa solo quando l’altra parte è chiaramente una sola organizzazione: un indirizzo email personale, come Gmail, non viene mai considerato e un progetto con più aziende non viene associato a nessuna. Nel modulo del progetto viene indicato «Dalle persone del progetto».

Aspetta anche che tu abbia scritto a qualcuno dell’organizzazione o lo abbia incontrato, così un’email di una persona sconosciuta non associa la sua organizzazione al progetto.

Un controllo verifica poi che l’organizzazione sia pertinente al progetto. Se è solo il posto in cui lavora una persona coinvolta, come il datore di lavoro di un amico a un concerto, viene rimossa.

La scelta fatta in **Modifica** resta sempre, anche se rimuovi l’organizzazione. **Stessa organizzazione di…** sposta i progetti di un’organizzazione insieme, mentre **Separa** li sposta di nuovo.

## Bacheche

Progetti dello stesso tipo organizzati per fasi, come in una pipeline di valutazione. Nel menu **⋯** di una bacheca trovi **Modifica bacheca** (nome, fasi e progetti inclusi), **Apri su questa bacheca** e **Nuova bacheca**.

I controlli continuano ad aggiungere i progetti pertinenti e a inserirli in una fase. Se non sono sicuri, la bacheca mostra «2 progetti potrebbero appartenere qui»: scegli **Aggiungi** o **Escludi**. Seleziona alcuni progetti oppure **Seleziona tutto** per gestirli insieme. Se cambi idea, puoi annullare subito con **Annulla**. Quando aggiungi un progetto che riunisce più controparti, viene creato un progetto per ciascuna.

Una nuova bacheca, o una bacheca suggerita che salvi, cerca una sola volta in tutta la cronologia. Crea un progetto per ogni organizzazione pertinente e lo inserisce in una fase. Mentre cerca, nell’intestazione compare «Ricerca nella cronologia…». Alla fine, indica quanti progetti ha aggiunto e quanti sono in attesa di una tua decisione. Una bacheca solo per te mantiene privati i progetti che trova.

**Ricontatti…** nel menu **⋯** di una bacheca invia automaticamente un ricontatto quando qualcuno non risponde. Scopri di più in [Ricontatti](follow-ups.md).

## Completamento

**Fatto quando**, in **Modifica** su qualsiasi progetto, dentro o fuori da una bacheca, descrive in parole semplici cosa lo completa e quale prova serve: **Una pagina online** (la tua Machine apre il link nel loro messaggio e verifica che rimandi a te) oppure **Il loro messaggio**. I controlli suggeriscono un’opzione per gli annunci di partner.

Un controllo sposta il progetto nell’ultima fase solo quando trova la prova indicata, collegata alla pagina del progetto. Se il progetto non è su una bacheca, viene contrassegnato come completato. Puoi usare **Annulla** nel menu **⋯**, in Modifiche recenti.

Se in seguito cambi **Fatto quando** e la prova non è più valida per un progetto completato, il progetto viene riaperto e la sua attività segue il nuovo criterio. Puoi comunque usare **Fatto** o **Vinto** a mano. Nella pagina viene anche indicato cosa lo blocca, come una risposta che manca da più di 10 giorni o una promessa scaduta, e viene aggiunta un’attività se non ce n’è già una. Il controllo viene eseguito ogni giorno lavorativo, anche se non sono arrivati nuovi messaggi. Non viene inviato nulla senza il tuo consenso.

## Pipeline

**Pipeline**, in cima a una bacheca, somma il valore dei progetti aperti per fase e il valore che dovrebbe concludersi ogni mese, in base alle date di chiusura. I progetti vinti, persi o bloccati non sono aperti. Il totale vinto questo mese viene mostrato a parte.

I valori sono in euro, a meno che la tua Machine non sia impostata su un’altra valuta. Con **Proprietario** nel Filtro, vengono conteggiati solo i tuoi progetti.

## Bacheca di un collega

In **Team**, le bacheche condivise dai colleghi vengono mostrate accanto alle tue, a partire da quelle con più progetti che ti riguardano. Nell’intestazione trovi il nome di chi possiede la bacheca e con chi è condivisa: con tutto il team («Bacheca di Ada, condivisa con il team») o solo con i colleghi scelti («Ada ha condiviso questa bacheca con te»).

Ogni progetto indica l’ultimo aggiornamento e la relativa data: la riga più recente condivisa con il team oppure, se successivo, il suo ultimo spostamento. In una bacheca con progetti di più colleghi, la riga termina con il nome di chi se ne occupa («di Ada»).

La bacheca di un collega può contenere meno progetti di quelli che vede lui: un progetto che ha mantenuto privato o che include una conversazione personale non esce mai dalla sua Machine. Una persona che per lui è personale non viene inclusa nei progetti condivisi. Nella tua bacheca, l’intestazione dice «Condivisa con il team» e indica quanti progetti restano privati. Questi progetti hanno un lucchetto.

**Miei**, **Tocca a me** e **Tutti** permettono di scegliere cosa mostra una bacheca condivisa e cosa viene incluso nell’elenco dei progetti del Team. Miei mostra i progetti in cui sei coinvolto: un thread, un progetto di cui sei proprietario o una tua attività. Tocca a me mostra i progetti in attesa di un tuo intervento: un’attività aperta oppure un thread in cui l’ultimo messaggio è stato scritto a te.

Ogni progetto appare come sulla bacheca di chi ne è proprietario, nello stesso ordine: organizzazione, tempo trascorso dall’ultimo aggiornamento condiviso, prossimo passo e «Nessuna risposta da N giorni». Il prossimo passo o il motivo ricavato da un messaggio privato non vengono mostrati. Le altre fasi sono raccolte in **Mostra altri N**. Nulla di tutto questo modifica ciò che è condiviso.

Su qualsiasi bacheca, un progetto con lo stesso nome della bacheca viene mostrato senza quel nome. Per esempio, «Annunci: Acme» viene mostrato come «Acme» nella bacheca Annunci.
