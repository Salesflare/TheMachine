---
title: Microsoft OneDrive
area: connections
summary: Commenti, menzioni e modifiche rilevate nei tuoi file Word su OneDrive. I nuovi documenti e le modifiche restano in attesa del tuo OK.
covers: connector:docs
code: connectors/docs.py, machine/graph/doc_links.py, machine/graph/doc_about.py, machine/graph/about_rules.py, machine/sources/doc_shared.py, machine/sources/doc_pages.py, machine/sources/google_files.py, machine/google_links.py, machine/app/docs.py, machine/sending/doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 05fd7d06f821e9b9
---
## Cosa legge

**Microsoft OneDrive** legge i tuoi file Word su OneDrive, sia su una Machine ospitata sia sul tuo computer. Non serve collegare Outlook. Per Google Docs, vedi più sotto. Recupera:

- Commenti e risposte sui tuoi file Word, inclusi i commenti in cui ti viene menzionato.
- Le modifiche rilevate nei tuoi file Word.
- Il testo dei file Word nel tuo OneDrive personale, che conserva come conoscenza (vedi sotto).

La prima sincronizzazione recupera i 7 giorni precedenti. Ogni elemento è collegato alle persone e ai progetti nel tuo [Graph](graph.md). Un commento che richiede il tuo intervento diventa un’attività.

## Cosa conserva

La tua Machine conserva il testo dei documenti, così sa cosa contengono quando lavora a un’attività. Non devi attivare nulla.

- Da Microsoft OneDrive: i file Word, PDF, di testo, Markdown e CSV nel tuo OneDrive personale.
- Da Google Docs: i documenti che hai selezionato per la tua Machine e quelli che ha creato. Non vede il resto del tuo Drive. Se le concedi l’accesso a tutto il Drive, conserva anche i tuoi Sheets (la prima scheda) e Slides.

Li mantiene aggiornati: una modifica viene acquisita quando il documento non cambia da circa 15 minuti. Dopo la prima sincronizzazione, acquisisce anche i documenti più vecchi, pochi alla volta.

Conserva anche i documenti lunghi per intero, suddividendoli in parti, e sa dove si trova ogni parte: il titolo, la pagina di un PDF o le celle di un foglio. Quando fai una domanda, lavori a un’attività o usi un’IA collegata con **Messaggi** attivi, ricevi la parte pertinente, non solo l’inizio.

Li trovi con la Ricerca. Le attività usano solo i documenti della propria area, Lavoro o Personale. Un documento non diventa mai un’attività da solo.

Se un documento viene eliminato, spostato nel cestino, non è più condiviso con te o viene spostato fuori da OneDrive, il testo e i commenti vengono rimossi dalla tua Machine. Se non riesce a verificare l’accesso a Google, la copia salvata non viene rimossa.

Non conserva i file che altri condividono con te su OneDrive, i file nelle unità condivise, i PDF scansionati o altri tipi di file. La tua Machine li legge solo quando servono per un’attività.

## File condivisi con te

Da novembre 2026 Microsoft non mostrerà più questi file nell’elenco. Le condivisioni e le menzioni nei file di altre persone arriveranno alla tua Machine solo tramite le email inviate da Microsoft. Collega anche [Outlook](microsoft.md) e lascia attive queste email. Un’attività creata da una di queste email la apre, e il relativo pulsante apre il file. Le condivisioni o le menzioni senza un’email non vengono rilevate.

## Cosa può fare

Quando un’attività ha bisogno del testo di un documento, la tua Machine legge solo quel documento e solo mentre lavora all’attività. Può leggere file Word, PDF e di testo.

Cerca anche file di qualsiasi tipo nel tuo OneDrive personale e ti fornisce il link. Non cerca nei siti SharePoint né nei file condivisi con te. Non può leggere il testo di un PDF scansionato.

Può preparare una risposta a un commento. Word non permette di pubblicare risposte dall’esterno, quindi copia la bozza in Word.

Non accetta mai un suggerimento, risolve un commento, condivide un file o modifica un documento senza il tuo OK.

Per usarla solo per svolgere attività, disattiva **Leggere commenti e condivisioni** in **Dettagli**. In questo modo trova e legge solo i file necessari per le tue attività e ne crea di nuovi.

## Crea e modifica documenti

La tua Machine può creare un nuovo documento o modificare un documento a cui si riferisce un’attività:

- Può creare subito un nuovo documento se l’attività o una skill lo richiede. Il documento è privato e si trova nel tuo OneDrive o Google Drive personale. Nell’attività compare **Apri il documento**. La condivisione del documento o l’invio del link restano in attesa del tuo OK.
- Prepara le modifiche a un documento esistente. Premi **Rivedi le modifiche** per vedere ogni paragrafo prima e dopo, poi premi **Salva**. Le modifiche che richiedi nella chat dell’attività vengono applicate subito.
- Scrive solo nel documento così come lo hai visto. Se nel frattempo qualcuno lo ha modificato, non viene scritto nulla e l’attività te lo segnala. Chiedi una nuova bozza.
- In Talk legge ad alta voce l’intera modifica e aspetta un sì esplicito.
- Se Microsoft o Google non consentono di creare un nuovo documento, l’attività spiega il motivo e mostra **Rivedi e crea** per riprovare.

