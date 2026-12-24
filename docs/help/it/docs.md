---
title: Microsoft OneDrive
area: connections
summary: Commenti, menzioni e modifiche tracciate nei tuoi file Word su OneDrive. I nuovi documenti e le modifiche aspettano il tuo OK.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 77eac7638ae7410b
---
## Cosa legge

**Microsoft OneDrive** legge i tuoi file Word su OneDrive, su una Machine ospitata e sul tuo computer. Non è necessario collegare Outlook. Per Google Docs, vedi sotto. Recupera:

- Commenti e risposte sui tuoi file Word, oltre ai commenti che ti menzionano.
- Le modifiche tracciate nei tuoi file Word.
- Il testo dei file Word nel tuo OneDrive personale, conservato come conoscenza (vedi sotto).

La prima sincronizzazione risale a 7 giorni fa. Ogni elemento rimanda alle persone e ai progetti nel tuo [Graph](graph.md). Un commento che richiede il tuo intervento diventa un’attività.

## Cosa conserva

La tua Machine conserva il testo dei tuoi documenti, così sa cosa contengono quando lavora a un’attività. Non devi attivare nulla.

- Da Microsoft OneDrive: i file Word, i PDF e i file di testo, Markdown e CSV nel tuo OneDrive personale.
- Da Google Docs: i documenti che hai scelto per la tua Machine e quelli che ha creato. Non vede il resto del tuo Drive. Se le concedi l’accesso a tutto il Drive, vede anche i tuoi Sheets (la prima scheda) e Slides.

Mantiene i documenti aggiornati: una modifica viene acquisita quando il documento è rimasto inattivo per circa 15 minuti. Dopo la prima sincronizzazione, acquisisce anche i documenti meno recenti, pochi alla volta.

Conserva per intero anche i documenti lunghi, dividendoli in parti, e sa dove si trova ciascuna parte: il titolo, la pagina di un PDF o le celle di un foglio. Quando fai una domanda, durante il lavoro su un’attività o con un’IA collegata e **Messaggi** attivo, riceve la parte con la risposta, non solo l’inizio.

La ricerca li trova. Il lavoro su un’attività usa solo i documenti della sua area, Lavoro o Personale. Un documento non diventa mai un’attività da solo.

Quando un documento viene eliminato, spostato nel cestino, non è più condiviso con te o viene spostato fuori dal tuo OneDrive, il suo testo e i suoi commenti vengono rimossi dalla tua Machine. Se il controllo di accesso a Google non riesce, la copia salvata non viene rimossa.

I file che altri condividono con te su OneDrive, quelli nelle unità condivise, i PDF scansionati e gli altri tipi di file non vengono conservati. La tua Machine li legge solo quando servono per un’attività.

## File che altri condividono con te

Da novembre 2026 Microsoft non mostrerà più questi file nell’elenco. Da allora, le condivisioni e le menzioni nei file altrui arriveranno alla tua Machine solo tramite le email inviate da Microsoft. Collega anche [Outlook](microsoft.md) e lascia attive queste email. Un’attività creata da una di queste email la apre, e il pulsante nell’email apre il file. Le condivisioni o le menzioni senza un’email non vengono rilevate.

## Cosa può fare

Quando per un’attività serve il testo di un documento, la tua Machine legge solo quel documento e solo mentre lavora all’attività. Può leggere file Word, PDF e file di testo.

Cerca anche file di qualsiasi tipo nel tuo OneDrive personale e ti fornisce il link. Non cerca nei siti SharePoint né nei file condivisi con te. Non può leggere il testo di un PDF scansionato.

Può preparare una risposta a un commento. Word non permette di pubblicare risposte dall’esterno, quindi devi copiare la bozza in Word.

Non accetta mai un suggerimento, risolve un commento, condivide un file o modifica un documento senza il tuo OK.

Per usarla solo per svolgere attività, disattiva **Leggere commenti e condivisioni** in **Dettagli**. In questo modo trova e legge solo i file necessari per le tue attività e ne crea di nuovi.

## Creare e modificare documenti

La tua Machine può scrivere un nuovo documento o modificare un documento relativo a un’attività:

