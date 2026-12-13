---
title: Microsoft OneDrive
area: connections
summary: Commenti, menzioni e revisioni con rilevamento delle modifiche nei tuoi file Word su OneDrive. I nuovi documenti e le modifiche attendono il tuo OK.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 295f031ff9bbe8dd
---
## Cosa legge

**Microsoft OneDrive** legge i tuoi file Word su OneDrive, su una Machine ospitata e sul tuo computer. Non serve collegare Outlook. Per Google Docs, vedi sotto. Importa:

- Commenti e risposte sui tuoi file Word, inclusi i commenti in cui ti menzionano.
- Le revisioni con rilevamento delle modifiche nei tuoi file Word.
- Il testo dei file Word nel tuo OneDrive personale, conservato come conoscenza (vedi sotto).

La prima sincronizzazione include gli ultimi 7 giorni. Ogni elemento rimanda alle persone e ai progetti nel tuo [Graph](graph.md). Un commento che richiede il tuo intervento diventa un’attività.

## Cosa conserva

La tua Machine conserva il testo dei documenti, così sa cosa contengono quando lavora a un’attività. Non devi attivare nulla.

- Da Microsoft OneDrive: file Word, PDF e file di testo, Markdown e CSV nel tuo OneDrive personale.
- Da Google Docs: i documenti che hai scelto per la tua Machine e quelli che ha creato. Non vede il resto del tuo Drive. Se le concedi l’accesso a tutto il Drive, può vedere anche i tuoi Sheets (la prima scheda) e Slides.

Li mantiene aggiornati: le modifiche vengono importate dopo che il documento è rimasto inattivo per circa 15 minuti. Dopo la prima sincronizzazione, importa anche i documenti più vecchi, alcuni alla volta.

Li trovi con la Ricerca. Un’attività usa solo i documenti della propria area, Lavoro o Personale. Un documento non diventa mai un’attività da solo.

Quando un documento viene eliminato, spostato nel cestino, non è più condiviso con te o viene spostato fuori da OneDrive, il suo testo e i suoi commenti vengono rimossi dalla tua Machine.

I file che altre persone condividono con te su OneDrive, quelli nei drive condivisi, i PDF scansionati e gli altri tipi di file non vengono conservati. La tua Machine li legge solo quando servono per un’attività.

## File condivisi con te da altre persone

A partire da novembre 2026, Microsoft non mostrerà più questi file nell’elenco. Da quel momento, le condivisioni e le menzioni nei file di altre persone raggiungeranno la tua Machine solo tramite le email inviate da Microsoft. Collega anche [Outlook](microsoft.md) e lascia attive quelle email. Un’attività creata da un’email apre il messaggio, e il pulsante apre il file. Le condivisioni o le menzioni senza un’email non vengono rilevate.

## Cosa può fare

Quando un’attività ha bisogno del testo di un documento, la tua Machine legge quel documento solo mentre lavora all’attività. Può leggere file Word, PDF e di testo.

Cerca anche file di qualsiasi tipo nel tuo OneDrive personale e ti dà il link. Non cerca nei siti SharePoint né nei file condivisi con te. Non può leggere il testo di un PDF scansionato.

Può preparare una risposta a un commento. Word non permette di pubblicare risposte dall’esterno, quindi devi copiare la bozza in Word.

Non accetta mai un suggerimento, risolve un commento, condivide un file o modifica un documento senza il tuo OK.

Per usarla solo per svolgere attività, disattiva **Leggere commenti e condivisioni** in **Dettagli**. A quel punto trova e legge solo i file necessari per le tue attività e ne crea di nuovi.

## Crea e modifica documenti

La tua Machine può scrivere un nuovo documento o modificare un documento a cui si riferisce un’attività:

- Crea subito un nuovo documento quando l’attività o una skill lo richiede. È privato e si trova nel tuo OneDrive o Google Drive personale. Nell’attività compare **Apri il documento**. La condivisione o l’invio del link attendono il tuo OK.
- Prepara le modifiche a un documento esistente. Premi **Rivedi le modifiche** per vedere ogni paragrafo prima e dopo la modifica, poi premi **Salva**. Se chiedi una modifica nella chat dell’attività, la applica subito.
- Scrive solo nel documento che hai visto tu. Se nel frattempo qualcuno lo ha modificato, non scrive nulla e te lo segnala nell’attività. Chiedi una nuova bozza.
- In Talk legge ad alta voce l’intera modifica e aspetta un sì esplicito.
- Se Microsoft o Google non permette di creare un documento, l’attività spiega il motivo e mostra **Rivedi e crea** per riprovare.

