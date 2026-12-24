---
title: Microsoft OneDrive
area: connections
summary: Commenti, menzioni e modifiche revisionate nei tuoi file Word su OneDrive. I nuovi documenti e le modifiche aspettano il tuo OK.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, doc_pages.py, machine/sources/google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: a6b672b8138cbc52
---
## Cosa legge

**Microsoft OneDrive** legge i tuoi file Word su OneDrive, su una Machine ospitata e sul tuo computer. Non serve collegare Outlook. Per Google Docs, vedi sotto. Recupera:

- Commenti e risposte sui tuoi file Word, inclusi i commenti in cui ti menzionano.
- Le modifiche revisionate nei tuoi file Word.
- Il testo dei file Word nel tuo OneDrive, che conserva come conoscenza (vedi sotto).

La prima sincronizzazione include gli ultimi 7 giorni. Ogni elemento rimanda alle persone e ai progetti nel tuo [Graph](graph.md). Un commento che richiede il tuo intervento diventa un’attività.

## Cosa conserva

La tua Machine conserva il testo dei documenti, così sa cosa contengono quando lavora a un’attività. Non devi attivare nulla.

- Da Microsoft OneDrive: file Word, PDF e file di testo, Markdown e CSV nel tuo OneDrive.
- Da Google Docs: i documenti che hai scelto per la tua Machine e quelli che ha creato. Non vede il resto del tuo Drive. Se le dai accesso all’intero Drive, vede anche i tuoi Sheets (la prima scheda) e Slides.

Mantiene i documenti aggiornati: acquisisce una modifica quando il documento non cambia da circa 15 minuti. Dopo la prima sincronizzazione, importa anche i documenti meno recenti, pochi alla volta.

Conserva per intero anche i documenti lunghi, suddividendoli in parti, e sa dove si trova ciascuna: il titolo, la pagina di un PDF o le celle di un foglio. Quando fai una domanda, lavori a un’attività o usi un’IA collegata con **Messaggi** attivo, ricevi la parte che contiene la risposta, non solo l’inizio.

La ricerca li trova. Per lavorare a un’attività, usa solo i documenti della relativa area, Lavoro o Personale. Un documento non diventa mai un’attività da solo.

Quando un documento viene eliminato, spostato nel cestino, non è più condiviso con te o viene spostato fuori dal tuo OneDrive, il suo testo e i suoi commenti vengono rimossi dalla tua Machine. Se non riesce a verificare l’accesso a Google, la copia salvata non viene rimossa.

I file che altre persone condividono con te su OneDrive, i file nelle unità condivise, i PDF scansionati e gli altri tipi di file non vengono conservati. La tua Machine li legge solo quando servono per un’attività.

## File condivisi da altre persone

Da novembre 2026 Microsoft non mostrerà più questi file nell’elenco. Da quel momento, le condivisioni e le menzioni nei file di altre persone arrivano alla tua Machine solo tramite le email di Microsoft. Collega anche [Outlook](microsoft.md) e lascia attive queste email. Un’attività creata da un’email apre il messaggio e il relativo pulsante apre il file. Le condivisioni o le menzioni senza un’email non vengono rilevate.

## Cosa può fare

Quando un’attività ha bisogno del testo di un documento, la tua Machine legge quel documento solo mentre lavora all’attività. Può leggere file Word, PDF e file di testo.

Cerca anche file di qualsiasi tipo nel tuo OneDrive e ti fornisce il link. Non cerca nei siti SharePoint né nei file condivisi con te. Non può leggere il testo dei PDF scansionati.

Può preparare una risposta a un commento. Word non permette di pubblicare risposte dall’esterno, quindi devi copiare la bozza in Word.

Non accetta mai un suggerimento, risolve un commento, condivide un file o modifica un documento senza il tuo OK.

Per usarla solo per svolgere attività, disattiva **Leggere commenti e condivisioni** in **Dettagli**. In questo modo trova e legge solo i file necessari per le tue attività e ne crea di nuovi.

## Creare e modificare documenti

La tua Machine può creare un nuovo documento o modificare un documento a cui si riferisce un’attività:

