---
title: Microsoft OneDrive
area: connections
summary: Commenti, menzioni e modifiche rilevate nei tuoi file Word su OneDrive. I nuovi documenti e le modifiche aspettano il tuo OK.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/graph/doc_about.py, machine/graph/about_rules.py, machine/sources/doc_shared.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 040927963beb9a14
---
## Cosa legge

**Microsoft OneDrive** legge i tuoi file Word su OneDrive, sia su una Machine ospitata che sul tuo computer. Non serve collegare Outlook. Per Google Docs, vedi più avanti. Include:

- Commenti e risposte sui tuoi file Word, compresi i commenti in cui ti menzionano.
- Modifiche rilevate nei tuoi file Word.
- Il testo dei file Word nel tuo OneDrive personale, salvato come conoscenza (vedi sotto).

La prima sincronizzazione copre gli ultimi 7 giorni. Ogni elemento è collegato alle persone e ai progetti del tuo [Graph](graph.md). Un commento che richiede il tuo intervento diventa un’attività.

## Cosa conserva

La tua Machine conserva il testo dei tuoi documenti, così sa cosa contengono quando lavora a un’attività. Non devi attivare nulla.

- Da Microsoft OneDrive: i file Word, PDF e di testo, Markdown e CSV nel tuo OneDrive personale.
- Da Google Docs: i documenti che hai scelto per la tua Machine e quelli che ha creato. Non vede il resto del tuo Drive. Se le concedi l’accesso a tutto il Drive, conserva anche i tuoi fogli Sheets (la prima scheda) e le presentazioni Slides.

Li mantiene aggiornati: una modifica viene acquisita quando il documento resta inattivo per circa 15 minuti. Dopo la prima sincronizzazione, acquisisce anche i documenti meno recenti, alcuni alla volta.

Conserva tutti i contenuti di un documento lungo, suddividendolo in parti, e sa dove si trova ciascuna parte: il titolo, la pagina di un PDF o le celle di un foglio. Quando fai una domanda, quando lavora a un’attività o quando un’IA collegata ha **Messaggi** attivi, recupera la parte che contiene la risposta, non solo l’inizio.

Li trovi con la Ricerca. Quando lavora a un’attività, usa solo i documenti della relativa area, Lavoro o Personale. Un documento non diventa mai un’attività da solo.

Se un documento viene eliminato, spostato nel cestino, non è più condiviso con te o viene spostato fuori da OneDrive, il testo e i commenti vengono rimossi dalla tua Machine. Se non riesce a verificare l’accesso a Google, la copia salvata non viene rimossa.

I file che altre persone condividono con te su OneDrive, quelli nelle unità condivise, i PDF scansionati e gli altri tipi di file non vengono conservati. La tua Machine li legge solo quando servono per un’attività.

## File condivisi da altre persone

A partire da novembre 2026, Microsoft non mostrerà più questi file nell’elenco. Da quel momento, le condivisioni e le menzioni nei file di altre persone arriveranno alla tua Machine solo tramite le email di Microsoft. Collega anche [Outlook](microsoft.md) e lascia attive queste email. Un’attività creata da una di queste email la apre, e il pulsante nell’email apre il file. Le condivisioni e le menzioni senza un’email non vengono rilevate.

## Cosa può fare

Quando un’attività ha bisogno del testo di un documento, la tua Machine legge quel documento solo mentre lavora all’attività. Può leggere file Word, PDF e di testo.

Cerca anche file di qualsiasi tipo nel tuo OneDrive personale e ti fornisce il link. Non cerca nei siti SharePoint né nei file condivisi con te. Non può leggere il testo dei PDF scansionati.

Può preparare una risposta a un commento. Word non permette di pubblicare risposte dall’esterno, quindi devi copiare la bozza in Word.

Non accetta mai un suggerimento, risolve un commento, condivide un file o modifica un documento senza il tuo OK.

Per usarla solo per svolgere attività, disattiva **Leggere commenti e condivisioni** in **Dettagli**. A quel punto trova e legge solo i file necessari per le tue attività e ne crea di nuovi.

## Creare e modificare documenti

La tua Machine può creare un nuovo documento o modificare un documento a cui si riferisce un’attività:

- Crea subito un nuovo documento quando è richiesto dall’attività o da una skill. È privato e si trova nel tuo OneDrive o Google Drive personale. Nell’attività compare **Apri il documento**. La condivisione del documento o l’invio del suo link aspetta il tuo OK.
- Prepara le modifiche a un documento esistente. Premi **Rivedi le modifiche** per vedere ogni paragrafo prima e dopo, poi premi **Salva**. Se chiedi una modifica nella chat dell’attività, la applica subito.
- Scrive solo nel documento che hai visto. Se nel frattempo qualcuno l’ha modificato, non scrive nulla e te lo segnala nell’attività. Chiedile una nuova bozza.
- In Talk legge ad alta voce tutte le modifiche e aspetta un sì esplicito.
- Se Microsoft o Google non consente di creare un nuovo documento, l’attività ti spiega il motivo e mostra **Rivedi e crea** per riprovare.