Può sostituire e aggiungere testo, paragrafi e titoli. In Google Docs può anche applicare la formattazione: grassetto, corsivo, sottolineato, link, titoli, elenchi puntati e numerati, interruzioni di pagina e spazio dopo i paragrafi. Nei nuovi documenti Google, lo spazio viene aggiunto automaticamente. **Rivedi le modifiche** mostra ogni modifica.

Quando scrive per la pagina di qualcun altro, ad esempio una voce del suo elenco o un articolo, prima legge le voci già presenti e si adatta a titoli, sezioni, lunghezza e tono. Non può creare tabelle, e immagini, revisioni con rilevamento delle modifiche e campi restano invariati.

Il documento di un’attività di Lavoro viene salvato nell’account dell’azienda, mai in uno personale. Sul tuo computer, anche un account Google collegato per Gmail con accesso a Drive può ricevere nuovi documenti Google. Se non c’è un account adatto, l’attività ti dice cosa collegare per Lavoro: Microsoft OneDrive o Google Docs, se la tua Machine può usarlo.

Se il documento non è l’ultimo passaggio, ad esempio una risposta con il relativo link, l’attività resta aperta e prepara quel passaggio, in attesa del tuo OK.

La modifica è disponibile quando colleghi il servizio. Se una connessione precedente consente solo la lettura, in **Connessioni** compare **Consenti le modifiche**. Premilo una volta e accetta.

## Cosa richiede

Microsoft ti chiede un solo OK: leggere e modificare i tuoi file, inclusi quelli condivisi con te. Ogni modifica continua ad attendere il tuo OK nell’attività. L’accesso alla posta e al calendario non cambia.

Se in seguito revochi l’OK, in **Connessioni** Microsoft OneDrive mostra **In attesa del tuo OK per leggere i documenti**.

## Collega il servizio

Su una Machine ospitata o sul tuo computer, se è associato al tuo account:

- Apri **Connessioni**, poi **Documenti e file**, e scegli **Microsoft OneDrive**.
- Premi **Accedi con Microsoft** e consenti la lettura e la modifica dei tuoi file.

Se Microsoft non consente la lettura, il servizio non viene aggiunto. Se premi **Consenti le modifiche** e Microsoft non le autorizza, ti avvisa.

## Google Docs

Su una Machine ospitata, apri **Connessioni**, poi **Documenti e file**, e scegli **Google Docs**. Google ti chiede di consentire alla tua Machine di vedere e modificare i documenti che le indichi e di crearne di nuovi. Non serve collegare Gmail e l’accesso a Gmail non cambia.

A quel punto, la tua Machine:

- Legge un documento Google collegato ai messaggi di un’attività o incollato nella chat dell’attività, solo mentre lavora a quell’attività.
- Prepara le modifiche a quel documento. Ognuna attende il tuo OK, come descritto sopra.
- Crea nuovi documenti privati nel tuo Google Drive.

Se nell’area di un’attività ci sono più connessioni a Google Docs, legge e modifica un file tramite una connessione che può aprirlo e modificarlo.

Conserva il testo dei documenti che hai scelto e di quelli che ha creato, come descritto sopra. Non cerca nel resto del tuo Drive. Vede commenti, condivisioni e suggerimenti solo nei documenti che ha creato. Per accedere agli altri documenti dovrebbe poter accedere a tutto il tuo Drive, cosa che non richiede.

## Google Sheets e Slides

Se in **Connessioni**, accanto a Google Docs, compare **Consenti l’accesso a Sheets e Slides**, premilo e consenti l’accesso a entrambi. Google chiede di consentire alla tua Machine di vedere i tuoi file Sheets e Slides. Non può modificarli.

A quel punto, la tua Machine legge anche un file Google Sheets o Slides collegato ai messaggi di un’attività o incollato nella chat dell’attività, solo mentre lavora a quell’attività:

