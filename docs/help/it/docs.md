---
title: Microsoft OneDrive
area: connections
summary: Commenti, menzioni e modifiche rilevate nei tuoi file Word su OneDrive. I nuovi documenti e le modifiche aspettano il tuo OK.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/graph/doc_about.py, machine/graph/about_rules.py, machine/sources/doc_shared.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 05cce4ed8faa4c7f
---
## Cosa legge

**Microsoft OneDrive** legge i tuoi file Word su OneDrive, su una Machine ospitata e sul tuo computer. Non serve collegare Outlook. Per Google Docs, vedi sotto. Include:

- Commenti e risposte sui tuoi file Word, compresi i commenti in cui ti menzionano.
- Modifiche rilevate nei tuoi file Word.
- Il testo dei file Word nel tuo OneDrive personale, conservato come conoscenza (vedi sotto).

La prima sincronizzazione include gli ultimi 7 giorni. Ogni elemento rimanda alle persone e ai progetti nel tuo [Graph](graph.md). Un commento che richiede il tuo intervento diventa un’attività.

## Cosa conserva

La tua Machine conserva il testo dei tuoi documenti, così sa cosa contengono quando lavora a un’attività. Non devi attivare nulla.

- Da Microsoft OneDrive: i file Word, PDF e di testo, Markdown e CSV nel tuo OneDrive personale.
- Da Google Docs: i documenti che hai scelto per la tua Machine e quelli che ha creato. Non vede il resto del tuo Drive. Se le dai accesso all’intero Drive, può leggere tutti i tuoi Google Docs, oltre ai tuoi Sheets (la prima scheda) e Slides. Sul tuo computer, vedi [Google Docs sul tuo computer](docs.md#google-docs-on-your-own-computer).

Li mantiene aggiornati: importa una modifica quando il documento è rimasto inattivo per circa 15 minuti. Dopo la prima sincronizzazione importa anche i documenti meno recenti, pochi alla volta.

Conserva anche i documenti lunghi, suddividendoli in parti, e sa dove si trova ogni parte: il titolo, la pagina di un PDF o le celle di un foglio. Quando fai una domanda, lavori a un’attività o usi un’IA collegata con **Messaggi** attivi, ricevi la parte che contiene la risposta, non solo l’inizio.

La ricerca li trova. Per un’attività, la tua Machine usa solo i documenti della relativa area, Lavoro o Personale. Un documento non diventa mai un’attività da solo.

Quando un documento viene eliminato, spostato nel cestino, non è più condiviso con te o viene spostato fuori da OneDrive, il testo e i commenti vengono rimossi dalla tua Machine. Se il controllo dell’accesso a Google non va a buon fine, una copia salvata non viene rimossa.

I file che altri condividono con te su OneDrive, i file nelle unità condivise, i PDF scansionati e gli altri tipi di file non vengono conservati. La tua Machine li legge solo quando servono per un’attività.

## File che altri condividono con te

Da novembre 2026, Microsoft non mostrerà più questi file nell’elenco. Da quel momento, le condivisioni e le menzioni nei file di altre persone arriveranno alla tua Machine solo tramite le email inviate da Microsoft. Collega anche [Outlook](microsoft.md) e lascia attive quelle email. Un’attività creata da un’email apre il messaggio e il relativo pulsante apre il file. Le condivisioni e le menzioni senza email non vengono rilevate.

## Cosa può fare

Quando un’attività richiede il testo di un documento, la tua Machine legge quel documento solo mentre ci lavora. Può leggere file Word, PDF e di testo.

Cerca anche file di qualsiasi tipo nel tuo OneDrive personale e ti fornisce il link. Non cerca nei siti SharePoint né nei file condivisi con te. Non può leggere il testo di un PDF scansionato.

Può preparare una risposta a un commento. Word non permette di pubblicare risposte dall’esterno, quindi devi copiare la bozza in Word.

Non accetta mai un suggerimento, risolve un commento, condivide un file o modifica un documento senza il tuo OK.

Per usare la tua Machine solo per svolgere attività, disattiva **Leggere commenti e condivisioni** in **Dettagli**. In questo modo trova e legge solo i file necessari per le tue attività e ne crea di nuovi.

## Creare e modificare documenti

La tua Machine può creare un nuovo documento o modificare un documento a cui si riferisce un’attività:

- Un nuovo documento che crea subito quando l’attività o una skill ne richiede uno. È privato e si trova nel tuo OneDrive o Google Drive. Nell’attività compare **Apri il documento**. Condividerlo o inviarne il link richiede il tuo OK. Se resta da fare altro, per esempio inviare una risposta con il link, l’attività continua finché anche quel passaggio non è pronto.
- Può preparare una modifica a un documento esistente. Premi **Rivedi le modifiche** per vedere ogni paragrafo prima e dopo, poi premi **Salva**. Se chiedi una modifica nella chat dell’attività, la tua Machine la applica subito.
- Scrive solo nel documento così come l’hai visto. Se nel frattempo qualcuno lo ha modificato, non viene scritto nulla e l’attività te lo segnala. Chiedi di preparare una nuova bozza.
- In Parla, legge ad alta voce tutta la modifica e aspetta un sì esplicito.
- Se Microsoft o Google non permette di creare un nuovo documento, l’attività spiega il motivo e mostra **Rivedi e crea** per riprovare.

Può sostituire e aggiungere testo, paragrafi e titoli. In Google Docs può anche applicare la formattazione: grassetto, corsivo, sottolineato, link, titoli, elenchi puntati e numerati, interruzioni di pagina e spaziatura dopo i paragrafi. Nei nuovi Google Docs, la spaziatura viene aggiunta automaticamente. **Rivedi le modifiche** mostra ogni modifica.

Quando scrive in una pagina di qualcun altro, per esempio una voce in un elenco o un articolo, prima legge le voci già presenti e ne segue i titoli, le sezioni, la lunghezza e il tono. Non può creare tabelle, mentre immagini, modifiche rilevate e campi restano invariati.

Il documento di un’attività di Lavoro viene salvato nell’account dell’azienda, mai in uno personale. Sul tuo computer, anche un account Google collegato per Gmail con accesso a Drive può creare nuovi Google Docs. Se non c’è un account adatto, l’attività ti dice cosa collegare per Lavoro: Microsoft OneDrive oppure Google Docs, se la tua Machine può usarlo.

Se il documento non è l’ultimo passaggio, per esempio perché devi inviare una risposta con il link, l’attività resta aperta e prepara quel passaggio per il tuo OK.

La possibilità di modificare i documenti viene attivata quando li colleghi. Se una connessione precedente permette solo la lettura, in **Connessioni** compare **Consenti le modifiche**. Premi il pulsante una volta e conferma.

## Quali autorizzazioni richiede

Microsoft ti chiede un solo OK: leggere e modificare i tuoi file, compresi quelli condivisi con te. Ogni modifica aspetta comunque il tuo OK nell’attività. L’accesso alla posta e al calendario non cambia.

Se in seguito revochi l’autorizzazione, in **Connessioni** accanto a Microsoft OneDrive compare **In attesa del tuo OK per leggere i documenti**.

## Collegarlo

Su una Machine ospitata o sul tuo computer associato al tuo account:

- Apri **Connessioni**, poi **Documenti e file**, e seleziona **Microsoft OneDrive**.
- Premi **Accedi con Microsoft** e consenti la lettura e la modifica dei tuoi file.

Se Microsoft non consente la lettura, la connessione non viene aggiunta. Se premi **Consenti le modifiche** e Microsoft non le consente, la tua Machine te lo segnala.

## Google Docs

Su una Machine ospitata, apri **Connessioni**, poi **Documenti e file**, e seleziona **Google Docs**. Google ti chiede di consentire l’accesso ai documenti che le indichi, le modifiche a quei documenti e la creazione di nuovi documenti. Non serve collegare Gmail e l’accesso a Gmail non cambia.

La tua Machine:

- Legge un Google Doc collegato ai messaggi di un’attività o incollato nella sua chat, solo mentre lavora a quell’attività.
- Prepara le modifiche a quel documento. Ognuna aspetta il tuo OK, come descritto sopra.
- Crea nuovi documenti privati nel tuo Google Drive.

Se nell’area di un’attività ci sono più connessioni a Google Docs, la tua Machine legge e modifica un file tramite una connessione che può aprirlo e, se serve, modificarlo.

Conserva il testo dei documenti che hai scelto e di quelli che ha creato, come descritto sopra. Non cerca nel resto del tuo Drive. Vede commenti, condivisioni e suggerimenti solo nei documenti che ha creato. Per accedere a più documenti dovrebbe poter accedere all’intero Drive, ma non lo richiede.

## Google Sheets e Slides

Se in **Connessioni**, accanto a Google Docs, compare **Consenti l’accesso a Sheets e Slides**, premilo e consenti l’accesso a entrambi. Google chiede di consentire alla tua Machine di vedere i tuoi file Sheets e Slides. Non può modificarli.

La tua Machine può anche leggere un file Google Sheets o Slides collegato ai messaggi di un’attività o incollato nella sua chat, ma solo mentre lavora a quell’attività:

- Da un foglio, legge prima la scheda o le celle collegate, poi le altre schede, fino a 2.000 celle. Una formula viene mostrata come valore. Le schede nascoste vengono lette solo se sono collegate o se lo chiedi.
- Dalle presentazioni, legge il testo e le note del relatore, nell’ordine. Non legge immagini e grafici.

### Modificare Sheets e Slides

Dopo averli letti, la tua Machine può anche modificare un file Sheets o Slides collegato a un’attività o incollato nella sua chat, come fa con un documento: prepara solo la modifica, **Rivedi le modifiche** te la mostra e non viene scritto nulla finché non premi **Salva**.

Google le permette di modificare solo i file che selezioni. La prima volta, nell’attività compare **Concedi l’accesso**. Premilo, seleziona il file nella finestra di Google, poi torna all’attività e premi **Salva**. Devi farlo una volta per ogni file.

- In un foglio: nuovi valori per le celle di una scheda, nuove righe aggiunte dopo l’ultima riga oppure una nuova scheda. Ogni cella mostra il valore precedente e quello nuovo. I valori vengono inseriti come testo; una formula viene inserita come formula solo se l’attività lo specifica.
- Nelle presentazioni: testo sostituito in una diapositiva, con il testo precedente e quello nuovo, oppure una nuova diapositiva con titolo e testo.
- Scrive solo nel file così come l’hai visto. Se nel frattempo qualcuno ha modificato le celle o le diapositive interessate, non viene scritto nulla e l’attività te lo segnala.

La formattazione, i grafici, le immagini e i file Excel o PowerPoint restano invariati.

Per un file grande, indica nella chat la scheda, le celle o le diapositive che intendi usare. Se il file è privato di qualcun altro, è stato eliminato o è un file Excel o PowerPoint, l’attività te lo segnala. Un link di Google Drive funziona allo stesso modo se rimanda a un file Google Docs, Sheets o Slides.

## Google Docs sul tuo computer

Sul tuo computer, la tua Machine può creare un nuovo Google Doc in un account Gmail già connesso e con accesso a Drive. In **Documenti e file**, quell’account mostra la connessione a Google Docs. La tua Machine può anche modificare un documento che ha creato lì per un’attività.

Se quell’accesso permette già di leggere il tuo Drive, la tua Machine può leggere anche i tuoi Google Docs:

1. Apri **Connessioni**, poi **Documenti e file**.
2. In Google Docs, premi **Leggi i miei Google Docs** accanto all’account che vuoi usare.

Non devi accedere una seconda volta e Google non richiede nuove autorizzazioni. Se il pulsante non compare, quell’accesso non permette di leggere il tuo Drive.

- Conserva il testo dei tuoi Docs, Sheets (la prima scheda) e Slides, compresi quelli condivisi con te, dal più recente al meno recente. Non include quelli nelle unità condivise.
- Può solo leggerli. Non importa commenti, menzioni o condivisioni, quindi nessuno di questi diventa un’attività.
- L’area è Lavoro o Personale, come per l’account Gmail da cui provengono. Se modifichi una delle due, cambia anche l’altra.
- Per interrompere la connessione, apri Google Docs da quell’account, poi **Dettagli** e **Disconnetti**. Gmail resta collegato e i contenuti già importati rimangono.
- Se disconnetti quell’account Gmail, si interrompe anche la connessione a Google Docs. Ti viene comunicato prima di confermare.
- I file troppo grandi perché Google possa esportarli vengono esclusi finché non vengono modificati.

La tua Machine legge anche un file Google Sheets o Slides collegato a un’attività o incollato nella sua chat, se quell’accesso Google ha già accesso a Drive, Sheets o Slides. Non chiede mai altre autorizzazioni a Google e non modifica quei file. Se Google rifiuta l’accesso, attiva l’API di Google Sheets o Slides nel progetto Google associato a quell’accesso.

## Persone e progetti

La pagina di una persona, un’organizzazione o un progetto elenca i relativi **Documenti**, dal più recente al meno recente. Ogni documento si apre nella sua app. Un allegato apre il messaggio in cui è arrivato, mentre una nota senza link si apre qui.

Documenti provenienti dai tuoi messaggi, senza autorizzazioni aggiuntive:

- Link a file Google Docs, Sheets, Slides e Drive, file OneDrive e SharePoint e pagine Notion, Figma e Dropbox, presenti in email, chat e inviti alle riunioni.
- File allegati a un messaggio, come PDF, Word, Excel e PowerPoint. Le immagini e i loghi non vengono elencati.
- File condivisi con te tramite le email di Google o Microsoft, nella pagina della persona che li ha condivisi.

Un documento viene associato a una persona se te l’ha inviato, oppure se gliel’hai inviato tu insieme ad altre quattro persone al massimo. Essere in Cc non conta, così come non contano newsletter, email automatiche o messaggi inviati a più di 20 persone. I file di una riunione vengono associati a chi l’ha organizzata e ai partecipanti, se sono al massimo cinque.

Ogni documento compare una sola volta, con l’ultima persona che l’ha condiviso e la data. Se dai tuoi messaggi non si capisce come si chiama, vedi dove è stato inviato, per esempio **In: Rinnovo Q1**. Se manca anche l’oggetto, il documento non viene elencato.

Documenti conservati dalla tua Machine, come i tuoi file Word, i Google Docs selezionati, le pagine [Notion](notion.md) e le note [Obsidian](obsidian.md):

- Sulla pagina della persona che possiede il documento o l’ha modificato per ultima, e su quella della sua organizzazione.
- Sulla pagina della persona a cui si riferisce il documento: il titolo o il nome delle cartelle la identificano, oppure il testo la cita ripetutamente. Il solo nome non basta. Se due persone hanno lo stesso nome e il documento non specifica a chi si riferisce, non compare sulla pagina di nessuna delle due.
- Sulla pagina di un progetto, se i suoi messaggi contengono un link al Google Doc o se il documento porta il suo nome o tratta l’argomento.
- Sulla pagina di un progetto anche senza nominarlo, quando questa funzione è attiva per la tua Machine: un documento molto simile ai messaggi del progetto che nomina una persona che ne fa parte, oppure collegato a un documento già presente, per esempio perché si trova nella stessa cartella. La tua Machine spiega perché il documento è presente e **Togli** lo rimuove definitivamente. Non vengono trovati tutti i documenti: molti restano esclusi, soprattutto quelli che non nominano nessuno del progetto.

Questa operazione non usa l’IA e non ha costi aggiuntivi. Dopo un aggiornamento, i messaggi e le note meno recenti vengono letti poco alla volta, quindi una pagina può riempirsi nell’arco di qualche ora.

Mentre prepara un’attività, la tua Machine usa i documenti conservati che le persone coinvolte possiedono o hanno modificato, oltre a quelli del progetto.

Sono elencati solo i documenti che puoi aprire. Un documento o una nota Personale non compare mai in una pagina di Lavoro, e viceversa. I documenti non vengono aggiunti al Graph del tuo team e un’IA collegata non riceve questo elenco.

## Lavoro o Personale

La tua Machine segue l’etichetta Lavoro o Personale della connessione, come per la posta. I documenti di Lavoro possono finire nel Graph del tuo team, in base alle [regole di condivisione](sharing-rules.md). Quelli Personali non vengono mai condivisi.

## Rimuoverlo

Apri **Connessioni**, poi Microsoft OneDrive o Google Docs, quindi **Dettagli** e **Disconnetti**. La tua Machine smette di leggere i documenti, ma conserva quelli che ha già importato. Su una Machine ospitata, **Rimuovi ↗** apre la relativa riga nella pagina di configurazione: premi **Rimuovi** lì.