Può sostituire e aggiungere testo, paragrafi e titoli. In Google Docs può anche applicare la formattazione: grassetto, corsivo, sottolineato, link, titoli, elenchi puntati e numerati, interruzioni di pagina e spazio dopo i paragrafi. Nei nuovi documenti Google, lo spazio viene aggiunto automaticamente. **Rivedi le modifiche** mostra ogni modifica.

Quando scrive in una pagina di qualcun altro, per esempio una voce in un elenco o un articolo, prima legge le voci esistenti e ne riprende i titoli, le sezioni, la lunghezza e il tono. Non può creare tabelle. Immagini, modifiche rilevate e campi restano invariati.

I documenti delle attività di Lavoro vengono salvati nell’account dell’azienda, mai in un account personale. Sul tuo computer, un account Google collegato per Gmail con accesso a Drive può anche ricevere nuovi documenti Google. Se non c’è un account adatto, l’attività indica cosa collegare per Lavoro: Microsoft OneDrive o Google Docs, se la tua Machine può usarlo.

Se il documento non è l’ultimo passaggio, per esempio una risposta con il relativo link, l’attività resta aperta e prepara quel passaggio per il tuo OK.

La possibilità di modificare i documenti viene attivata al momento del collegamento. Se una connessione esistente permette solo di leggere, in **Connessioni** compare **Consenti le modifiche**. Premilo una volta e accetta.

## Cosa ti chiede

Microsoft ti chiede un solo OK: leggere e modificare i tuoi file, compresi quelli condivisi con te. Ogni modifica deve comunque attendere il tuo OK nell’attività. L’accesso alla posta e al calendario non cambia.

Se in seguito revochi questo OK, in **Connessioni** Microsoft OneDrive mostra **In attesa del tuo OK per leggere i documenti**.

## Collega il servizio

Su una Machine ospitata o sul tuo computer associato al tuo account:

- Apri **Connessioni**, poi **Documenti e file**, e seleziona **Microsoft OneDrive**.
- Premi **Accedi con Microsoft** e consenti di leggere e modificare i tuoi file.

Se Microsoft non consente la lettura, il servizio non viene aggiunto. Se premi **Consenti le modifiche** e Microsoft non le autorizza, ti verrà indicato.

## Google Docs

Su una Machine ospitata, apri **Connessioni**, poi **Documenti e file**, e seleziona **Google Docs**. Google ti chiede di consentire alla tua Machine di vedere e modificare i documenti che le indichi e di crearne di nuovi. Non serve collegare Gmail e l’accesso a Gmail non cambia.

A quel punto, la tua Machine:

- Legge un documento Google collegato nei messaggi di un’attività o incollato nella sua chat, solo mentre lavora all’attività.
- Prepara le modifiche al documento. Ognuna resta in attesa del tuo OK, come descritto sopra.
- Crea nuovi documenti privati nel tuo Google Drive.

Se nell’area di un’attività ci sono più connessioni a Google Docs, legge e modifica un file tramite una connessione che può aprirlo e modificarlo.

Conserva il testo dei documenti che hai selezionato e di quelli che ha creato, come descritto sopra. Non cerca nel resto del tuo Drive. Vede commenti, condivisioni e suggerimenti solo sui documenti che ha creato. Per vedere altro dovrebbe accedere a tutto il tuo Drive, cosa che non ti chiede.

## Google Sheets e Slides

Se in **Connessioni**, accanto a Google Docs, compare **Consenti l’accesso a Sheets e Slides**, premilo e consenti l’accesso a entrambi. Google ti chiede di autorizzare la tua Machine a vedere i tuoi file Sheets e Slides. Non può modificarli.

A quel punto, la tua Machine legge anche un file Google Sheets o Slides collegato nei messaggi di un’attività o incollato nella sua chat, solo mentre lavora all’attività:

- Da un foglio, legge prima la scheda o le celle collegate, poi le altre schede, fino a 2.000 celle. Una formula viene mostrata come valore. Le schede nascoste vengono lette solo se collegate o richieste.
- Dalle presentazioni legge il testo e le note del relatore, nell’ordine. Non legge immagini e grafici.

### Modifica Sheets e Slides

Una volta che la tua Machine li ha letti, può anche modificare un file Sheets o Slides collegato a un’attività o incollato nella sua chat, come fa con un documento: prepara la modifica, **Rivedi le modifiche** la mostra e non viene scritto nulla finché non premi **Salva**.

Google le consente di modificare solo i file che selezioni. La prima volta, nell’attività compare **Concedi l’accesso**. Premilo, seleziona il file nella finestra di Google, poi torna all’attività e premi **Salva**. Devi farlo una volta per ogni file.