- Da un foglio, legge prima la scheda o le celle collegate, poi le altre schede, fino a 2.000 celle. Le formule vengono mostrate come valori. Le schede nascoste vengono lette solo se sono collegate o se lo chiedi.
- Dalle presentazioni legge il testo e le note del relatore, nell’ordine. Non legge immagini e grafici.

### Modifica Sheets e Slides

Dopo averli letti, la tua Machine può anche modificare un file Sheets o Slides collegato a un’attività o incollato nella chat dell’attività, come fa con un documento: prepara la modifica, **Rivedi le modifiche** la mostra e non scrive nulla finché non premi **Salva**.

Google le consente di modificare solo i file che scegli. La prima volta, l’attività mostra **Concedi l’accesso**. Premilo, scegli il file nella finestra di Google, poi torna all’attività e premi **Salva**. Devi farlo una volta per ogni file.

- In un foglio: nuovi valori nelle celle di una scheda, righe aggiunte sotto l’ultima riga o una nuova scheda. Per ogni cella mostra il prima e il dopo. I valori vengono inseriti come testo; una formula viene inserita come formula solo se l’attività lo specifica.
- Nelle presentazioni: testo sostituito in una diapositiva, con il prima e il dopo, oppure una nuova diapositiva con titolo e testo.
- Scrive solo nel file che hai visto tu. Se nel frattempo qualcuno ha modificato quelle celle o le diapositive, non scrive nulla e te lo segnala nell’attività.

La formattazione, i grafici, le immagini e i file Excel o PowerPoint restano invariati.

Per un file grande, specifica nella chat la scheda, le celle o le diapositive che ti interessano. Se un file è privato di qualcun altro, è stato eliminato oppure è un file Excel o PowerPoint, l’attività te lo segnala. Un link di Google Drive funziona allo stesso modo se rimanda a un file Google Docs, Sheets o Slides.

## Google Docs sul tuo computer

Sul tuo computer, la tua Machine può creare un nuovo documento Google in un account Gmail già aperto e con accesso a Drive. Non legge gli altri tuoi documenti Google né i relativi commenti. In **Documenti e file** compare Google Docs associato a quell’account. Può anche modificare un documento creato lì per un’attività.

Legge anche un file Google Sheets o Slides collegato a un’attività o incollato nella chat dell’attività, se quell’account Google ha già accesso a Drive, Sheets o Slides. Non chiede mai a Google ulteriori autorizzazioni e non modifica i file. Se Google rifiuta l’accesso, attiva l’API di Google Sheets o Slides nel progetto Google associato a quell’account.

## Persone e progetti

Ogni documento che conserva mostra anche a chi appartiene:

- Sulla pagina della persona che ne è proprietaria o che l’ha modificato per ultima, e sulla pagina della sua organizzazione. La tua Machine legge questi nomi direttamente dal file, non dall’elenco delle persone con cui è condiviso.
- Sulla pagina di un progetto, se i messaggi del progetto rimandano al documento Google o se il titolo del documento corrisponde al nome del progetto. I file Word vengono associati a un progetto solo in base al titolo.
- Nella preparazione di un’attività, se riguarda quelle persone o quel progetto.

La pagina di un elemento elenca i documenti in **Documenti**, dal più recente. Ognuno si apre in Google Docs o Word.

Un documento Personale non appare mai in una pagina di Lavoro e non viene usato da un’attività di Lavoro. Allo stesso modo, un documento di Lavoro non appare mai in una pagina Personale. I documenti non vengono inseriti nel Graph del tuo team.

## Lavoro o Personale

Il documento segue l’etichetta Lavoro o Personale della sua connessione, come la posta. I documenti di Lavoro possono comparire nel Graph del tuo team in base alle [regole di condivisione](sharing-rules.md). Quelli Personali non vengono mai aggiunti.

## Rimuovi il servizio

Apri **Connessioni**, poi Microsoft OneDrive o Google Docs, **Dettagli** e **Disconnetti**. Il servizio smette di leggere i file, ma quelli già importati restano. Su una Machine ospitata, **Disconnetti ↗** apre la pagina di configurazione, dove è salvato l’accesso.
