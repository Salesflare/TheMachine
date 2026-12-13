---
title: Microsoft OneDrive
area: connections
summary: Commenti, menzioni e modifiche registrate nei tuoi file Word su OneDrive. I nuovi documenti e le modifiche aspettano il tuo OK.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 4d804b8bc6d22791
---
## Cosa legge

**Microsoft OneDrive** legge i tuoi file Word su OneDrive, sia su una Machine ospitata sia sul tuo computer. Non serve collegare Outlook. Per Google Docs, vedi sotto. Importa:

- Commenti e risposte sui tuoi file Word, inclusi i commenti in cui ti menzionano.
- Le modifiche registrate nei tuoi file Word.
- Il testo dei file Word nel tuo OneDrive personale, che conserva come conoscenza (vedi sotto).

La prima sincronizzazione copre i 7 giorni precedenti. Ogni elemento rimanda alle persone e ai progetti nel tuo [Graph](graph.md). Un commento che richiede il tuo intervento diventa un’attività.

## Cosa conserva

La tua Machine conserva il testo dei tuoi documenti, così sa cosa contengono quando lavora a un’attività. Non devi attivare nulla.

- Da Microsoft OneDrive: i file Word, i PDF e i file di testo, Markdown e CSV nel tuo OneDrive personale.
- Da Google Docs: i documenti che hai scelto per la tua Machine e quelli che ha creato. Non vede il resto del tuo Drive. Se le concedi l’accesso a tutto il Drive, vede anche i tuoi Sheets (la prima scheda) e Slides.

Li mantiene aggiornati: importa una modifica quando il documento è rimasto invariato per circa 15 minuti. Dopo la prima sincronizzazione importa anche i documenti più vecchi, pochi alla volta.

Conserva i documenti lunghi per intero, suddividendoli in parti, e sa dove si trova ogni parte: la sezione, la pagina di un PDF o le celle di un foglio. Quando fai una domanda, quando lavora a un’attività e quando un’IA collegata ha **Messaggi** attivi, riceve la parte pertinente, non solo l’inizio.

Li trovi con la Ricerca. Quando lavora a un’attività, usa solo i documenti della relativa area, Lavoro o Personale. Un documento non diventa mai un’attività da solo.

Quando un documento viene eliminato, spostato nel cestino, non è più condiviso con te o viene spostato fuori dal tuo OneDrive, il testo e i commenti vengono rimossi dalla tua Machine.

I file che altre persone condividono con te su OneDrive, i file nei drive condivisi, i PDF scansionati e gli altri tipi di file non vengono conservati. La tua Machine li legge solo quando servono per un’attività.

## File condivisi da altre persone

Da novembre 2026 Microsoft non mostrerà più questi file. Da allora, le condivisioni e le menzioni nei file di altre persone arriveranno alla tua Machine solo tramite le email inviate da Microsoft. Collega anche [Outlook](microsoft.md) e lascia attive queste email. Un’attività creata da una di queste email la apre, e il relativo pulsante apre il file. Le condivisioni e le menzioni senza un’email non vengono rilevate.

## Cosa può fare

Quando per un’attività serve il testo di un documento, la tua Machine legge quel documento solo mentre lavora all’attività. Può leggere file Word, PDF e file di testo.

Cerca anche file di qualsiasi tipo nel tuo OneDrive personale e ti mostra il link. Non cerca nei siti SharePoint né nei file condivisi con te. Non può leggere il testo di un PDF scansionato.

Può preparare una risposta a un commento. Word non permette di pubblicare risposte dall’esterno, quindi devi copiare la bozza in Word.

Non accetta mai un suggerimento, risolve un commento, condivide un file o modifica un documento senza il tuo OK.

Per usarla solo per eseguire attività, disattiva **Leggere commenti e condivisioni** in **Dettagli**. A quel punto trova e legge solo i file necessari per le tue attività e ne crea di nuovi.

## Crea e modifica documenti

La tua Machine può creare un nuovo documento o modificare un documento a cui si riferisce un’attività:

