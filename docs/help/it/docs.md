---
title: Microsoft OneDrive
area: connections
summary: Commenti, menzioni e revisioni nei tuoi file Word su OneDrive. I nuovi documenti e le modifiche aspettano il tuo OK.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: f737759347b1c7d6
---
## Cosa legge

**Microsoft OneDrive** legge i tuoi file Word su OneDrive, su una Machine ospitata e sul tuo computer. Non serve collegare Outlook. Per Google Docs, vedi sotto. Importa:

- Commenti e risposte sui tuoi file Word, compresi i commenti in cui ti menzionano.
- Le revisioni nei tuoi file Word.
- Il testo dei file Word nel tuo OneDrive, che conserva come informazioni utili (vedi sotto).

La prima sincronizzazione copre gli ultimi 7 giorni. Ogni elemento è collegato alle persone e ai progetti nel tuo [Graph](graph.md). Un commento che richiede il tuo intervento diventa un’attività.

## Cosa conserva

La tua Machine conserva il testo dei tuoi documenti, così sa cosa contengono quando lavora a un’attività. Non devi attivare nulla.

- Da Microsoft OneDrive: i file Word nel tuo OneDrive.
- Da Google Docs: i documenti che hai scelto per la tua Machine e quelli che ha creato. Non vede il resto del tuo Drive.

Li mantiene aggiornati: importa una modifica quando il documento non cambia da circa 15 minuti. Dopo la prima sincronizzazione importa anche i documenti più vecchi, pochi alla volta.

Puoi trovarli con la Ricerca. Un’attività usa solo i documenti della propria area, Lavoro o Personale. Un documento non diventa mai un’attività da solo.

Quando un documento viene eliminato, cestinato, non è più condiviso con te o viene spostato fuori dal tuo OneDrive, il testo e i commenti vengono rimossi dalla tua Machine.

I file Word condivisi con te da altre persone, i documenti nelle unità condivise, i fogli di Sheets, le presentazioni di Slides e i PDF non vengono conservati. La tua Machine li legge solo quando servono per un’attività.

## File condivisi con te da altre persone

Da novembre 2026 Microsoft non mostrerà più questi file nell’elenco. Da quel momento, le condivisioni e le menzioni nei file di altre persone arriveranno alla tua Machine solo tramite le email inviate da Microsoft. Collega anche [Outlook](microsoft.md) e lascia attive quelle email. Un’attività creata da una di queste email apre il messaggio e il pulsante nell’email apre il file. Le condivisioni o le menzioni senza un’email non vengono rilevate.

## Cosa può fare

Quando un’attività ha bisogno del testo di un documento, la tua Machine legge quel documento solo mentre lavora all’attività. Può leggere file Word, PDF e di testo.

Cerca anche file di qualsiasi tipo nel tuo OneDrive e ti fornisce il link. Non cerca nei siti SharePoint né nei file condivisi con te. Non può leggere il testo di un PDF scansionato.

Può preparare una risposta a un commento. Word non permette di pubblicare risposte dall’esterno, quindi devi copiare la bozza in Word.

Non accetta mai un suggerimento, risolve un commento, condivide un file o modifica un documento senza il tuo OK.

Per usarla solo per svolgere attività, disattiva **Leggere commenti e condivisioni** in **Dettagli**. A quel punto trova e legge solo i file necessari per le tue attività e ne crea di nuovi.

## Creare e modificare documenti

La tua Machine può scrivere un nuovo documento o modificare un documento a cui si riferisce un’attività:

- Può creare subito un nuovo documento quando lo richiedi in un’attività o con una skill. È privato e si trova nel tuo OneDrive o Google Drive. Nell’attività compare **Apri il documento**. La condivisione del documento o l’invio del link aspettano il tuo OK.
- Per un documento esistente, prepara solo la modifica. Premi **Rivedi le modifiche** per vedere ogni paragrafo prima e dopo, poi premi **Salva**. Se chiedi una modifica nella chat dell’attività, la applica subito.
- Scrive solo nel documento che hai visto. Se nel frattempo qualcuno lo ha modificato, non scrive nulla e te lo segnala nell’attività. Chiedi una nuova bozza.
- In Talk legge ad alta voce l’intera modifica e aspetta un sì esplicito.
- Se Microsoft o Google non permette di creare un nuovo documento, l’attività spiega il motivo e mostra **Rivedi e crea** per riprovare.

