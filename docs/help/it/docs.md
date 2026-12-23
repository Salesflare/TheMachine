---
title: Microsoft OneDrive
area: connections
summary: Commenti, menzioni e modifiche tracciate nei tuoi file Word in OneDrive. I nuovi documenti e le modifiche aspettano il tuo OK.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, machine/sources/google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 3294287640404a79
---
## Cosa legge

**Microsoft OneDrive** legge i tuoi file Word in OneDrive, su una Machine ospitata e sul tuo computer. Non serve collegare Outlook. Per Google Docs, vedi sotto. Importa:

- Commenti e risposte sui tuoi file Word, compresi i commenti in cui ti menzionano.
- Le modifiche tracciate nei tuoi file Word.
- Il testo dei file Word nel tuo OneDrive, che conserva come conoscenza (vedi sotto).

La prima sincronizzazione include gli ultimi 7 giorni. Ogni elemento rimanda alle persone e ai progetti nel tuo [Graph](graph.md). Un commento che richiede il tuo intervento diventa un’attività.

## Cosa conserva

La tua Machine conserva il testo dei tuoi documenti, così sa cosa contengono quando lavora a un’attività. Non devi attivare nulla.

- Da Microsoft OneDrive: i file Word, PDF, di testo, Markdown e CSV nel tuo OneDrive.
- Da Google Docs: i documenti che hai scelto per la tua Machine e quelli che ha creato. Non vede il resto del tuo Drive. Se le concedi l’accesso a tutto il Drive, vede anche i tuoi Sheets (la prima scheda) e Slides.

Li mantiene aggiornati: importa una modifica quando il documento è rimasto invariato per circa 15 minuti. Dopo la prima sincronizzazione, importa anche i documenti più vecchi, pochi alla volta.

Conserva anche i documenti lunghi, suddividendoli in parti, e sa dove si trova ciascuna: il titolo, la pagina di un PDF o le celle di un foglio. Quando fai una domanda, quando lavora a un’attività o quando un’IA collegata ha **Messaggi** attivi, recupera la parte che contiene la risposta, non solo l’inizio.

La Ricerca li trova. Quando lavora a un’attività, usa solo i documenti della sua area, Lavoro o Personale. Un documento non diventa mai un’attività da solo.

Se un documento viene eliminato, spostato nel cestino, non è più condiviso con te o viene spostato fuori dal tuo OneDrive, la tua Machine rimuove il testo e i commenti. Se la verifica dell’accesso Google non va a buon fine, non rimuove una copia salvata.

I file che altre persone condividono con te in OneDrive, quelli nei drive condivisi, i PDF scansionati e gli altri tipi di file non vengono conservati. La tua Machine li legge solo quando servono per un’attività.

## File condivisi da altre persone

A partire da novembre 2026, Microsoft non mostrerà più questi file nell’elenco. Da quel momento, le condivisioni e le menzioni nei file di altre persone raggiungeranno la tua Machine solo tramite le email di Microsoft. Collega anche [Outlook](microsoft.md) e lascia attive queste email. Un’attività creata da una di queste email la apre, e il relativo pulsante apre il file. Le condivisioni o le menzioni senza email non vengono rilevate.

## Cosa può fare

Quando un’attività ha bisogno del testo di un documento, la tua Machine legge solo quel documento e solo mentre lavora all’attività. Può leggere file Word, PDF e di testo.

Cerca anche file di qualsiasi tipo nel tuo OneDrive e ti fornisce il link. Non cerca nei siti SharePoint o nei file condivisi con te. Non può leggere il testo di un PDF scansionato.

Può preparare una bozza di risposta a un commento. Word non permette di pubblicare risposte dall’esterno, quindi devi copiare la bozza in Word.

Non accetta mai un suggerimento, risolve un commento, condivide un file o modifica un documento senza il tuo OK.

Per usarla solo per eseguire attività, disattiva **Leggere commenti e condivisioni** in **Dettagli**. A quel punto trova e legge solo i file necessari per le tue attività e ne crea di nuovi.

## Crea e modifica documenti

La tua Machine può creare un nuovo documento o modificare un documento a cui si riferisce un’attività:

