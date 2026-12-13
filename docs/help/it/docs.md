---
title: Microsoft OneDrive
area: connections
summary: Commenti, menzioni e revisioni con rilevamento delle modifiche nei tuoi file Word su OneDrive. I nuovi documenti e le modifiche aspettano il tuo OK.
covers: connector:docs
code: connectors/docs.py, doc_pages.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 21ac52a617660d7b
---
## Cosa legge

**Microsoft OneDrive** legge i tuoi file Word su OneDrive, su una Machine ospitata e sul tuo computer. Non è necessario collegare Outlook. Per Google Docs, vedi sotto. Importa:

- Commenti e risposte sui tuoi file Word, compresi i commenti in cui ti menzionano.
- Le revisioni con rilevamento delle modifiche nei tuoi file Word.
- Il testo dei file Word nel tuo OneDrive personale, che conserva come informazioni utili (vedi sotto).

La prima sincronizzazione risale a 7 giorni prima. Ogni elemento rimanda alle persone e ai progetti nel tuo [Graph](graph.md). Un commento che richiede il tuo intervento diventa un’attività.

## Cosa conserva

La tua Machine conserva il testo dei tuoi documenti, così sa cosa contengono quando lavora a un’attività. Non devi attivare nulla.

- Da Microsoft OneDrive: i file Word nel tuo OneDrive personale.
- Da Google Docs: i documenti che hai scelto per la tua Machine e quelli che ha creato. Non vede il resto del tuo Drive.

Li mantiene aggiornati: una modifica viene importata quando il documento è rimasto inattivo per circa 15 minuti. Dopo la prima sincronizzazione, importa anche i documenti più vecchi, alcuni alla volta.

Puoi trovarli con Ricerca. Il lavoro di un’attività usa solo i documenti della sua area, Work o Personal. Un documento non diventa mai un’attività da solo.

Quando un documento viene eliminato, spostato nel cestino, non è più condiviso con te o viene spostato fuori dal tuo OneDrive, la tua Machine ne rimuove il testo e i commenti.

Non conserva i file Word condivisi da altre persone, i documenti nei Drive condivisi, i file Sheets, Slides e PDF. La tua Machine li legge solo quando servono per un’attività.

## File condivisi da altre persone

Da novembre 2026 Microsoft non elencherà più questi file. Da allora, le condivisioni e le menzioni nei file di altre persone raggiungeranno la tua Machine solo tramite le email inviate da Microsoft. Collega anche [Outlook](microsoft.md) e non disattivare queste email. L’attività che ne deriva apre l’email e il relativo pulsante apre il file. Le condivisioni e le menzioni senza un’email non vengono rilevate.

## Cosa può fare

Quando per un’attività serve il testo di un documento, la tua Machine legge quel documento solo mentre lavora all’attività. Può leggere file Word, PDF e di testo.

Cerca anche file di qualsiasi tipo nel tuo OneDrive personale e ti fornisce il link. Non cerca nei siti SharePoint né nei file condivisi con te. Non può leggere il testo di un PDF scansionato.

Può preparare una risposta a un commento. Word non permette di pubblicare risposte da un servizio esterno, quindi copia la bozza in Word.

Non accetta mai un suggerimento, risolve un commento, condivide un file o modifica un documento senza il tuo OK.

Per usarla solo per svolgere attività, disattiva **Leggere commenti e condivisioni** in **Dettagli**. A quel punto trova e legge solo i file necessari per le tue attività e ne crea di nuovi.

## Crea e modifica documenti

La tua Machine può creare un nuovo documento o modificare un documento a cui si riferisce un’attività:

- Crea subito un nuovo documento quando l’attività o una skill lo richiede. È privato e si trova nel tuo OneDrive o Google Drive personale. Nell’attività appare **Apri il documento**. La condivisione o l’invio del link aspetta il tuo OK.
- Prepara le modifiche a un documento esistente. Premi **Rivedi le modifiche** per vedere ogni paragrafo prima e dopo, poi premi **Salva**. Se chiedi una modifica nella chat dell’attività, la applica subito.
- Scrive solo nel documento che hai visto. Se nel frattempo qualcuno lo ha modificato, non viene scritto nulla e l’attività te lo segnala. Chiedi di preparare una nuova bozza.
- In Talk legge ad alta voce tutte le modifiche e aspetta un sì esplicito.
- Se Microsoft o Google non permette di creare un nuovo documento, l’attività spiega il motivo e mostra **Rivedi e crea** per riprovare.

Può sostituire e aggiungere testo, paragrafi e titoli. In Google Docs può anche applicare la formattazione: grassetto, corsivo, sottolineato, link, titoli, elenchi puntati e numerati, interruzioni di pagina e spazio dopo i paragrafi. Un nuovo documento Google Docs include automaticamente lo spazio dopo i paragrafi. **Rivedi le modifiche** mostra ogni modifica.

Quando scrive su una pagina di un’altra persona, ad esempio una voce in un elenco o un articolo, prima legge le voci già presenti e ne riprende i titoli, le sezioni, la lunghezza e il tono. Non può creare tabelle. Le immagini, le revisioni con rilevamento delle modifiche e i campi restano invariati.

Il documento di un’attività Work viene salvato nell’account dell’azienda, mai in un account personale. Sul tuo computer, anche un account Google collegato a Gmail con accesso a Drive può creare nuovi documenti Google. Se non c’è un account adatto, l’attività ti dice cosa collegare per Work: Microsoft OneDrive o Google Docs, se la tua Machine può usarlo.

Se il documento non è l’ultimo passaggio, ad esempio perché devi inviare una risposta con il link, l’attività resta aperta e prepara quel passaggio in attesa del tuo OK.