- Crea subito un nuovo documento se l’attività o una skill lo richiede. È privato e si trova nel tuo OneDrive o Google Drive personale. Nell’attività compare **Apri il documento**. La condivisione del documento o l’invio del relativo link aspettano il tuo OK.
- Prepara le modifiche a un documento esistente. Premi **Rivedi le modifiche** per vedere ogni paragrafo prima e dopo, poi premi **Salva**. Se chiedi una modifica nella chat dell’attività, la applica subito.
- Scrive solo nel documento che hai visto. Se nel frattempo qualcuno lo ha modificato, non scrive nulla e te lo segnala nell’attività. Chiedile una nuova bozza.
- In Talk, legge ad alta voce l’intera modifica e aspetta un sì esplicito.
- Se Microsoft o Google non consente di creare un documento, l’attività spiega il motivo e mostra **Rivedi e crea** per riprovare.

Può sostituire e aggiungere testo, paragrafi e titoli. In Google Docs può anche applicare la formattazione: grassetto, corsivo, sottolineato, link, titoli, elenchi puntati e numerati, interruzioni di pagina e spazio dopo i paragrafi. I nuovi documenti Google includono già lo spazio dopo i paragrafi. **Rivedi le modifiche** mostra ogni modifica.

Quando scrive del testo per la pagina di qualcun altro, per esempio una voce in un elenco o un articolo, prima legge le voci già presenti e si adatta ai titoli, alle sezioni, alla lunghezza e al tono. Non può creare tabelle. Le immagini, le modifiche registrate e i campi restano invariati.

Il documento di un’attività di Lavoro viene salvato nell’account dell’azienda, mai in un account personale. Sul tuo computer, anche un account Google collegato a Gmail con accesso a Drive può creare nuovi documenti Google. Se nessun account è adatto, l’attività ti dice cosa collegare per Lavoro: Microsoft OneDrive oppure Google Docs, se la tua Machine può usarlo.

Se il documento non è l’ultimo passaggio, per esempio perché devi inviare una risposta con il relativo link, l’attività resta aperta e prepara quel passaggio per il tuo OK.

La possibilità di modificare è inclusa nel collegamento. Se una connessione precedente permette solo la lettura, in **Connessioni** compare **Consenti le modifiche**. Premilo una volta e accetta.

## Quali autorizzazioni richiede

Microsoft ti chiede un solo OK: leggere e modificare i tuoi file, compresi quelli condivisi con te. Ogni modifica deve comunque aspettare il tuo OK nell’attività. L’accesso alla posta e al calendario non cambia.

Se in seguito revochi l’OK, in **Connessioni** Microsoft OneDrive mostra **In attesa del tuo OK per leggere i documenti**.

## Collega Microsoft OneDrive

Su una Machine ospitata o sul tuo computer associato al tuo account:

- Apri **Connessioni**, poi **Documenti e file**, e scegli **Microsoft OneDrive**.
- Premi **Accedi con Microsoft** e consenti di leggere e modificare i tuoi file.

Se Microsoft non consente la lettura, la connessione non viene aggiunta. Se premi **Consenti le modifiche** e Microsoft non le consente, te lo segnala.

## Google Docs

Su una Machine ospitata, apri **Connessioni**, poi **Documenti e file**, e scegli **Google Docs**. Google ti chiede di consentire alla tua Machine di vedere e modificare i documenti che le indichi e di crearne di nuovi. Non serve collegare Gmail e l’accesso a Gmail non cambia.

A quel punto, la tua Machine:

- Legge un documento Google collegato nei messaggi di un’attività o incollato nella sua chat, solo mentre lavora a quell’attività.
- Prepara le modifiche a quel documento. Ognuna aspetta il tuo OK, come descritto sopra.
- Crea nuovi documenti privati nel tuo Google Drive.

Se nell’area di un’attività è collegato più di un account Google Docs, legge e modifica un file tramite un account che può aprirlo e modificarlo.

Conserva il testo dei documenti che hai scelto e di quelli che ha creato, come descritto sopra. Non cerca nel resto del tuo Drive. Vede commenti, condivisioni e suggerimenti solo nei documenti che ha creato. Per vedere altro dovrebbe accedere a tutto il tuo Drive, ma non lo chiede.

## Google Sheets e Slides

Se in **Connessioni**, accanto a Google Docs, compare **Consenti l’accesso a Sheets e Slides**, premilo e consenti l’accesso a entrambi. Google chiede di permettere alla tua Machine di vedere i tuoi file Sheets e Slides. Non può modificarli.