- Può creare subito un nuovo documento se l’attività o una skill lo richiede. È privato e viene salvato nel tuo OneDrive o Google Drive. Nell’attività compare **Apri il documento**. Condividerlo o inviarne il link aspetta il tuo OK.
- Una modifica a un documento esistente viene solo preparata. Premi **Rivedi le modifiche** per vedere ogni paragrafo prima e dopo, poi **Salva**. Se chiedi una modifica nella chat dell’attività, la applica subito.
- Scrive solo nel documento che hai visto. Se nel frattempo qualcuno l’ha modificato, non scrive nulla e l’attività te lo segnala. Chiedi una nuova bozza.
- In Talk, legge ad alta voce l’intera modifica e aspetta un sì chiaro.
- Se Microsoft o Google non consente di creare un nuovo documento, l’attività spiega perché e mostra **Rivedi e crea** per riprovare.

Può sostituire e aggiungere testo, paragrafi e titoli. In Google Docs può anche applicare la formattazione: grassetto, corsivo, sottolineatura, link, titoli, elenchi puntati e numerati, interruzioni di pagina e spaziatura dopo i paragrafi. Un nuovo documento Google applica automaticamente quest’ultima spaziatura. **Rivedi le modifiche** mostra ogni modifica.

Quando scrive in una pagina di qualcun altro, per esempio una voce in un elenco o un articolo, prima legge le voci già presenti e ne riprende titoli, sezioni, lunghezza e tono. Non può creare tabelle. Immagini, modifiche tracciate e campi restano invariati.

Il documento di un’attività di Lavoro viene salvato nell’account dell’azienda, mai in un account personale. Sul tuo computer, un account Google collegato a Gmail e con accesso a Drive può creare anche nuovi documenti Google. Se nessun account è adatto, l’attività ti dice cosa collegare per Lavoro: Microsoft OneDrive o Google Docs, se la tua Machine può usarlo.

Se il documento non è l’ultimo passaggio, per esempio se devi inviare una risposta con il link, l’attività resta aperta e prepara una bozza di quel passaggio per il tuo OK.

La modifica è disponibile quando colleghi l’account. Se una connessione precedente permette solo di leggere, in **Connessioni** mostra **Consenti le modifiche**. Premilo una volta e conferma.

## Cosa richiede

Microsoft ti chiede un solo OK: leggere e modificare i tuoi file, compresi quelli condivisi con te. Ogni modifica deve comunque aspettare il tuo OK nell’attività. L’accesso alla posta e al calendario non cambia.

Se in seguito revochi questo OK, Microsoft OneDrive mostra **In attesa del tuo OK per leggere i documenti** in **Connessioni**.

## Collega Microsoft OneDrive

Su una Machine ospitata o sul tuo computer, se è associata al tuo account:

- Apri **Connessioni**, poi **Documenti e file**, e scegli **Microsoft OneDrive**.
- Premi **Accedi con Microsoft** e consenti di leggere e modificare i tuoi file.

Se Microsoft non consente la lettura, l’account non viene aggiunto. Se premi **Consenti le modifiche** e Microsoft non le consente, la tua Machine te lo segnala.

## Google Docs

Su una Machine ospitata, apri **Connessioni**, poi **Documenti e file**, e scegli **Google Docs**. Google ti chiede di consentire alla tua Machine di vedere e modificare i documenti che le indichi e di crearne di nuovi. Non serve collegare Gmail e il tuo accesso a Gmail non cambia.

A quel punto, la tua Machine:

- Legge un documento Google collegato nei messaggi di un’attività o incollato nella sua chat, solo mentre lavora a quell’attività.
- Prepara le modifiche al documento. Ognuna aspetta il tuo OK, come spiegato sopra.
- Crea nuovi documenti privati nel tuo Google Drive.

Se nell’area di un’attività è collegato più di un account Google Docs, legge e modifica un file tramite un account che può aprirlo e modificarlo.

Conserva il testo dei documenti che hai scelto e di quelli che ha creato, come spiegato sopra. Non cerca nel resto del tuo Drive. Vede commenti, condivisioni e suggerimenti solo nei documenti che ha creato. Per vedere altro dovrebbe accedere a tutto il tuo Drive, ma non te lo chiede.

## Google Sheets e Slides

Se in **Connessioni**, accanto a Google Docs, compare **Consenti l’accesso a Sheets e Slides**, premilo e consenti l’accesso a entrambi. Google chiede di consentire alla tua Machine di vedere i file Sheets e Slides. Non può modificarli.