- Crea subito un nuovo documento se lo richiedono l’attività o una skill. È privato e si trova nel tuo OneDrive o Google Drive personale. Nell’attività trovi **Apri il documento**. La condivisione o l’invio del link aspettano il tuo OK.
- Prepara le modifiche a un documento esistente senza applicarle. Premi **Rivedi le modifiche** per vedere ogni paragrafo prima e dopo, poi premi **Salva**. Se chiedi una modifica nella chat dell’attività, la applica subito.
- Scrive solo nel documento che hai visualizzato. Se nel frattempo qualcuno lo ha modificato, non scrive nulla e te lo segnala nell’attività. Chiedi di preparare una nuova bozza.
- In Talk, legge ad alta voce tutta la modifica e aspetta un sì esplicito.
- Se Microsoft o Google non consente di creare un documento, l’attività spiega il motivo e mostra **Rivedi e crea** per riprovare.

Può sostituire e aggiungere testo, paragrafi e titoli. In Google Docs può anche applicare la formattazione: grassetto, corsivo, sottolineato, link, titoli, elenchi puntati e numerati, interruzioni di pagina e spazio dopo i paragrafi. Nei nuovi documenti Google Docs aggiunge automaticamente lo spazio. **Rivedi le modifiche** mostra ogni modifica.

Quando scrive in una pagina di qualcun altro, per esempio una voce in un elenco o un articolo, prima legge le voci esistenti e ne segue i titoli, le sezioni, la lunghezza e il tono. Non può creare tabelle; immagini, modifiche tracciate e campi restano invariati.

Il documento di un’attività di Lavoro viene salvato nell’account dell’azienda, mai in un account personale. Sul tuo computer, anche un account Google collegato a Gmail con accesso a Drive può creare nuovi Google Docs. Se non c’è un account adatto, l’attività ti indica cosa collegare per Lavoro: Microsoft OneDrive oppure Google Docs, se la tua Machine può usarlo.

Se il documento non è l’ultimo passaggio, per esempio se devi inviare una risposta con il link, l’attività resta aperta e prepara quel passaggio per il tuo OK.

La possibilità di modificare i documenti viene attivata al momento del collegamento. Se una connessione precedente consente solo la lettura, in **Connessioni** trovi **Consenti le modifiche**. Premilo una volta e poi accetta.

## Cosa ti chiede

Microsoft ti chiede un solo OK: leggere e modificare i tuoi file, compresi quelli condivisi con te. Ogni modifica continua ad aspettare il tuo OK nell’attività. L’accesso alla posta e al calendario non cambia.

Se in seguito ritiri l’OK, Microsoft OneDrive mostra **In attesa del tuo OK per leggere i documenti** in **Connessioni**.

## Collegarlo

Su una Machine ospitata o sul tuo computer abbinato al tuo account:

- Apri **Connessioni**, poi **Documenti e file**, e seleziona **Microsoft OneDrive**.
- Premi **Accedi con Microsoft** e consenti la lettura e la modifica dei tuoi file.

Se Microsoft non consente la lettura, la connessione non viene aggiunta. Se premi **Consenti le modifiche** e Microsoft non consente le modifiche, te lo segnala.

## Google Docs

Su una Machine ospitata, apri **Connessioni**, poi **Documenti e file**, e seleziona **Google Docs**. Google ti chiede di consentire l’accesso e le modifiche ai documenti che indichi e la creazione di nuovi documenti. Non è necessario collegare Gmail e l’accesso a Gmail non cambia.

La tua Machine:

- Legge un Google Doc collegato ai messaggi di un’attività o incollato nella sua chat solo mentre lavora a quell’attività.
- Prepara le modifiche al documento. Ognuna aspetta il tuo OK, come descritto sopra.
- Crea nuovi documenti privati nel tuo Google Drive.

Se nell’area di un’attività ci sono più connessioni a Google Docs, legge e modifica un file tramite una connessione che può aprirlo e modificarlo.

Conserva il testo dei documenti che hai scelto e di quelli che ha creato, come descritto sopra. Non cerca nel resto del tuo Drive. Vede commenti, condivisioni e suggerimenti solo nei documenti che ha creato. Per vedere altro dovrebbe accedere a tutto il tuo Drive, ma non te lo chiede.

## Google Sheets e Slides

Se in **Connessioni**, accanto a Google Docs, trovi **Consenti l’accesso a Sheets e Slides**, premilo e consenti l’accesso a entrambi. Google ti chiede di consentire alla tua Machine di vedere i tuoi file Sheets e Slides. Non può modificarli.

