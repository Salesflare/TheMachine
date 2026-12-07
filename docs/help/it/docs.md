---
title: Microsoft OneDrive
area: connections
summary: Commenti, menzioni e modifiche tracciate nei tuoi file Word su OneDrive. I nuovi documenti e le modifiche aspettano il tuo OK.
covers: connector:docs
code: connectors/docs.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: cf10ef848664125c
---
## Cosa legge

**Microsoft OneDrive** legge i tuoi file Word su OneDrive, su una Machine ospitata e sul tuo computer. Non serve collegare Outlook. Per Google Docs, vedi sotto. Importa:

- Commenti e risposte sui tuoi file Word, inclusi i commenti in cui ti viene menzionato.
- Le modifiche tracciate nei tuoi file Word.

La prima sincronizzazione copre gli ultimi 7 giorni. Ogni elemento è collegato alle persone e ai progetti nel tuo [Graph](graph.md). Un commento che richiede il tuo intervento diventa un’attività.

## File condivisi da altre persone

A novembre 2026 Microsoft smetterà di elencare questi file. Da quel momento, le condivisioni e le menzioni nei file di altre persone arriveranno alla tua Machine solo tramite le email di Microsoft. Collega anche [Outlook](microsoft.md) e lascia attive le email. Un’attività creata da una di queste email la apre, e il pulsante nell’email apre il file. Le condivisioni o le menzioni senza un’email non vengono rilevate.

## Cosa può fare

Quando per un’attività serve il testo di un documento, la tua Machine legge quel documento solo mentre lavora all’attività. Può leggere file Word, PDF e di testo.

Cerca anche file di qualsiasi tipo nel tuo OneDrive personale e ti fornisce il link. Non cerca nei siti SharePoint o nei file condivisi con te. Non può leggere il testo di un PDF scansionato.

Può preparare una risposta a un commento. Word non permette di pubblicare risposte dall’esterno, quindi devi copiare la bozza in Word.

Non accetta mai un suggerimento, risolve un commento, condivide un file o modifica un documento senza il tuo OK.

Per usarla solo per svolgere attività, disattiva **Leggere commenti e condivisioni** in **Dettagli**. In questo modo trova e legge solo i file necessari per le tue attività e ne crea di nuovi.

## Creare e modificare documenti

La tua Machine può scrivere un nuovo documento o modificare un documento di cui parla un’attività:

- Crea subito un nuovo documento quando l’attività o una skill lo richiede. È privato e si trova nel tuo OneDrive o Google Drive personale. Nell’attività appare **Apri il documento**. La condivisione del documento o l’invio del link aspettano il tuo OK.
- Per un documento esistente, prepara soltanto la modifica. Premi **Rivedi le modifiche** per vedere ogni paragrafo prima e dopo, poi **Salva**. Se chiedi una modifica nella chat dell’attività, la applica subito.
- Scrive solo nel documento che hai visto. Se nel frattempo qualcuno lo ha modificato, non scrive nulla e te lo segnala nell’attività. Chiedi una nuova bozza.
- In Talk, legge ad alta voce tutta la modifica e aspetta un sì esplicito.
- Se Microsoft o Google non consente di creare un nuovo documento, l’attività spiega il motivo e mostra **Rivedi e crea** per riprovare.

Può sostituire e aggiungere testo, paragrafi e titoli. In Google Docs può anche applicare la formattazione: grassetto, corsivo, sottolineato, link, titoli, elenchi puntati e numerati, interruzioni di pagina e spazio dopo i paragrafi. Nei nuovi documenti Google, lo spazio viene aggiunto automaticamente. **Rivedi le modifiche** mostra ogni modifica.

Quando scrive in una pagina di un’altra persona, ad esempio una voce nel suo elenco o articolo, prima legge le voci esistenti e ne riprende i titoli, le sezioni, la lunghezza e il tono. Non può creare tabelle. Immagini, modifiche tracciate e campi restano invariati.

Il documento di un’attività Fleet di lavoro viene salvato nell’account dell’azienda, mai in un account personale. Sul tuo computer, anche un account Google collegato a Gmail e con accesso a Drive può creare nuovi documenti Google. Se nessun account è adatto, l’attività indica cosa collegare per il lavoro: Microsoft OneDrive oppure Google Docs, se la tua Machine può usarlo.

Se il documento non è l’ultimo passaggio, ad esempio se devi inviare una risposta con il relativo link, l’attività resta aperta e prepara quel passaggio per il tuo OK.

La modifica è inclusa quando colleghi l’account. Se una connessione precedente consente solo la lettura, in **Connessioni** appare **Consenti le modifiche**. Premilo una volta e accetta.

## Cosa ti chiede

Microsoft ti chiede un solo OK: leggere e modificare i tuoi file, compresi quelli condivisi con te. Ogni modifica aspetta comunque il tuo OK nell’attività. L’accesso alla posta e al calendario non cambia.

Se in seguito revochi l’OK, in **Connessioni** Microsoft OneDrive mostra **In attesa del tuo OK per leggere i documenti**.

## Collegare l’account