Può sostituire e aggiungere testo, paragrafi e titoli. In Google Docs può anche applicare la formattazione: grassetto, corsivo, sottolineato, link, titoli, elenchi puntati e numerati, interruzioni di pagina e spaziatura dopo i paragrafi. Nei nuovi documenti Google Docs, la spaziatura viene aggiunta automaticamente. **Rivedi le modifiche** mostra ogni modifica.

Quando scrive in una pagina di qualcun altro, per esempio in una voce di un elenco o in un articolo, prima legge le voci già presenti e ne rispetta titoli, sezioni, lunghezza e tono. Non può creare tabelle e lascia invariati immagini, modifiche rilevate e campi.

Il documento di un’attività di Lavoro viene salvato nell’account di quell’azienda, mai in un account personale. Sul tuo computer, anche un account Google collegato per Gmail con accesso a Drive può ricevere nuovi documenti Google Docs. Se non c’è un account adatto, l’attività ti indica cosa collegare per Lavoro: Microsoft OneDrive o Google Docs, se la tua Machine può usarlo.

Se il documento non è l’ultimo passaggio, per esempio se devi inviare una risposta con il link, l’attività resta aperta e prepara quel passaggio per il tuo OK.

La possibilità di modificare viene attivata al momento del collegamento. Se una connessione meno recente consente solo la lettura, in **Connessioni** compare **Consenti le modifiche**. Premilo una volta e conferma.

## Cosa richiede

Microsoft ti chiede un solo OK: leggere e modificare i tuoi file, compresi quelli condivisi con te. Ogni modifica aspetta comunque il tuo OK nell’attività. L’accesso alla posta e al calendario non cambia.

Se in seguito revochi questo OK, in **Connessioni** Microsoft OneDrive mostra **In attesa del tuo OK per leggere i documenti**.

## Collegare Microsoft OneDrive

Su una Machine ospitata o sul tuo computer associato al tuo account:

- Apri **Connessioni**, poi **Documenti e file**, e scegli **Microsoft OneDrive**.
- Premi **Accedi con Microsoft** e consenti di leggere e modificare i tuoi file.

Se Microsoft non consente la lettura, la connessione non viene aggiunta. Se premi **Consenti le modifiche** e Microsoft non le consente, te lo segnala.

## Google Docs

Su una Machine ospitata, apri **Connessioni**, poi **Documenti e file**, e scegli **Google Docs**. Google ti chiede di consentire alla tua Machine di vedere e modificare i documenti che le indichi e di crearne di nuovi. Non serve collegare Gmail e l’accesso a Gmail non cambia.

A quel punto, la tua Machine:

- Legge un documento Google Docs collegato ai messaggi di un’attività o incollato nella sua chat, solo mentre lavora all’attività.
- Prepara le modifiche a quel documento. Ognuna aspetta il tuo OK, come descritto sopra.
- Crea nuovi documenti privati nel tuo Google Drive.

Se nell’area di un’attività ci sono più connessioni a Google Docs, legge e modifica un file tramite una connessione che può aprirlo e, se necessario, modificarlo.

Conserva il testo dei documenti che hai scelto e di quelli che ha creato, come descritto sopra. Non cerca nel resto del tuo Drive. Vede commenti, condivisioni e suggerimenti solo nei documenti che ha creato. Per accedere ad altro dovrebbe avere accesso a tutto il tuo Drive, ma non te lo chiede.

## Google Sheets e Slides

Se in **Connessioni** Google Docs mostra **Consenti l’accesso a Sheets e Slides**, premilo e concedi l’accesso a entrambi. Google chiede di consentire alla tua Machine di vedere i tuoi file Sheets e Slides. Non può modificarli.

A quel punto, la tua Machine legge anche un file Sheets o Slides collegato ai messaggi di un’attività o incollato nella sua chat, solo mentre lavora all’attività:

- Da un foglio, legge prima la scheda o le celle collegate, poi le altre schede, fino a un massimo di 2.000 celle. Le formule vengono mostrate come valori. Le schede nascoste vengono lette solo se sono collegate o se le richiedi.
- Dalle presentazioni, legge il testo e le note del relatore, in ordine. Non legge immagini e grafici.

### Modificare Sheets e Slides

Dopo averli letti, la tua Machine può anche modificare un file Sheets o Slides collegato a un’attività o incollato nella sua chat, come fa con un documento: prepara la modifica, **Rivedi le modifiche** te la mostra e non scrive nulla finché non premi **Salva**.

Google le consente di modificare solo i file che selezioni. La prima volta, nell’attività compare **Concedi l’accesso**. Premilo, seleziona il file nella finestra di Google, poi torna all’attività e premi **Salva**. Devi farlo una volta per ogni file.