A quel punto, la tua Machine legge anche un file Google Sheets o Slides collegato nei messaggi di un’attività o incollato nella sua chat, solo mentre lavora a quell’attività:

- Da un foglio, legge prima la scheda o le celle collegate, poi le altre schede, fino a un massimo di 2.000 celle. Una formula viene mostrata come il suo valore. Le schede nascoste vengono lette solo se sono collegate o se lo chiedi.
- Dalle slide, legge il testo e le note del relatore, in ordine. Non legge immagini e grafici.

### Modifica Sheets e Slides

Dopo averli letti, la tua Machine può anche modificare un file Sheets o Slides collegato a un’attività o incollato nella sua chat. Funziona come per un documento: prepara solo la modifica, **Rivedi le modifiche** la mostra e non scrive nulla finché non premi **Salva**.

Google le permette di modificare solo i file che scegli. La prima volta, l’attività mostra **Concedi l’accesso**. Premilo, scegli il file nella finestra di Google, poi torna all’attività e premi **Salva**. Devi farlo una volta per ogni file.

- In un foglio: nuovi valori per le celle di una scheda, righe aggiunte sotto l’ultima riga o una nuova scheda. Per ogni cella viene mostrato il prima e il dopo. I valori vengono inseriti come testo; una formula viene inserita come formula solo se lo specifica l’attività.
- Nelle slide: testo sostituito in una slide, con il prima e il dopo, oppure una nuova slide con titolo e testo.
- Scrive solo nel file che hai visto. Se nel frattempo qualcuno ha modificato quelle celle o quelle slide, non scrive nulla e l’attività te lo segnala.

La formattazione, i grafici, le immagini e i file Excel o PowerPoint restano invariati.

Per un file grande, indica nella chat la scheda, le celle o le slide a cui ti riferisci. Se il file è privato di qualcun altro, è stato eliminato o è un file Excel o PowerPoint, l’attività te lo segnala. Un link di Google Drive funziona allo stesso modo se rimanda a un file Google Docs, Sheets o Slides.

## Google Docs sul tuo computer

Sul tuo computer, la tua Machine può creare un nuovo documento Google nell’account Gmail a cui hai effettuato l’accesso e che ha già accesso a Drive. Non legge gli altri tuoi documenti Google né i relativi commenti. In **Documenti e file** compare come Google Docs, associato a quell’account. Può anche modificare un documento che ha creato lì per un’attività.

Legge anche un file Google Sheets o Slides collegato a un’attività o incollato nella sua chat, se quell’account Google ha già accesso a Drive, Sheets o Slides. Non chiede mai a Google altri permessi e non modifica questi file. Se Google rifiuta l’accesso, attiva l’API di Google Sheets o Slides nel progetto Google associato a quell’account.

## Persone e progetti

Ogni documento che conserva mostra anche a chi o a cosa appartiene:

- Nella pagina della persona che ne è proprietaria o che l’ha modificato per ultima, e nella pagina della sua organizzazione. La tua Machine legge i nomi dal file stesso, mai dalle persone con cui è condiviso.
- Nella pagina di un progetto, se i suoi messaggi rimandano al documento Google o se il titolo del documento corrisponde al nome del progetto. I file Word vengono associati a un progetto solo in base al titolo.
- Nella preparazione di un’attività, se riguarda quelle persone o quel progetto.

La pagina di una scheda li elenca in **Documenti**, dal più recente al meno recente. Ogni documento si apre in Google Docs o Word.

Un documento Personale non compare mai in una pagina di Lavoro né raggiunge un’attività di Lavoro. Un documento di Lavoro non compare mai in una pagina Personale né raggiunge un’attività Personale. I documenti non entrano mai nel Graph del tuo team.

## Lavoro o Personale

Come per la posta, segue l’etichetta Lavoro o Personale della connessione. I documenti di Lavoro possono entrare nel Graph del tuo team in base alle [regole di condivisione](sharing-rules.md). Quelli Personali non vi entrano mai.

## Rimuovi la connessione

Apri **Connessioni**, poi Microsoft OneDrive o Google Docs, **Dettagli** e **Disconnetti**. La tua Machine smette di leggere i file, ma conserva ciò che ha già importato. Su una Machine ospitata, **Disconnetti ↗** apre la pagina di configurazione, dove è salvato l’accesso.
