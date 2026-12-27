---
title: Microsoft OneDrive
area: connections
summary: Commenti, menzioni e modifiche tracciate nei tuoi file Word su OneDrive. I nuovi documenti e le modifiche aspettano il tuo OK.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/graph/doc_about.py, machine/graph/about_rules.py, machine/sources/doc_shared.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 1ea856aa8e3cc6af
---
## Cosa legge

**Microsoft OneDrive** legge i tuoi file Word in OneDrive, su una Machine ospitata e sul tuo computer. Non serve collegare Outlook. Per Google Docs, vedi più avanti. Importa:

- Commenti e risposte sui tuoi file Word, inclusi quelli che ti menzionano.
- Le modifiche tracciate nei tuoi file Word.
- Il testo dei file Word nel tuo OneDrive personale, che conserva come conoscenza (vedi sotto).

La prima sincronizzazione include gli ultimi 7 giorni. Ogni elemento è collegato alle persone e ai progetti nel tuo [Graph](graph.md). Un commento che richiede il tuo intervento diventa un’attività.

## Cosa conserva

La tua Machine conserva il testo dei tuoi documenti, così sa cosa contengono quando svolge un’attività. Non devi attivare nulla.

- Da Microsoft OneDrive: i file Word, PDF e i file di testo, Markdown e CSV nel tuo OneDrive personale.
- Da Google Docs: i documenti che hai scelto per la tua Machine e quelli che ha creato. Non vede il resto di Drive. Se le concedi l’accesso a tutto Drive, può vedere tutti i tuoi Google Docs, oltre ai tuoi Sheets (la prima scheda) e Slides. Sul tuo computer, vedi [Google Docs sul tuo computer](docs.md#google-docs-on-your-own-computer).

Mantiene i documenti aggiornati: importa una modifica quando il documento è rimasto inattivo per circa 15 minuti. Dopo la prima sincronizzazione, importa anche i documenti meno recenti, alcuni alla volta.

Conserva i documenti lunghi per intero, suddivisi in parti, e sa dove si trova ogni parte: il titolo, la pagina di un PDF o le celle di un foglio. Le richieste, il lavoro di un’attività e un’IA collegata con **Messaggi** attivi ricevono la parte che contiene la risposta, non solo l’inizio.

La Ricerca li trova. Il lavoro di un’attività usa solo i documenti della relativa area, Work o Personal. Un documento non diventa mai un’attività da solo.

Quando un documento viene eliminato, cestinato, non è più condiviso con te o viene spostato fuori da OneDrive, il suo testo e i suoi commenti vengono rimossi dalla tua Machine. Se un controllo dell’accesso a Google non riesce, una copia già salvata non viene rimossa.

I file che altre persone condividono con te in OneDrive, quelli nelle unità condivise, i PDF scansionati e gli altri tipi di file non vengono conservati. La tua Machine li legge solo quando servono per un’attività.

## File che altre persone condividono con te

Da novembre 2026 Microsoft non li elencherà più. Da quel momento, le condivisioni e le menzioni nei file di altre persone arriveranno alla tua Machine solo tramite le email di Microsoft. Collega anche [Outlook](microsoft.md) e lascia attive queste email. Un’attività creata da una di queste email apre il messaggio e il relativo pulsante apre il file. Le condivisioni e le menzioni senza un’email non vengono rilevate.

## Cosa può fare

Quando un’attività ha bisogno del testo di un documento, la tua Machine legge solo quel documento, e solo mentre lavora all’attività. Può leggere file Word, PDF e file di testo.

Cerca anche file di qualsiasi tipo nel tuo OneDrive personale e ti dà il link. Non cerca nei siti SharePoint né nei file condivisi con te. Non può leggere il testo di un PDF scansionato.

Può preparare una risposta a un commento. Word non permette di pubblicare risposte dall’esterno, quindi devi copiare la bozza in Word.

Non accetta mai un suggerimento, risolve un commento, condivide un file o modifica un documento senza il tuo OK.

Per usarla solo per svolgere attività, disattiva **Leggere commenti e condivisioni** in **Dettagli**. A quel punto trova e legge solo i file necessari per le tue attività e ne crea di nuovi.

## Crea e modifica documenti

La tua Machine può creare un nuovo documento o modificare un documento relativo a un’attività:

- Crea subito un nuovo documento se l’attività o una skill lo richiede. Il documento è privato e si trova nel tuo OneDrive o Google Drive personale. Nell’attività compare **Apri il documento**. La condivisione del documento o l’invio del suo link aspettano il tuo OK.
- Prepara le modifiche a un documento esistente. Premi **Rivedi le modifiche** per vedere ogni paragrafo prima e dopo, poi **Salva**. Se chiedi una modifica nella chat dell’attività, la esegue subito.
- Scrive solo nel documento che hai esaminato. Se nel frattempo qualcuno lo modifica, non viene scritto nulla e l’attività te lo segnala. Chiedi una nuova bozza.
- In Talk legge ad alta voce l’intera modifica e aspetta un sì esplicito.
- Se Microsoft o Google non consentono di creare un documento, l’attività spiega il motivo e mostra **Rivedi e crea** per riprovare.

Può sostituire e aggiungere testo, paragrafi e titoli. In Google Docs può anche applicare la formattazione: grassetto, corsivo, sottolineato, link, titoli, elenchi puntati e numerati, interruzioni di pagina e spaziatura dopo i paragrafi. Nei nuovi Google Docs aggiunge automaticamente la spaziatura. **Rivedi le modifiche** mostra ogni modifica.

Quando scrive un testo per la pagina di qualcun altro, come una voce in un elenco o un articolo, prima legge le voci già presenti e ne rispetta titoli, sezioni, lunghezza e tono. Non può creare tabelle, e immagini, modifiche tracciate e campi restano invariati.

Il documento di un’attività Work viene salvato nell’account dell’azienda, mai in un account personale. Sul tuo computer, un account Google collegato per Gmail e con accesso a Drive può essere usato anche per creare nuovi Google Docs. Se non c’è un account adatto, l’attività ti dice cosa collegare per Work: Microsoft OneDrive o Google Docs, se la tua Machine può usarlo.

Se il documento non è l’ultimo passaggio, per esempio se deve inviare una risposta con il link, l’attività resta aperta e prepara quel passaggio per il tuo OK.

La modifica è inclusa nella connessione. Se una connessione precedente consente solo la lettura, in **Connessioni** compare **Consenti le modifiche**. Premilo una volta e accetta.

## Cosa ti chiede

Microsoft ti chiede un solo OK: leggere e modificare i tuoi file, compresi quelli condivisi con te. Ogni modifica deve comunque aspettare il tuo OK nell’attività. L’accesso alla posta e al calendario non cambia.

Se in seguito revochi l’OK, in **Connessioni** Microsoft OneDrive mostra **In attesa del tuo OK per leggere i documenti**.

## Collega Microsoft OneDrive

Su una Machine ospitata o sul tuo computer abbinato al tuo account:

- Apri **Connessioni**, poi **Documenti e file**, e scegli **Microsoft OneDrive**.
- Premi **Accedi con Microsoft** e consenti la lettura e la modifica dei tuoi file.

Se Microsoft non consente la lettura, la connessione non viene aggiunta. Se premi **Consenti le modifiche** e Microsoft non le consente, te lo segnala.

## Google Docs

Su una Machine ospitata, apri **Connessioni**, poi **Documenti e file**, e scegli **Google Docs**. Google ti chiede di consentirle di vedere e modificare i documenti che indichi e di crearne di nuovi. Non serve collegare Gmail e l’accesso a Gmail non cambia.

A quel punto, la tua Machine:

- Legge un Google Doc collegato ai messaggi di un’attività o incollato nella sua chat, solo mentre lavora all’attività.
- Prepara le modifiche a quel documento. Ognuna aspetta il tuo OK, come descritto sopra.
- Crea nuovi documenti privati nel tuo Google Drive.

Se nell’area di un’attività ci sono più connessioni a Google Docs, legge e modifica un file tramite una connessione che può aprirlo e, se necessario, modificarlo.

Conserva il testo dei documenti che hai scelto e di quelli che ha creato, come descritto sopra. Non cerca nel resto di Drive. Vede commenti, condivisioni e suggerimenti solo nei documenti che ha creato. Per vedere altro dovrebbe accedere a tutto Drive, ma non te lo chiede.

## Google Sheets e Slides

Se in **Connessioni**, sotto Google Docs, compare **Consenti l’accesso a Sheets e Slides**, premilo e consenti l’accesso a entrambi. Google chiede di consentire alla tua Machine di vedere i tuoi file Sheets e Slides. Non può modificarli.

A quel punto, la tua Machine legge anche un file Google Sheets o Slides collegato ai messaggi di un’attività o incollato nella sua chat, solo mentre lavora all’attività:

- Da un foglio, legge prima la scheda o le celle collegate, poi le altre schede, fino a 2.000 celle. Le formule vengono mostrate come valori. Le schede nascoste vengono lette solo se sono collegate o se viene richiesto.
- Dalle slide, legge il testo e le note del relatore, in ordine. Non legge immagini e grafici.

### Modifica Sheets e Slides

Dopo averli letti, la tua Machine può anche modificare un file Sheets o Slides collegato a un’attività o incollato nella sua chat, come fa con un documento: prepara solo la modifica, **Rivedi le modifiche** te la mostra e non scrive nulla finché non premi **Salva**.

Google le consente di modificare solo i file che scegli. La prima volta, nell’attività compare **Concedi l’accesso**. Premilo, scegli il file nella finestra di Google, poi torna indietro e premi **Salva**. Questa procedura va ripetuta una volta per ogni file.

- In un foglio: nuovi valori per le celle di una scheda, righe aggiunte sotto l’ultima riga o una nuova scheda. Ogni cella mostra il valore prima e dopo. I valori vengono inseriti come testo; una formula viene inserita come formula solo se l’attività lo specifica.
- Nelle slide: testo sostituito in una slide, con il prima e il dopo, oppure una nuova slide con titolo e testo.
- Scrive solo nel file che hai esaminato. Se nel frattempo qualcuno modifica quelle celle o le slide, non viene scritto nulla e l’attività te lo segnala.

Formattazione, grafici, immagini e file Excel o PowerPoint restano invariati.

Per un file grande, specifica nella chat la scheda, le celle o le slide che intendi. Se il file è privato di un’altra persona, è stato eliminato oppure è un file Excel o PowerPoint, l’attività te lo segnala. Un link a Google Drive funziona allo stesso modo se rimanda a un file Google Docs, Sheets o Slides.

## Google Docs sul tuo computer

Sul tuo computer, la tua Machine può creare un nuovo Google Doc in un account Gmail a cui hai già effettuato l’accesso e che ha accesso a Drive. In **Documenti e file** compare come Google Docs, associato a quell’account. Può anche modificare un documento che ha creato lì per un’attività.

Se quell’accesso consente già di leggere Drive, la tua Machine può leggere anche i tuoi Google Docs:

1. Apri **Connessioni**, poi **Documenti e file**.
2. Sotto Google Docs, premi **Leggi i miei Google Docs** nell’account che vuoi usare.

Non serve un secondo accesso e Google non riceve nuove richieste. Se il pulsante non compare, quell’accesso non può leggere Drive.

- Conserva il testo dei tuoi Docs, Sheets (la prima scheda) e Slides, compresi quelli condivisi con te, dal più recente al meno recente. Non include quelli nelle unità condivise.
- Li legge soltanto. Non importa commenti, menzioni o condivisioni, quindi nessuno di questi diventa un’attività.
- L’area è Work o Personal, come per l’account Gmail da cui provengono. Se cambi un’impostazione, cambia anche l’altra.
- Per interrompere, apri Google Docs da quell’account, poi **Dettagli** e **Disconnetti**. Gmail resta collegato e i contenuti già importati rimangono.
- Se disconnetti quell’account Gmail, si interrompe anche la connessione a Google Docs. Te lo segnaliamo prima della conferma.
- I file troppo grandi perché Google possa esportarli vengono esclusi finché non cambiano.

Legge anche un file Google Sheets o Slides collegato a un’attività o incollato nella sua chat, se quell’accesso Google ha già accesso a Drive, Sheets o Slides. Non chiede mai altro a Google e non modifica questi file. Se Google rifiuta l’accesso, attiva l’API di Google Sheets o Slides nel progetto Google associato a quell’accesso.

## Persone e progetti

La pagina di una persona, un’organizzazione o un progetto elenca i relativi **Documenti**, dal più recente al meno recente. Ogni documento si apre nella sua app. Un allegato apre il messaggio in cui è arrivato, mentre una nota senza link si apre qui.

Documenti provenienti dai tuoi messaggi, senza bisogno di altri accessi:

- Link a file Google Docs, Sheets, Slides e Drive, file OneDrive e SharePoint e pagine Notion, Figma e Dropbox, presenti in email, chat e inviti a riunioni.
- File allegati a un messaggio: PDF, Word, Excel, PowerPoint e simili. Immagini e loghi non vengono elencati.
- File condivisi con te tramite le email di Google o Microsoft, associati alla persona che li ha condivisi.

Un documento viene associato a una persona se te l’ha inviato o se gliel’hai inviato insieme ad altre quattro persone al massimo. Essere in Cc non conta, e non contano nemmeno newsletter, email automatiche o messaggi inviati a più di 20 persone. I file di una riunione vengono associati a chi l’ha organizzata e ai partecipanti, se sono al massimo cinque.

Ogni documento compare una sola volta, con l’ultima persona che l’ha condiviso e la data. Se dai tuoi messaggi non si capisce come si chiama, viene mostrato dove è stato inviato, per esempio **In: Q1 renewal**. Se non c’è nemmeno un oggetto, il documento non viene elencato.

Documenti conservati dalla tua Machine, come i tuoi file Word, i Google Docs scelti, le pagine [Notion](notion.md) e le note [Obsidian](obsidian.md):

- Compaiono sulla pagina della persona proprietaria del documento o che l’ha modificato per ultima, e sulla pagina della sua organizzazione.
- Compaiono sulla pagina della persona a cui si riferisce il documento: il titolo o il nome delle cartelle la identifica, oppure il testo la cita più volte. Il solo nome non basta. Se due persone hanno lo stesso nome e il documento non specifica a chi si riferisce, non compare su nessuna delle due pagine.
- Compaiono sulla pagina di un progetto se i suoi messaggi rimandano al Google Doc oppure se il documento porta il suo nome o parla del progetto.

Non serve l’IA e non ci sono costi aggiuntivi. Dopo un aggiornamento, i messaggi e le note meno recenti vengono letti poco alla volta, quindi una pagina può riempirsi nell’arco di alcune ore.

Per preparare un’attività, vengono usati i documenti conservati appartenenti alle persone coinvolte o modificati da loro, oltre a quelli del progetto.

Sono elencati solo i documenti che puoi aprire. Un documento o una nota Personal non compare mai in una pagina Work, e un documento Work non compare mai in una pagina Personal. I documenti restano fuori dal Graph del tuo team e un’IA collegata non riceve questo elenco.

## Work o Personal

La connessione segue l’etichetta Work o Personal, come per la posta. I documenti Work possono arrivare al Graph del tuo team in base alle [regole di condivisione](sharing-rules.md). Quelli Personal non vengono mai condivisi in questo modo.

## Rimuovi la connessione

Apri **Connessioni**, poi Microsoft OneDrive o Google Docs, **Dettagli** e **Disconnetti**. La lettura si interrompe. I contenuti già importati restano. Su una Machine ospitata, **Rimuovi ↗** apre la relativa riga nella pagina di configurazione: premi **Rimuovi** lì.