Su una Machine ospitata o sul tuo computer associato al tuo account:

- Apri **Connessioni**, poi **Documenti e file**, e scegli **Microsoft OneDrive**.
- Premi **Accedi con Microsoft** e consenti la lettura e la modifica dei tuoi file.

Se Microsoft non consente la lettura, l’account non viene aggiunto. Se premi **Consenti le modifiche** e Microsoft non le consente, te lo segnala.

## Google Docs

Su una Machine ospitata, apri **Connessioni**, poi **Documenti e file**, e scegli **Google Docs**. Google ti chiede di consentire alla tua Machine di vedere e modificare i documenti che le indichi e di crearne di nuovi. Non serve collegare Gmail e l’accesso a Gmail non cambia.

Poi la tua Machine:

- Legge un documento Google collegato ai messaggi di un’attività o incollato nella sua chat, solo mentre lavora a quell’attività.
- Prepara le modifiche a quel documento. Ognuna aspetta il tuo OK, come descritto sopra.
- Crea nuovi documenti privati nel tuo Google Drive.

Se nell’area di un’attività ci sono più connessioni a Google Docs, la tua Machine legge e modifica un file tramite una connessione che può aprirlo e potrebbe modificarlo.

Non cerca nel tuo Drive. Vede commenti, condivisioni e suggerimenti solo nei documenti che ha creato. Per vedere altro servirebbe l’accesso all’intero Drive, che non richiede.

## Google Sheets e Slides

Se in **Connessioni**, accanto a Google Docs, appare **Consenti l’accesso a Sheets e Slides**, premilo e consenti l’accesso a entrambi. Google chiede di consentire alla tua Machine di vedere i tuoi file Sheets e Slides. Non può modificarli.

Poi la tua Machine legge anche un file Google Sheets o Slides collegato ai messaggi di un’attività o incollato nella sua chat, solo mentre lavora a quell’attività:

- Nei fogli, legge prima la scheda o le celle collegate, poi le altre schede, fino a 2,000 celle. Le formule vengono mostrate come valori. Le schede nascoste vengono lette solo se sono collegate o se viene richiesto.
- Nelle presentazioni, legge il testo e le note del relatore, in ordine. Non legge immagini e grafici.

### Modificare Sheets e Slides

Dopo averli letti, la tua Machine può anche modificare un file Sheets o Slides collegato a un’attività o incollato nella sua chat, come fa con un documento: prepara soltanto la modifica, **Rivedi le modifiche** la mostra e non viene scritto nulla finché non premi **Salva**.

Google le consente di modificare solo i file che selezioni. La prima volta, nell’attività appare **Concedi l’accesso**. Premilo, seleziona il file nella finestra di Google, poi torna indietro e premi **Salva**. Va fatto una volta per ogni file.

- In un foglio: nuovi valori per le celle di una scheda, righe aggiunte sotto l’ultima riga o una nuova scheda. Per ogni cella viene mostrato il prima e il dopo. I valori vengono inseriti come testo; una formula viene inserita come formula solo se l’attività lo specifica.
- Nelle presentazioni: testo sostituito in una diapositiva, con il prima e il dopo, oppure una nuova diapositiva con titolo e testo.
- Scrive solo nel file che hai visto. Se nel frattempo qualcuno ha modificato quelle celle o le diapositive, non scrive nulla e te lo segnala nell’attività.

La formattazione, i grafici, le immagini e i file Excel o PowerPoint restano invariati.

Per un file grande, specifica nella chat la scheda, le celle o le diapositive che intendi. Se un file è privato di un’altra persona, è stato eliminato o è un file Excel o PowerPoint, l’attività te lo segnala. Un link di Google Drive funziona allo stesso modo se rimanda a un file Google Docs, Sheets o Slides.

## Google Docs sul tuo computer

Sul tuo computer, la tua Machine può creare un nuovo documento Google in un account Gmail con cui hai effettuato l’accesso e che ha già accesso a Drive. Non legge gli altri tuoi documenti Google né i relativi commenti. In **Documenti e file** appare come Google Docs, con l’account usato. Può anche modificare un documento creato lì per un’attività.

Legge anche un file Google Sheets o Slides collegato a un’attività o incollato nella sua chat, se l’account Google con cui hai effettuato l’accesso ha già accesso a Drive, Sheets o Slides. Non chiede mai a Google altri permessi e non li modifica. Se Google non consente l’accesso, attiva l’API Google Sheets o Slides nel progetto Google associato a quell’account.

## Lavoro o personale

La tua Machine segue l’etichetta Lavoro o Personale della connessione, come per la posta. I documenti di lavoro possono essere condivisi con il Graph del tuo team secondo le [regole di condivisione](sharing-rules.md). Quelli personali non vengono mai condivisi.

## Rimuovere la connessione

Apri **Connessioni**, poi Microsoft OneDrive o Google Docs, **Dettagli** e **Disconnetti**. La tua Machine smette di leggere i file. Quelli già importati restano. Su una Machine ospitata, **Disconnetti ↗** apre la pagina di configurazione, dove è salvato l’accesso.