Può sostituire e aggiungere testo, paragrafi e titoli. In Google Docs può anche applicare la formattazione: grassetto, corsivo, sottolineato, link, titoli, elenchi puntati e numerati, interruzioni di pagina e spazio dopo i paragrafi. Un nuovo documento Google Docs include automaticamente quello spazio. **Rivedi le modifiche** mostra ogni modifica.

Quando scrive in una pagina di qualcun altro, per esempio una voce del suo elenco o un articolo, prima legge le voci già presenti e ne rispetta i titoli, le sezioni, la lunghezza e il tono. Non può creare tabelle. Le immagini, le revisioni e i campi restano invariati.

Il documento di un’attività di lavoro viene salvato nell’account dell’azienda, mai in un account personale. Sul tuo computer, anche un account Google collegato per Gmail e con accesso a Drive può creare nuovi documenti Google Docs. Se non c’è un account adatto, l’attività indica cosa collegare per il lavoro: Microsoft OneDrive o Google Docs, se la tua Machine può usarlo.

Se il documento non è l’ultimo passaggio, per esempio quando devi inviare una risposta con il suo link, l’attività resta aperta e prepara quel passaggio per il tuo OK.

La modifica è inclusa quando colleghi l’account. Una connessione precedente che permette solo di leggere mostra **Consenti le modifiche** in **Connessioni**. Premilo una volta e conferma.

## Cosa richiede

Microsoft ti chiede un solo OK: leggere e modificare i tuoi file, compresi quelli condivisi con te. Ogni modifica aspetta comunque il tuo OK nell’attività. L’accesso alla posta e al calendario non cambia.

Se in seguito revochi quell’OK, Microsoft OneDrive mostra **In attesa del tuo OK per leggere i documenti** in **Connessioni**.

## Collegare Microsoft OneDrive

Su una Machine ospitata o sul tuo computer abbinato al tuo account:

- Apri **Connessioni**, poi **Documenti e file**, e seleziona **Microsoft OneDrive**.
- Premi **Sign in with Microsoft** e consenti di leggere e modificare i tuoi file.

Se Microsoft non consente la lettura, la connessione non viene aggiunta. Se premi **Consenti le modifiche** e Microsoft non consente le modifiche, te lo segnala.

## Google Docs

Su una Machine ospitata, apri **Connessioni**, poi **Documenti e file**, e seleziona **Google Docs**. Google ti chiede di consentire alla tua Machine di vedere e modificare i documenti che le indichi e di crearne di nuovi. Non serve collegare Gmail e l’accesso a Gmail non cambia.

A quel punto, la tua Machine:

- Legge un documento Google Docs collegato ai messaggi di un’attività o incollato nella sua chat solo mentre lavora a quell’attività.
- Prepara le modifiche a quel documento. Ognuna aspetta il tuo OK, come sopra.
- Crea nuovi documenti privati nel tuo Google Drive.

Se nell’area di un’attività ci sono più connessioni a Google Docs, legge e modifica un file tramite una connessione che può aprirlo e, se necessario, modificarlo.

Conserva il testo dei documenti che hai scelto e di quelli che ha creato, come sopra. Non cerca nel resto del tuo Drive. Vede commenti, condivisioni e suggerimenti solo nei documenti che ha creato. Per accedere ad altro dovrebbe avere accesso a tutto il tuo Drive, ma non lo richiede.

## Google Sheets e Slides

Se in **Connessioni**, accanto a Google Docs, compare **Consenti l’accesso a Sheets e Slides**, premilo e consenti l’accesso a entrambi. Google ti chiede di consentire alla tua Machine di vedere i tuoi file Sheets e Slides. Non può modificarli.

A quel punto, la tua Machine legge anche un file Google Sheets o Slides collegato ai messaggi di un’attività o incollato nella sua chat, solo mentre lavora a quell’attività:

