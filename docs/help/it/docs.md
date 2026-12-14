---
title: Microsoft OneDrive
area: connections
summary: Commenti, menzioni e modifiche tracciate nei file Word in OneDrive. I nuovi documenti e le modifiche aspettano il tuo OK.
covers: connector:docs
code: connectors/docs.py, doc_links.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 5f45b6d995af478e
---
## Cosa legge

**Microsoft OneDrive** legge i tuoi file Word in OneDrive, su una Machine ospitata o sul tuo computer. Non serve collegare Outlook. Per Google Docs, vedi sotto. Importa:

- Commenti e risposte sui tuoi file Word, inclusi quelli in cui ti viene menzionato.
- Le modifiche tracciate nei tuoi file Word.
- Il testo dei file Word nel tuo OneDrive personale, conservato come conoscenza (vedi sotto).

La prima sincronizzazione copre gli ultimi 7 giorni. Ogni elemento rimanda alle persone e ai progetti nel tuo [Graph](graph.md). Un commento che richiede il tuo intervento diventa un’attività.

## Cosa conserva

La tua Machine conserva il testo dei tuoi documenti, così sa cosa contengono quando lavora a un’attività. Non devi attivare nulla.

- Da Microsoft OneDrive: i file Word, i PDF e i file di testo, Markdown e CSV nel tuo OneDrive personale.
- Da Google Docs: i documenti che hai scelto per la tua Machine e quelli che ha creato. Non vede il resto del tuo Drive. Se ha accesso a tutto il tuo Drive, può vedere anche i tuoi Sheets (la prima scheda) e Slides.

Li mantiene aggiornati: importa una modifica quando il documento è rimasto fermo per circa 15 minuti. Dopo la prima sincronizzazione, importa anche i documenti più vecchi, pochi alla volta.

Conserva i documenti lunghi per intero, suddividendoli in parti, e sa dove si trova ciascuna: nell’intestazione, nella pagina di un PDF o nelle celle di un foglio. Una richiesta, il lavoro su un’attività e un’IA collegata con **Messaggi** attivi ricevono la parte che contiene la risposta, non solo l’inizio.

La ricerca li trova. Il lavoro su un’attività usa solo i documenti della sua area, Lavoro o Personale. Un documento non diventa mai un’attività da solo.

Quando un documento viene eliminato, spostato nel cestino, non è più condiviso con te o viene spostato fuori dal tuo OneDrive, il suo testo e i suoi commenti vengono rimossi dalla tua Machine. Se un controllo dell’accesso a Google non riesce, la copia salvata non viene rimossa.

I file che altre persone condividono con te in OneDrive, quelli nei drive condivisi, i PDF scansionati e gli altri tipi di file non vengono conservati. La tua Machine li legge solo quando servono per un’attività.

## File condivisi da altre persone

A partire da novembre 2026, Microsoft non mostrerà più questi file nell’elenco. Da allora, le condivisioni e le menzioni nei file di altre persone arriveranno alla tua Machine solo tramite le email di Microsoft. Collega anche [Outlook](microsoft.md) e lascia attive queste email. Un’attività creata a partire da un’email apre il messaggio e il pulsante al suo interno apre il file. Le condivisioni o le menzioni senza un’email non vengono rilevate.

## Cosa può fare

Quando un’attività ha bisogno del testo di un documento, la tua Machine legge quel documento, solo mentre lavora all’attività. Può leggere file Word, PDF e file di testo.

Cerca anche file di qualsiasi tipo nel tuo OneDrive personale e ti fornisce il link. Non cerca nei siti SharePoint né nei file condivisi con te. Non può leggere il testo di un PDF scansionato.

Può preparare una risposta a un commento. Word non permette di pubblicare risposte dall’esterno, quindi devi copiare la bozza in Word.

Non accetta mai un suggerimento, risolve un commento, condivide un file o modifica un documento senza il tuo OK.

Per usarla solo per eseguire attività, disattiva **Leggere commenti e condivisioni** in **Dettagli**. Da quel momento trova e legge solo i file necessari per le tue attività e ne crea di nuovi.

## Creare e modificare documenti

La tua Machine può creare un nuovo documento o modificare un documento a cui si riferisce un’attività:

- Crea subito un nuovo documento quando lo richiede l’attività o una skill. È privato e viene salvato nel tuo OneDrive o Google Drive personale. Nell’attività compare **Apri il documento**. La condivisione del documento o l’invio del suo link aspettano il tuo OK.
- Prepara le modifiche a un documento esistente. Premi **Rivedi le modifiche** per vedere ogni paragrafo prima e dopo, poi **Salva**. Se chiedi una modifica nella chat dell’attività, la esegue subito.
- Scrive solo nel documento così come l’hai visto. Se nel frattempo qualcuno lo ha modificato, non scrive nulla e te lo segnala nell’attività. Chiedi una nuova bozza.
- In Talk, legge ad alta voce l’intera modifica e aspetta un sì esplicito.
- Se Microsoft o Google non consentono di creare un nuovo documento, l’attività spiega il motivo e mostra **Rivedi e crea** per riprovare.

Può sostituire e aggiungere testo, paragrafi e intestazioni. In Google Docs può anche applicare la formattazione: grassetto, corsivo, sottolineato, link, intestazioni, elenchi puntati e numerati, interruzioni di pagina e spazi dopo i paragrafi. I nuovi documenti Google includono automaticamente questi spazi. **Rivedi le modifiche** mostra ogni modifica.

Quando scrive una parte destinata alla pagina di qualcun altro, come una voce in un elenco o un articolo, prima legge le voci già presenti e ne riprende intestazioni, struttura, lunghezza e tono. Non può creare tabelle, e immagini, modifiche tracciate e campi restano invariati.

Il documento di un’attività di lavoro viene salvato nell’account dell’azienda, mai in un account personale. Sul tuo computer, un account Google collegato per Gmail con accesso a Drive può essere usato anche per creare nuovi documenti Google. Se non c’è un account adatto, l’attività ti dice cosa collegare per il lavoro: Microsoft OneDrive o Google Docs, se la tua Machine può usarlo.

Se il documento non è l’ultimo passaggio, per esempio una risposta con il suo link, l’attività resta aperta e prepara quel passaggio per il tuo OK.

La possibilità di modificare è inclusa nella connessione. Una connessione precedente che consente solo la lettura mostra **Consenti le modifiche** in **Connessioni**. Premilo una volta e accetta.

## Cosa richiede

Microsoft ti chiede un solo OK per leggere e modificare i tuoi file, compresi quelli condivisi con te. Ogni modifica aspetta comunque il tuo OK nell’attività corrispondente. L’accesso alla posta e al calendario non cambia.

Se in seguito ritiri il tuo OK, Microsoft OneDrive mostra **In attesa del tuo OK per leggere i documenti** in **Connessioni**.

## Collegarlo

Su una Machine ospitata o sul tuo computer associato al tuo account:

- Apri **Connessioni**, poi **Documenti e file**, e scegli **Microsoft OneDrive**.
- Premi **Accedi con Microsoft** e consenti di leggere e modificare i tuoi file.

Se Microsoft non consente la lettura, la connessione non viene aggiunta. Se premi **Consenti le modifiche** e Microsoft non le consente, te lo segnala.

## Google Docs

Su una Machine ospitata, apri **Connessioni**, poi **Documenti e file**, e scegli **Google Docs**. Google ti chiede di consentire l’accesso ai documenti che indichi, la possibilità di modificarli e di crearne di nuovi. Non serve collegare Gmail e il tuo accesso a Gmail non cambia.

A quel punto, la tua Machine:

- Legge un documento Google collegato nei messaggi di un’attività o incollato nella sua chat, solo mentre lavora a quell’attività.
- Prepara le modifiche al documento. Ognuna aspetta il tuo OK, come descritto sopra.
- Crea nuovi documenti privati nel tuo Google Drive.

Se nell’area di un’attività è collegato più di un account Google Docs, la tua Machine legge e modifica un file tramite quello che può aprirlo e modificarlo.

Conserva il testo dei documenti che hai scelto e di quelli che ha creato, come descritto sopra. Non cerca nel resto del tuo Drive. Vede commenti, condivisioni e suggerimenti solo nei documenti che ha creato. Per accedere agli altri servirebbe l’accesso a tutto il tuo Drive, che non richiede.

## Google Sheets e Slides

Se in **Connessioni**, accanto a Google Docs, compare **Consenti l’accesso a Sheets e Slides**, premilo e consenti l’accesso a entrambi. Google ti chiede di permettere alla tua Machine di vedere i tuoi file Sheets e Slides. Non può modificarli.