La modifica è inclusa quando colleghi l’account. Se una connessione precedente permette solo di leggere, in **Connessioni** appare **Consenti le modifiche**. Premilo una volta e conferma.

## Quale autorizzazione richiede

Microsoft ti chiede un solo OK per leggere e modificare i tuoi file, compresi quelli condivisi con te. Ogni modifica aspetta comunque il tuo OK nell’attività. L’accesso alla posta e al calendario non cambia.

Se in seguito revochi l’autorizzazione, in **Connessioni** Microsoft OneDrive mostra **In attesa del tuo OK per leggere i documenti**.

## Collega Microsoft OneDrive

Su una Machine ospitata o sul tuo computer, associato al tuo account:

- Apri **Connessioni**, poi **Documenti e file**, e scegli **Microsoft OneDrive**.
- Premi **Accedi con Microsoft** e consenti la lettura e la modifica dei tuoi file.

Se Microsoft non consente la lettura, la connessione non viene aggiunta. Se premi **Consenti le modifiche** e Microsoft non le autorizza, te lo segnala.

## Google Docs

Su una Machine ospitata, apri **Connessioni**, poi **Documenti e file**, e scegli **Google Docs**. Google ti chiede di consentire alla tua Machine di vedere e modificare i documenti che le indichi e di crearne di nuovi. Non è necessario collegare Gmail e l’accesso a Gmail non cambia.

A quel punto, la tua Machine:

- Legge un documento Google Docs collegato ai messaggi di un’attività o incollato nella sua chat, solo mentre lavora a quell’attività.
- Prepara le modifiche al documento. Ognuna aspetta il tuo OK, come descritto sopra.
- Crea nuovi documenti privati nel tuo Google Drive.

Se nell’area di un’attività ci sono più connessioni a Google Docs, legge e modifica un file tramite una connessione che può aprirlo e modificarlo.

Conserva il testo dei documenti che hai scelto e di quelli che ha creato, come descritto sopra. Non cerca nel resto del tuo Drive. Vede commenti, condivisioni e suggerimenti solo nei documenti che ha creato. Per accedere agli altri documenti dovrebbe poter consultare tutto il tuo Drive, ma non te lo chiede.

## Google Sheets e Slides

Se in **Connessioni**, accanto a Google Docs, appare **Consenti l’accesso a Sheets e Slides**, premilo e consenti l’accesso a entrambi. Google chiede di consentire alla tua Machine di vedere i tuoi file Sheets e Slides. Non può modificarli.

A quel punto, la tua Machine legge anche un file Google Sheets o Slides collegato ai messaggi di un’attività o incollato nella sua chat, solo mentre lavora a quell’attività:

- Da un foglio, legge prima la scheda o le celle collegate, poi le altre schede, fino a un massimo di 2.000 celle. Una formula viene mostrata come valore. Le schede nascoste vengono lette solo se sono collegate o se lo chiedi.
- Dalle presentazioni, legge il testo e le note del relatore, nell’ordine. Non legge immagini e grafici.

### Modifica Sheets e Slides

Dopo averli letti, la tua Machine può anche modificare un file Sheets o Slides collegato a un’attività o incollato nella sua chat, proprio come modifica un documento: prepara la modifica, **Rivedi le modifiche** la mostra e non scrive nulla finché non premi **Salva**.

Google le consente di modificare solo i file che selezioni. La prima volta, nell’attività appare **Concedi l’accesso**. Premilo, seleziona il file nella finestra di Google, poi torna all’attività e premi **Salva**. Devi farlo una volta per ogni file.

- In un foglio: nuovi valori per le celle di una scheda, righe aggiunte sotto l’ultima riga oppure una nuova scheda. Per ogni cella mostra il prima e il dopo. I valori vengono inseriti come testo; una formula viene inserita come tale solo se l’attività lo specifica.
- Nelle presentazioni: testo sostituito in una diapositiva, con il prima e il dopo, oppure una nuova diapositiva con titolo e testo.
- Scrive solo nel file che hai visto. Se nel frattempo qualcuno ha modificato quelle celle o le diapositive, non viene scritto nulla e l’attività te lo segnala.

La formattazione, i grafici, le immagini e i file Excel o PowerPoint restano invariati.

Per un file di grandi dimensioni, specifica nella chat la scheda, le celle o le diapositive a cui ti riferisci. Se il file è privato di un’altra persona, è stato eliminato o è un file Excel o PowerPoint, l’attività te lo segnala. Un link di Google Drive funziona allo stesso modo se rimanda a un file Google Docs, Sheets o Slides.

## Google Docs sul tuo computer

Sul tuo computer, la tua Machine può creare un nuovo documento Google Docs in un account Gmail già collegato e con accesso a Drive. Non legge gli altri tuoi documenti Google Docs né i relativi commenti. In **Documenti e file** appare come Google Docs per quell’account. Può anche modificare un documento creato lì per un’attività.

Legge anche un file Google Sheets o Slides collegato a un’attività o incollato nella sua chat, se quell’account Google ha già accesso a Drive, Sheets o Slides. Non chiede mai altro accesso a Google e non modifica questi file. Se Google nega l’accesso, attiva l’API di Google Sheets o Slides nel progetto Google associato a quell’account.

## Work o Personal

Segue l’etichetta Work o Personal della connessione, come per la posta. I documenti Work possono essere visibili al Graph del tuo team in base alle [regole di condivisione](sharing-rules.md). Quelli Personal non lo sono mai.

## Disconnetti

Apri **Connessioni**, poi Microsoft OneDrive o Google Docs, **Dettagli** e **Disconnetti**. La tua Machine smette di leggere. I contenuti già importati restano. Su una Machine ospitata, **Disconnetti ↗** apre la pagina di configurazione, dove è salvato l’accesso.