- Crea subito un nuovo documento se l’attività o una skill lo richiede. È privato e si trova nel tuo OneDrive o Google Drive. Nell’attività compare **Apri il documento**. La condivisione del documento o l’invio del link aspettano il tuo OK.
- Prepara le modifiche a un documento esistente senza applicarle. Premi **Rivedi le modifiche** per vedere ogni paragrafo prima e dopo, poi **Salva**. Se chiedi una modifica nella chat dell’attività, la applica subito.
- Scrive solo nel documento che hai visto. Se nel frattempo qualcuno lo ha modificato, non scrive nulla e te lo comunica nell’attività. Chiedi una nuova bozza.
- In Talk legge ad alta voce l’intera modifica e aspetta un sì esplicito.
- Se Microsoft o Google non permette di creare un documento, l’attività spiega il motivo e mostra **Rivedi e crea** per riprovare.

Può sostituire e aggiungere testo, paragrafi e titoli. In Google Docs può anche applicare la formattazione: grassetto, corsivo, sottolineato, link, titoli, elenchi puntati e numerati, interruzioni di pagina e spazio dopo i paragrafi. Un nuovo documento Google Docs include automaticamente quello spazio. **Rivedi le modifiche** mostra ogni modifica.

Quando scrive su una pagina di qualcun altro, per esempio una voce del suo elenco o un articolo, prima legge le voci già presenti e ne segue i titoli, le sezioni, la lunghezza e il tono. Non può creare tabelle. Immagini, modifiche revisionate e campi restano come sono.

Il documento di un’attività di Lavoro viene salvato nell’account dell’azienda, mai in un account personale. Sul tuo computer, un account Google collegato a Gmail con accesso a Drive può ricevere anche i nuovi documenti Google Docs. Se non c’è un account adatto, l’attività ti dice cosa collegare per Lavoro: Microsoft OneDrive oppure Google Docs, se la tua Machine può usarlo.

Se il documento non è l’ultimo passaggio, per esempio se devi inviare una risposta con il relativo link, l’attività resta aperta e prepara quel passaggio per il tuo OK.

La modifica è inclusa quando colleghi l’account. Se una connessione precedente permette solo la lettura, in **Connessioni** compare **Consenti le modifiche**. Premilo una volta e accetta.

## Quali autorizzazioni richiede

Microsoft ti chiede un solo OK: leggere e modificare i tuoi file, inclusi quelli condivisi con te. Ogni modifica aspetta comunque il tuo OK nell’attività. L’accesso alla posta e al calendario non cambia.

Se in seguito revochi l’autorizzazione, in **Connessioni** Microsoft OneDrive mostra **In attesa del tuo OK per leggere i documenti**.

## Collegarlo

Su una Machine ospitata o sul tuo computer associato al tuo account:

- Apri **Connessioni**, poi **Documenti e file**, e scegli **Microsoft OneDrive**.
- Premi **Accedi con Microsoft** e consenti la lettura e la modifica dei tuoi file.

Se Microsoft non consente la lettura, la connessione non viene aggiunta. Se premi **Consenti le modifiche** e Microsoft non le consente, te lo comunica.

## Google Docs

Su una Machine ospitata, apri **Connessioni**, poi **Documenti e file**, e scegli **Google Docs**. Google ti chiede di consentire alla tua Machine di vedere e modificare i documenti che le indichi e di crearne di nuovi. Non serve collegare Gmail e l’accesso a Gmail non cambia.

A quel punto, la tua Machine:

- Legge un documento Google Docs collegato ai messaggi di un’attività o incollato nella sua chat, solo mentre lavora all’attività.
- Prepara le modifiche al documento. Ognuna aspetta il tuo OK, come descritto sopra.
- Crea nuovi documenti privati nel tuo Google Drive.

Se nell’area di un’attività ci sono più connessioni a Google Docs, legge e modifica un file tramite una connessione che può aprirlo e modificarlo.

Conserva il testo dei documenti che hai scelto e di quelli che ha creato, come descritto sopra. Non cerca nel resto del tuo Drive. Vede commenti, condivisioni e suggerimenti solo nei documenti che ha creato. Per accedere ad altri documenti dovrebbe poter accedere all’intero Drive, ma non te lo chiede.

## Google Sheets e Slides

Se in **Connessioni**, accanto a Google Docs, compare **Consenti l’accesso a Sheets e Slides**, premilo e consenti l’accesso a entrambi. Google chiede di consentire alla tua Machine di vedere i file Sheets e Slides. Non può modificarli.