A quel punto, la tua Machine legge anche un file Google Sheets o Slides collegato nei messaggi di un’attività o incollato nella sua chat, solo mentre lavora a quell’attività:

- Da un foglio, legge prima la scheda o le celle collegate, poi le altre schede, fino a un massimo di 2.000 celle. Una formula viene mostrata come il suo valore. Le schede nascoste vengono lette solo se sono collegate o se lo chiedi.
- Dalle presentazioni, legge il testo e le note del relatore, nell’ordine. Non legge immagini e grafici.

### Modificare Sheets e Slides

Una volta che la tua Machine li ha letti, può anche modificare un file Sheets o Slides collegato a un’attività o incollato nella sua chat, come fa con un documento: prepara solo la modifica, **Rivedi le modifiche** la mostra e non scrive nulla finché non premi **Salva**.

Google le consente di modificare solo i file che hai scelto. La prima volta, l’attività mostra **Concedi l’accesso**. Premilo, scegli il file nella finestra di Google, poi torna indietro e premi **Salva**. Devi farlo una volta per ogni file.

- In un foglio: aggiunge nuovi valori alle celle di una scheda, nuove righe sotto l’ultima riga o una nuova scheda. Per ogni cella mostra il prima e il dopo. I valori vengono inseriti come testo; una formula viene inserita come formula solo se lo specifica l’attività.
- Nelle presentazioni: sostituisce il testo di una diapositiva, mostrando il prima e il dopo, oppure crea una nuova diapositiva con titolo e testo.
- Scrive solo nel file così come l’hai visto. Se nel frattempo qualcuno ha modificato quelle celle o le diapositive, non scrive nulla e te lo segnala nell’attività.

La formattazione, i grafici, le immagini e i file Excel o PowerPoint restano invariati.

Per un file di grandi dimensioni, indica nella chat la scheda, le celle o le diapositive a cui ti riferisci. Se un file è privato di un’altra persona, è stato eliminato o è un file Excel o PowerPoint, l’attività te lo segnala. Un link a Google Drive funziona allo stesso modo se rimanda a un file Google Docs, Sheets o Slides.

## Google Docs sul tuo computer

Sul tuo computer, la tua Machine può creare un nuovo documento Google in un account Gmail che vi ha già effettuato l’accesso e dispone dell’accesso a Drive. Non legge gli altri tuoi documenti Google né i relativi commenti. In **Documenti e file** compare come Google Docs per quell’account. Può anche modificare un documento creato lì per un’attività.

Legge anche un file Google Sheets o Slides collegato a un’attività o incollato nella sua chat, se l’account Google con cui hai effettuato l’accesso ha già accesso a Drive, Sheets o Slides. Non chiede mai a Google altri permessi e non li modifica. Se Google non consente l’accesso, attiva l’API di Google Sheets o Slides nel progetto Google associato a quell’account.

## Persone e progetti

Ogni documento conservato mostra anche a chi appartiene:

- Nella pagina della persona che ne è proprietaria o l’ha modificato per ultima e nella pagina della sua organizzazione. La tua Machine legge questi nomi direttamente dal file, mai dalle persone con cui è condiviso.
- Nella pagina di un progetto, se i messaggi del progetto contengono un link al documento Google o se il titolo del documento corrisponde al nome del progetto. I file Word vengono associati a un progetto solo in base al titolo.
- Nella preparazione di un’attività, se riguarda quelle persone o quel progetto.

La pagina di un record li elenca in **Documenti**, con la modifica più recente in cima. Ogni documento si apre in Google Docs o Word.

Un documento personale non compare mai in una pagina di lavoro né viene usato da un’attività di lavoro. Un documento di lavoro non compare mai in una pagina personale. I documenti non vengono inclusi nel Graph del tuo team.

## Lavoro o personale

La connessione segue l’etichetta Lavoro o Personale, come per la posta. I documenti di lavoro possono essere inclusi nel Graph del tuo team in base alle [regole di condivisione](sharing-rules.md). Quelli personali non lo sono mai.

## Rimuovere la connessione

Apri **Connessioni**, poi Microsoft OneDrive o Google Docs, **Dettagli** e **Disconnetti**. La connessione smette di leggere. I contenuti già importati restano. Su una Machine ospitata, **Disconnetti ↗** apre la pagina di configurazione, dove sono salvati i dati di accesso.
