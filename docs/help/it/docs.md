---
title: Microsoft OneDrive
area: connections
summary: Commenti, menzioni e modifiche rilevate nei tuoi file Word su OneDrive. I nuovi documenti e le modifiche aspettano il tuo OK.
covers: connector:docs
code: connectors/docs.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 2b9015c35aff0818
---
## Cosa legge

**Microsoft OneDrive** legge i tuoi file Word su OneDrive, su una Machine ospitata e sul tuo computer. Non è necessario collegare Outlook. Per Google Docs, vedi più avanti. Importa:

- Commenti e risposte sui tuoi file Word, oltre ai commenti che ti menzionano.
- Le modifiche rilevate nei tuoi file Word.

La prima sincronizzazione risale a 7 giorni fa. Ogni elemento rimanda alle persone e ai progetti nel tuo [Graph](graph.md). Un commento che richiede il tuo intervento diventa un’attività.

## File che altri condividono con te

Microsoft smetterà di elencare questi file a novembre 2026. Da allora, le condivisioni e le menzioni nei file di altre persone arriveranno alla tua Machine solo tramite le email inviate da Microsoft. Collega anche [Outlook](microsoft.md) e lascia attive queste email. Un’attività creata da una di queste email la apre, e il relativo pulsante apre il file. Le condivisioni o le menzioni senza un’email non vengono rilevate.

## Cosa può fare

Quando un’attività ha bisogno del testo di un documento, la tua Machine legge solo quel documento e solo mentre lavora sull’attività. Può leggere file Word, PDF e di testo.

Cerca anche file di qualsiasi tipo nel tuo OneDrive personale e ti fornisce il link. Non cerca nei siti SharePoint né nei file condivisi con te. Non può leggere il testo dei PDF scansionati.

Può preparare una risposta a un commento. Word non permette di pubblicare risposte dall’esterno, quindi dovrai copiare la bozza in Word.

Non accetta mai un suggerimento, risolve un commento, condivide un file o modifica un documento senza il tuo OK.

Per usarla solo per svolgere attività, disattiva **Leggere commenti e condivisioni** in **Dettagli**. Da quel momento, trova e legge solo i file necessari alle tue attività e ne crea di nuovi.

## Crea e modifica documenti

La tua Machine può scrivere un nuovo documento o modificare un documento di cui parla un’attività:

- Crea subito un nuovo documento quando l’attività o una skill lo richiede. Il documento è privato e si trova nel tuo OneDrive o Google Drive personale. Nell’attività compare **Apri il documento**. La condivisione del documento o l’invio del relativo link aspettano il tuo OK.
- Per un documento esistente, prepara la modifica senza applicarla. Premi **Rivedi le modifiche** per vedere ogni paragrafo prima e dopo, poi **Salva**. Se chiedi una modifica nella chat dell’attività, la applica subito.
- Scrive solo nel documento che hai visto. Se nel frattempo qualcuno lo ha modificato, non viene scritto nulla e l’attività te lo segnala. Chiedi una nuova bozza.
- In Talk, legge ad alta voce l’intera modifica e aspetta un sì esplicito.
- Se Microsoft o Google rifiuta di creare un documento, l’attività spiega il motivo e mostra **Rivedi e crea** per riprovare.

Può sostituire e aggiungere testo, paragrafi e titoli. In Google Docs può anche applicare la formattazione: grassetto, corsivo, sottolineato, link, titoli, elenchi puntati e numerati, interruzioni di pagina e spazio dopo i paragrafi. Un nuovo Google Doc include automaticamente questo spazio. **Rivedi le modifiche** mostra ogni modifica.

Quando scrive testo per la pagina di qualcun altro, per esempio una voce in un elenco o un articolo, prima legge le voci già presenti e ne riprende titoli, sezioni, lunghezza e tono. Non può creare tabelle; immagini, modifiche rilevate e campi restano invariati.

Il documento di un’attività Fleet di lavoro viene salvato nell’account dell’azienda, mai in un account personale. Sul tuo computer, anche un account Google collegato per Gmail con accesso a Drive può creare nuovi Google Docs. Se nessun account è adatto, l’attività ti dice cosa collegare per il lavoro: Microsoft OneDrive o Google Docs, se la tua Machine può usarlo.

Se il documento non è l’ultimo passaggio, per esempio se deve inviare una risposta con il link, l’attività resta aperta e prepara quel passaggio per il tuo OK.

La modifica è inclusa quando colleghi l’account. Se una connessione precedente permette solo di leggere, in **Connessioni** compare **Consenti le modifiche**. Premilo una volta e conferma.

## Cosa ti chiede

Microsoft ti chiede un solo OK per leggere e modificare i tuoi file, compresi quelli condivisi con te. Ogni modifica aspetta comunque il tuo OK nell’attività. L’accesso alla posta e al calendario non cambia.

Se in seguito revochi l’OK, in **Connessioni** Microsoft OneDrive mostra **In attesa del tuo OK per leggere i documenti**.

## Collega il servizio