- Da un foglio: prima la scheda o le celle collegate, poi le altre schede, fino a 2.000 celle. Una formula viene mostrata come valore. Le schede nascoste vengono lette solo se sono collegate o se viene richiesto.
- Dalle presentazioni: il testo e le note del relatore, nell’ordine in cui compaiono. Le immagini e i grafici non vengono letti.

### Modificare Sheets e Slides

Dopo averli letti, la tua Machine può anche modificare un file Sheets o Slides collegato a un’attività o incollato nella sua chat, come fa con un documento: prepara solo la modifica, **Rivedi le modifiche** la mostra e non scrive nulla finché non premi **Salva**.

Google le consente di modificare solo i file che selezioni. La prima volta, l’attività mostra **Concedi l’accesso**. Premilo, seleziona il file nella finestra di Google, poi torna indietro e premi **Salva**. Devi farlo una volta per ogni file.

- In un foglio: nuovi valori per le celle di una scheda, righe aggiunte sotto l’ultima riga o una nuova scheda. Per ogni cella vengono mostrati il valore precedente e quello nuovo. I valori vengono inseriti come testo; una formula viene inserita come formula solo se lo specifica l’attività.
- Nelle presentazioni: testo sostituito in una diapositiva, con il prima e il dopo, oppure una nuova diapositiva con titolo e testo.
- Scrive solo nel file che hai visto. Se nel frattempo qualcuno ha modificato quelle celle o le diapositive, non scrive nulla e te lo segnala nell’attività.

La formattazione, i grafici, le immagini e i file Excel o PowerPoint restano invariati.

Per un file grande, specifica nella chat la scheda, le celle o le diapositive a cui ti riferisci. Se un file è privato di un’altra persona, è stato eliminato o è un file Excel o PowerPoint, l’attività te lo segnala. Un link di Google Drive funziona allo stesso modo se rimanda a un file Google Docs, Sheets o Slides.

## Google Docs sul tuo computer

Sul tuo computer, la tua Machine può creare un nuovo documento Google Docs nell’account Gmail a cui hai effettuato l’accesso e che ha già accesso a Drive. Non legge gli altri tuoi documenti Google Docs né i relativi commenti. In **Documenti e file** compare come Google Docs, associato a quell’account. Può anche modificare un documento che ha creato lì per un’attività.

Legge anche un file Google Sheets o Slides collegato a un’attività o incollato nella sua chat, se quell’account Google ha già accesso a Drive, Sheets o Slides. Non chiede mai a Google altri permessi e non modifica questi file. Se Google non concede l’accesso, attiva l’API Google Sheets o Slides nel progetto Google di quell’account.

## Persone e progetti

Ogni documento che conserva mostra anche a chi o a cosa appartiene:

- Nella pagina della persona proprietaria o dell’ultima persona che lo ha modificato e nella pagina della sua organizzazione. La tua Machine legge questi nomi direttamente dal file, mai da chi lo ha condiviso.
- Nella pagina di un progetto, se i messaggi del progetto rimandano al documento Google Docs o se il titolo del documento corrisponde al nome del progetto. I file Word vengono associati a un progetto solo in base al titolo.
- Nella preparazione di un’attività, se riguarda quelle persone o quel progetto.

La pagina di una scheda li elenca in **Documenti**, partendo dalla modifica più recente. Ogni documento si apre in Google Docs o Word.

Un documento personale non compare mai in una pagina di lavoro e non viene usato da un’attività di lavoro. Un documento di lavoro non compare mai in una pagina personale. I documenti restano fuori dal Graph del tuo team.

## Lavoro o personale

La tua Machine segue l’etichetta Lavoro o Personale della connessione, come per la posta. I documenti di lavoro possono entrare nel Graph del tuo team, secondo le tue [regole di condivisione](sharing-rules.md). Quelli personali non vi entrano mai.

## Rimuovere la connessione

Apri **Connessioni**, poi Microsoft OneDrive o Google Docs, **Dettagli** e **Disconnetti**. La tua Machine smette di leggere. I contenuti già importati restano. Su una Machine ospitata, **Disconnetti ↗** apre la pagina di configurazione, dove si trova l’accesso.