- In un foglio: nuovi valori per celle di una scheda, righe aggiunte sotto l’ultima riga o una nuova scheda. Per ogni cella vengono mostrati il valore precedente e quello nuovo. I valori vengono inseriti come testo; una formula viene inserita come formula solo se l’attività lo richiede.
- Nelle presentazioni: testo sostituito in una diapositiva, con confronto tra prima e dopo, oppure una nuova diapositiva con titolo e testo.
- Scrive solo nel file così come lo hai visto. Se nel frattempo qualcuno ha modificato le celle o le diapositive, non viene scritto nulla e l’attività te lo segnala.

La formattazione, i grafici, le immagini e i file Excel o PowerPoint restano invariati.

Per i file grandi, specifica nella chat la scheda, le celle o le diapositive a cui ti riferisci. Se il file è privato di qualcun altro, è stato eliminato oppure è un file Excel o PowerPoint, l’attività te lo segnala. Un link di Google Drive funziona allo stesso modo se rimanda a un file Google Docs, Sheets o Slides.

## Google Docs sul tuo computer

Sul tuo computer, la tua Machine può creare un nuovo documento Google in un account Gmail connesso, che abbia già accesso a Drive. Non legge gli altri tuoi documenti Google né i relativi commenti. In **Documenti e file** compare come Google Docs, associato a quell’account. Può anche modificare un documento che ha creato lì per un’attività.

Legge anche un file Google Sheets o Slides collegato a un’attività o incollato nella sua chat, se l’account Google connesso ha già accesso a Drive, Sheets o Slides. Non chiede mai a Google ulteriori autorizzazioni e non modifica questi file. Se Google non lo consente, attiva l’API di Google Sheets o Slides nel progetto Google associato a quell’account.

## Persone e progetti

La pagina di una persona, un’organizzazione o un progetto elenca i **Documenti**, dal più recente. Ogni documento si apre nella sua app. Un allegato apre il messaggio in cui è arrivato, mentre una nota senza link si apre qui.

Documenti dai tuoi messaggi, senza bisogno di ulteriori autorizzazioni:

- Link a documenti Google Docs, Sheets, Slides e file Drive, file OneDrive e SharePoint, e pagine in Notion, Figma e Dropbox, inclusi in email, chat e inviti a riunioni.
- File allegati a un messaggio: PDF, Word, Excel, PowerPoint e simili. Immagini e loghi non vengono elencati.
- File condivisi con te tramite le email di Google o Microsoft, elencati sotto la persona che li ha condivisi.

Un documento viene associato a una persona se te l’ha inviato o se l’hai inviato a quella persona e ad al massimo altre quattro. Le persone in Cc non contano, così come non contano newsletter, email automatiche o messaggi inviati a più di 20 persone. I file di una riunione vengono associati a chi l’ha organizzata e ai partecipanti, se sono al massimo cinque.

Ogni documento compare una sola volta, con il nome di chi l’ha condiviso più di recente e la data. Se dai tuoi messaggi non è chiaro come si chiama, vedi dove è stato inviato, per esempio **In: rinnovo Q1**. Se non c’è nemmeno un oggetto, il documento non viene elencato.

Documenti conservati dalla tua Machine, come i tuoi file Word, i documenti Google selezionati, le pagine [Notion](notion.md) e le note [Obsidian](obsidian.md):

- Nella pagina della persona proprietaria del documento o che l’ha modificato per ultima, e nella pagina della sua organizzazione.
- Nella pagina della persona a cui si riferisce il documento: la persona è indicata nel titolo, nel nome della cartella o nel testo, dove viene menzionata più volte. Il solo nome non basta. Se due persone hanno lo stesso nome e il documento non specifica a chi si riferisce, non compare in nessuna delle due pagine.
- Nella pagina di un progetto, se i suoi messaggi rimandano al documento Google o se il documento prende il nome dal progetto o tratta del progetto.

Questa funzione non usa l’IA e non ha costi aggiuntivi. Dopo un aggiornamento, i messaggi e le note meno recenti vengono letti gradualmente, quindi una pagina può riempirsi nell’arco di qualche ora.

Quando prepara un’attività, la tua Machine usa i documenti conservati appartenenti alle persone coinvolte o modificati da loro, oltre a quelli relativi al progetto.

Vengono elencati solo i documenti che puoi aprire. Un documento o una nota Personale non compare mai in una pagina di Lavoro e viceversa. I documenti non vengono aggiunti al Graph del tuo team e un’IA collegata non riceve questo elenco.

## Lavoro o Personale

La tua Machine segue l’etichetta Lavoro o Personale della connessione, come per la posta. I documenti di Lavoro possono essere aggiunti al Graph del tuo team in base alle [regole di condivisione](sharing-rules.md). Quelli Personali non vengono mai aggiunti.

## Rimuovi

Apri **Connessioni**, poi Microsoft OneDrive o Google Docs, **Dettagli** e **Disconnetti**. La tua Machine smette di leggere. I contenuti già acquisiti restano. Su una Machine ospitata, **Rimuovi ↗** apre la relativa riga nella pagina di configurazione: premi **Rimuovi**.