Su una Machine ospitata o sul tuo computer associato al tuo account:

- Apri **Connessioni**, poi **Documenti e file**, e scegli **Microsoft OneDrive**.
- Premi **Accedi con Microsoft** e consenti di leggere e modificare i tuoi file.

Se Microsoft non consente la lettura, il servizio non viene aggiunto. Se premi **Consenti le modifiche** e Microsoft non le autorizza, te lo segnala.

## Google Docs

Su una Machine ospitata, apri **Connessioni**, poi **Documenti e file**, e scegli **Google Docs**. Google ti chiede di consentire alla tua Machine di vedere e modificare i documenti che le indichi e di crearne di nuovi. Non è necessario collegare Gmail e l’accesso a Gmail non cambia.

A quel punto, la tua Machine:

- Legge un Google Doc collegato nei messaggi di un’attività o incollato nella sua chat, solo mentre lavora su quell’attività.
- Prepara le modifiche al documento. Ognuna aspetta il tuo OK, come descritto sopra.
- Crea nuovi documenti privati nel tuo Google Drive.

Se nell’area di un’attività ci sono più connessioni a Google Docs, la tua Machine legge e modifica un file tramite una connessione che può aprirlo e che potrebbe modificarlo.

Non cerca nel tuo Drive. Vede commenti, condivisioni e suggerimenti solo nei documenti che ha creato. Per accedere ad altro dovrebbe poter usare l’intero Drive, ma non te lo chiede.

## Google Sheets e Slides

Se in **Connessioni**, sotto Google Docs, compare **Consenti l’accesso a Sheets e Slides**, premilo e autorizza entrambi. Google chiede di consentire alla tua Machine di vedere i tuoi file Sheets e Slides. Non può modificarli.

A quel punto, la tua Machine legge anche un file Google Sheets o Slides collegato nei messaggi di un’attività o incollato nella sua chat, solo mentre lavora su quell’attività:

- Da un foglio, legge prima la scheda o le celle collegate, poi le altre schede, fino a un massimo di 2.000 celle. Le formule vengono mostrate come valori. Le schede nascoste vengono lette solo se sono collegate o se lo chiedi.
- Dalle presentazioni, legge il testo e le note del relatore in ordine. Non legge immagini e grafici.

### Modifica di Sheets e Slides

Dopo che la tua Machine li ha letti, Google Docs potrebbe mostrare anche **Consenti modifiche a Sheets e Slides**. Premilo e autorizza entrambi. La tua Machine potrà modificare un file Sheets o Slides collegato a un’attività o incollato nella sua chat, proprio come modifica un documento: prepara la modifica, **Rivedi le modifiche** la mostra e non viene scritto nulla finché non premi **Salva**.

- In un foglio: nuovi valori per le celle di una scheda, righe aggiunte dopo l’ultima riga o una nuova scheda. Per ogni cella vengono mostrati il valore prima e quello dopo. I valori vengono inseriti come testo; una formula viene inserita come formula solo se l’attività lo specifica.
- Nelle presentazioni: testo sostituito in una diapositiva, con il prima e il dopo, oppure una nuova diapositiva con titolo e testo.
- Scrive solo nel file che hai visto. Se nel frattempo qualcuno ha modificato le celle o le diapositive, non viene scritto nulla e l’attività te lo segnala.

La formattazione, i grafici, le immagini e i file Excel o PowerPoint restano invariati.

Per un file di grandi dimensioni, indica nella chat la scheda, le celle o le diapositive a cui ti riferisci. Se il file è privato di un’altra persona, è stato eliminato o è un file Excel o PowerPoint, l’attività te lo segnala. Un link di Google Drive funziona allo stesso modo se rimanda a un file Google Docs, Sheets o Slides.

## Google Docs sul tuo computer

Sul tuo computer, la tua Machine può creare un nuovo Google Doc in un account Gmail già collegato e con accesso a Drive. Non legge gli altri tuoi Google Docs né i relativi commenti. In **Documenti e file** compare come Google Docs per quell’account. Può anche modificare un documento creato lì per un’attività.

Legge anche un file Google Sheets o Slides collegato a un’attività o incollato nella sua chat, se quell’account Google ha già accesso a Drive, Sheets o Slides. Non chiede mai a Google ulteriori autorizzazioni e non modifica questi file. Se Google rifiuta l’accesso, attiva l’API di Google Sheets o Slides nel progetto Google usato da quell’account.

## Lavoro o personale

Come per la posta, segue l’etichetta Lavoro o Personale della connessione. I documenti di lavoro possono comparire nel Graph del tuo team secondo le [regole di condivisione](sharing-rules.md). Quelli personali non compaiono mai.

## Rimuovi la connessione

Apri **Connessioni**, poi Microsoft OneDrive o Google Docs, **Dettagli** e **Disconnetti**. La tua Machine smetterà di leggere. I contenuti già importati restano. Su una Machine ospitata, **Disconnetti ↗** apre la pagina di configurazione, dove è salvato l’accesso.