Da quel momento, la tua Machine legge anche un file Google Sheets o Slides collegato ai messaggi di un’attività o incollato nella sua chat, ma solo mentre lavora a quell’attività:

- Da un foglio, prima la scheda o le celle collegate, poi le altre schede, fino a 2.000 celle. Una formula viene mostrata come valore. Le schede nascoste vengono lette solo se sono collegate o se lo chiedi.
- Dalle presentazioni, il testo e le note del relatore, nell’ordine. Immagini e grafici non vengono letti.

### Modificare Sheets e Slides

Dopo averli letti, la tua Machine può anche modificare un file Sheets o Slides collegato a un’attività o incollato nella sua chat, come fa con un documento: prepara soltanto la modifica, **Rivedi le modifiche** te la mostra e non scrive nulla finché non premi **Salva**.

Google le consente di modificare solo i file che scegli. La prima volta, l’attività mostra **Concedi l’accesso**. Premilo, seleziona il file nella finestra di Google, poi torna all’attività e premi **Salva**. Va fatto una volta per ogni file.

- In un foglio: nuovi valori nelle celle di una scheda, righe aggiunte sotto l’ultima riga o una nuova scheda. Per ogni cella vedi il prima e il dopo. I valori vengono inseriti come testo; una formula viene inserita come formula solo se l’attività lo specifica.
- Nelle presentazioni: testo sostituito in una diapositiva, con il prima e il dopo, oppure una nuova diapositiva con titolo e testo.
- Scrive solo nel file che hai visualizzato. Se nel frattempo qualcuno ha modificato quelle celle o le diapositive, non scrive nulla e te lo segnala nell’attività.

La formattazione, i grafici, le immagini e i file Excel o PowerPoint restano invariati.

Per un file di grandi dimensioni, specifica nella chat la scheda, le celle o le diapositive a cui ti riferisci. Se un file è privato di qualcun altro, è stato eliminato o è un file Excel o PowerPoint, l’attività te lo segnala. Un link di Google Drive funziona allo stesso modo se rimanda a un file Google Docs, Sheets o Slides.

## Google Docs sul tuo computer

Sul tuo computer, la tua Machine può creare un nuovo Google Doc in un account Gmail con cui hai effettuato l’accesso e che dispone già dell’accesso a Drive. Non legge gli altri tuoi Google Docs né i relativi commenti. In **Documenti e file** lo trovi come Google Docs, associato a quell’account. Può anche modificare un documento creato lì per un’attività.

Legge anche un file Google Sheets o Slides collegato a un’attività o incollato nella sua chat, se quell’account Google ha già accesso a Drive, Sheets o Slides. Non chiede mai a Google ulteriori autorizzazioni e non modifica questi file. Se Google nega l’accesso, attiva l’API di Google Sheets o Slides nel progetto Google personale associato a quell’account.

## Persone e progetti

Ogni documento conservato mostra anche a chi è associato:

- Nella pagina della persona che lo possiede o che l’ha modificato per ultima e nella pagina della sua organizzazione. La tua Machine legge i nomi dal documento stesso, mai da chi lo ha condiviso.
- Nella pagina di un progetto, se i messaggi rimandano al Google Doc o se il titolo del documento corrisponde al nome del progetto. I file Word vengono associati a un progetto solo in base al titolo.
- Nella preparazione di un’attività, se riguarda quelle persone o quel progetto.

La pagina di una scheda li elenca sotto **Documenti**, dal più recente. Ognuno si apre in Google Docs o Word.

Un documento Personale non appare mai in una pagina di Lavoro né viene usato da un’attività di Lavoro. Un documento di Lavoro non appare mai in una pagina Personale. I documenti non vengono aggiunti al Graph del tuo team.

## Lavoro o personale

La tua Machine segue l’etichetta Lavoro o Personale della connessione, come per la posta. I documenti di Lavoro possono essere aggiunti al Graph del tuo team secondo le tue [regole di condivisione](sharing-rules.md). Quelli Personali non vengono mai aggiunti.

## Rimuoverlo

Apri **Connessioni**, seleziona Microsoft OneDrive o Google Docs, poi **Dettagli** e **Disconnetti**. La tua Machine smette di leggere. I contenuti già acquisiti restano. Su una Machine ospitata, **Disconnetti ↗** apre la pagina di configurazione, dove è salvato l’accesso.