A quel punto, la tua Machine legge anche un file Google Sheets o Slides collegato ai messaggi di un’attività o incollato nella sua chat, solo mentre lavora all’attività:

- Dai fogli: prima la scheda o le celle collegate, poi le altre schede, fino a 2.000 celle. Una formula viene mostrata come valore. Le schede nascoste vengono lette solo se sono collegate o se le richiedi.
- Dalle presentazioni: il testo e le note del relatore, nell’ordine. Le immagini e i grafici non vengono letti.

### Modificare Sheets e Slides

Dopo averli letti, la tua Machine può anche modificare un file Sheets o Slides collegato a un’attività o incollato nella sua chat, come fa con un documento: prepara la modifica, **Rivedi le modifiche** la mostra e non viene scritto nulla finché non premi **Salva**.

Google le permette di modificare solo i file che selezioni. La prima volta, nell’attività compare **Concedi l’accesso**. Premilo, seleziona il file nella finestra di Google, poi torna all’attività e premi **Salva**. Devi farlo una volta per ogni file.

- In un foglio: nuovi valori per le celle di una scheda, righe aggiunte dopo l’ultima riga o una nuova scheda. Per ogni cella vengono mostrati il valore precedente e quello nuovo. I valori vengono inseriti come testo. Una formula viene inserita come formula solo se l’attività lo specifica.
- Nelle presentazioni: testo sostituito in una diapositiva, con il prima e il dopo, oppure una nuova diapositiva con titolo e testo.
- Scrive solo nel file che hai visto. Se nel frattempo qualcuno ha modificato le celle o le diapositive, non scrive nulla e te lo comunica nell’attività.

Formattazione, grafici, immagini e file Excel o PowerPoint restano come sono.

Per un file grande, indica nella chat la scheda, le celle o le diapositive a cui ti riferisci. Se un file è privato di un’altra persona, è stato eliminato oppure è un file Excel o PowerPoint, l’attività te lo comunica. Un link di Google Drive funziona allo stesso modo se rimanda a un file Google Docs, Sheets o Slides.

## Google Docs sul tuo computer

Sul tuo computer, la tua Machine può creare un nuovo documento Google Docs in un account Gmail a cui hai effettuato l’accesso e che ha già accesso a Drive. Non legge gli altri tuoi documenti Google Docs né i relativi commenti. In **Documenti e file** compare Google Docs associato a quell’account. Può anche modificare un documento che ha creato lì per un’attività.

Legge anche un file Google Sheets o Slides collegato a un’attività o incollato nella sua chat, se quell’account Google ha già accesso a Drive, Sheets o Slides. Non chiede mai a Google altre autorizzazioni e non modifica questi file. Se Google rifiuta l’accesso, attiva l’API Google Sheets o Slides nel progetto Google personale di quell’account.

## Persone e progetti

Ogni documento conservato indica anche a cosa appartiene:

- Nella pagina della persona che lo possiede o che lo ha modificato per ultima e nella pagina della sua organizzazione. La tua Machine legge i nomi dal file stesso, mai dalle persone con cui è condiviso.
- Nella pagina di un progetto, se i messaggi collegati includono il documento Google Docs o se il titolo del documento è il nome del progetto. I file Word vengono associati a un progetto solo in base al titolo.
- Nella preparazione di un’attività, se riguarda quelle persone o quel progetto.

La pagina di un record li elenca in **Documenti**, dalla modifica più recente alla meno recente. Ogni documento si apre in Google Docs o Word.

Un documento Personale non compare mai in una pagina di Lavoro né viene usato da un’attività di Lavoro. Un documento di Lavoro non compare mai in una pagina Personale. I documenti non vengono inclusi nel Graph del tuo team.

## Lavoro o personale

Segue l’etichetta Lavoro o Personale della connessione, come per la posta. I documenti di Lavoro possono entrare nel Graph del tuo team in base alle tue [regole di condivisione](sharing-rules.md). Quelli personali non vengono mai inclusi.

## Rimuoverlo

Apri **Connessioni**, poi Microsoft OneDrive o Google Docs, **Dettagli** e **Disconnetti**. La tua Machine smette di leggere. I contenuti già importati restano. Su una Machine ospitata, **Disconnetti ↗** apre la pagina di configurazione, dove è salvato l’accesso.