A quel punto, la tua Machine legge anche un file Google Sheets o Slides collegato nei messaggi di un’attività o incollato nella sua chat, solo mentre lavora a quell’attività:

- Da un foglio, prima la scheda o le celle collegate, poi le altre schede, fino a 2.000 celle. Le formule vengono mostrate come valori. Le schede nascoste vengono lette solo se sono collegate o richieste.
- Dalle presentazioni, legge il testo e le note del relatore, in ordine. Non legge immagini e grafici.

### Modifica Sheets e Slides

Dopo averli letti, la tua Machine può anche modificare un file Sheets o Slides collegato a un’attività o incollato nella sua chat, come fa con un documento: prepara la modifica, **Rivedi le modifiche** la mostra e non scrive nulla finché non premi **Salva**.

Google le consente di modificare solo i file che selezioni. La prima volta, l’attività mostra **Concedi l’accesso**. Premilo, seleziona il file nella finestra di Google, poi torna all’attività e premi **Salva**. Devi farlo una volta per ogni file.

- In un foglio: nuovi valori per le celle di una scheda, nuove righe in fondo o una nuova scheda. Ogni cella mostra il prima e il dopo. I valori vengono inseriti come testo; una formula viene inserita come formula solo se l’attività lo specifica.
- In una presentazione: testo sostituito in una diapositiva, con il prima e il dopo, oppure una nuova diapositiva con titolo e testo.
- Scrive solo nel file che hai visto. Se nel frattempo qualcuno ha modificato quelle celle o le diapositive, non scrive nulla e te lo segnala nell’attività.

La formattazione, i grafici, le immagini e i file Excel o PowerPoint restano invariati.

Per un file grande, specifica nella chat la scheda, le celle o le diapositive a cui ti riferisci. Se il file è privato di qualcun altro, è stato eliminato o è un file Excel o PowerPoint, l’attività te lo segnala. Un link di Google Drive funziona allo stesso modo se rimanda a un file Google Docs, Sheets o Slides.

## Google Docs sul tuo computer

Sul tuo computer, la tua Machine può creare un nuovo documento Google in un account Gmail a cui hai effettuato l’accesso e che ha già accesso a Drive. Non legge gli altri tuoi documenti Google né i relativi commenti. In **Documenti e file** compare come Google Docs per quell’account. Può anche modificare un documento creato lì per un’attività.

Legge anche un file Google Sheets o Slides collegato a un’attività o incollato nella sua chat, se quell’account Google ha già accesso a Drive, Sheets o Slides. Non chiede mai a Google altri permessi e non modifica questi file. Se Google rifiuta l’accesso, attiva l’API di Google Sheets o Slides nel progetto Google dell’account.

## Persone e progetti

Ogni documento conservato mostra anche a chi appartiene:

- Nella pagina della persona che ne è proprietaria o che l’ha modificato per ultima e nella pagina della sua organizzazione. La tua Machine legge questi nomi dal file, mai da chi lo ha condiviso con te.
- Nella pagina di un progetto, se i messaggi rimandano al documento Google o se il titolo del documento corrisponde al nome del progetto. I file Word vengono associati a un progetto solo in base al titolo.
- Nella preparazione di un’attività, se riguarda quelle persone o quel progetto.

La pagina di un record li elenca in **Documenti**, dal più recente. Ogni elemento si apre in Google Docs o Word.

Un documento Personale non compare mai in una pagina di Lavoro né viene usato per un’attività di Lavoro. Allo stesso modo, un documento di Lavoro non compare mai in una pagina Personale. I documenti non vengono inseriti nel Graph del tuo team.

## Lavoro o Personale

Come per la posta, la tua Machine segue l’etichetta Lavoro o Personale della connessione. I documenti di Lavoro possono entrare nel Graph del tuo team in base alle tue [regole di condivisione](sharing-rules.md). Quelli Personali non vi entrano mai.

## Rimuovi la connessione

Apri **Connessioni**, poi Microsoft OneDrive o Google Docs, **Dettagli** e **Disconnetti**. La tua Machine smette di leggere i documenti. Quelli già importati restano. Su una Machine ospitata, **Disconnetti ↗** apre la pagina di configurazione, dove sono salvate le credenziali di accesso.