- In un foglio: nuovi valori per le celle di una scheda, righe aggiunte dopo l’ultima riga o una nuova scheda. Per ogni cella viene mostrato il prima e il dopo. I valori vengono inseriti come testo; una formula viene inserita come formula solo se l’attività lo specifica.
- Nelle presentazioni: testo sostituito in una diapositiva, con il prima e il dopo, oppure una nuova diapositiva con titolo e testo.
- Scrive solo nel file che hai visto. Se nel frattempo qualcuno ha modificato le celle o le diapositive, non scrive nulla e te lo segnala nell’attività.

La formattazione, i grafici, le immagini e i file Excel o PowerPoint restano invariati.

Per un file grande, specifica nella chat la scheda, le celle o le diapositive a cui ti riferisci. Se il file è privato di qualcun altro, è stato eliminato o è un file Excel o PowerPoint, l’attività te lo segnala. Un link di Google Drive funziona allo stesso modo se rimanda a un file Google Docs, Sheets o Slides.

## Google Docs sul tuo computer

Sul tuo computer, la tua Machine può creare un nuovo documento Google Docs in un account Gmail a cui hai effettuato l’accesso e che ha già accesso a Drive. Non legge gli altri tuoi documenti Google Docs né i relativi commenti. In **Documenti e file** compare come Google Docs per quell’account. Può anche modificare un documento che ha creato per un’attività.

Legge anche un file Sheets o Slides collegato a un’attività o incollato nella sua chat, se quell’account Google ha già accesso a Drive, Sheets o Slides. Non chiede mai a Google ulteriori autorizzazioni e non modifica i file. Se Google rifiuta l’accesso, attiva l’API Google Sheets o Slides nel progetto Google personale di quell’account.

## Persone e progetti

La pagina di una persona, un’organizzazione o un progetto elenca i **Documenti**, dal più recente. Ogni documento si apre nella sua app. Un allegato apre il messaggio che lo contiene, mentre una nota senza link si apre qui.

Documenti dai tuoi messaggi, senza bisogno di altri accessi:

- Link a file Google Docs, Sheets, Slides e Drive, file OneDrive e SharePoint e pagine Notion, Figma e Dropbox, nelle email, nelle chat e negli inviti alle riunioni.
- File allegati a un messaggio: PDF, Word, Excel, PowerPoint e simili. Le immagini e i loghi non vengono elencati.
- File condivisi con te tramite le email di Google o Microsoft, nella pagina della persona che li ha condivisi.

Un documento viene associato a una persona se te l’ha inviato o se l’hai inviato tu a lei e ad al massimo altre quattro persone. Le persone in Cc non vengono conteggiate, così come le newsletter, le email automatiche e i messaggi inviati a più di 20 persone. I file di una riunione vengono associati a chi l’ha organizzata e ai partecipanti, se sono al massimo cinque.

Ogni documento compare una sola volta, con l’ultima persona che l’ha condiviso e la data. Se dai tuoi messaggi non si capisce come si chiama, vedi dove è stato inviato, per esempio **In: Q1 renewal**. Se non c’è neanche un oggetto, non viene elencato.

Documenti conservati dalla tua Machine, come i tuoi file Word, i documenti Google Docs scelti, le pagine [Notion](notion.md) e le note [Obsidian](obsidian.md):

- Nella pagina della persona proprietaria del documento o che l’ha modificato per ultima, e in quella della sua organizzazione.
- Nella pagina della persona a cui si riferisce il documento: il titolo o il nome di una cartella la identifica, oppure il testo la menziona più volte. Il solo nome non basta. Se due persone hanno lo stesso nome e il documento non specifica a chi si riferisce, il documento non compare in nessuna delle due pagine.
- Nella pagina di un progetto, se i suoi messaggi rimandano al documento Google Docs oppure se il documento porta il nome del progetto o lo riguarda.

Non serve l’IA e non costa nulla in più. Dopo un aggiornamento, i messaggi e le note meno recenti vengono letti poco per volta, quindi una pagina può riempirsi nel giro di qualche ora.

Quando prepara un’attività, usa i documenti conservati delle persone che ne sono proprietarie o li hanno modificati, oltre a quelli del progetto.

Vengono elencati solo i documenti che puoi aprire. Un documento o una nota Personale non compare mai in una pagina Lavoro, e viceversa. I documenti non vengono aggiunti al Graph del tuo team e un’IA collegata non riceve questo elenco.

## Lavoro o Personale

La tua Machine segue l’etichetta Lavoro o Personale della connessione, come per la posta. I documenti di Lavoro possono essere aggiunti al Graph del tuo team in base alle [regole di condivisione](sharing-rules.md). Quelli Personali non vengono mai aggiunti.

## Rimuovere la connessione

Apri **Connessioni**, poi Microsoft OneDrive o Google Docs, **Dettagli** e **Disconnetti**. La tua Machine smette di leggere i documenti, ma conserva quelli già acquisiti. Su una Machine ospitata, **Disconnetti ↗** apre la pagina di configurazione, dove è salvato l’accesso.
