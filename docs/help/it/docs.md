---
title: Microsoft OneDrive
area: connections
summary: Commenti, menzioni e revisioni tracciate nei tuoi file Word in OneDrive. I nuovi documenti e le modifiche restano in attesa del tuo OK.
covers: connector:docs
code: connectors/docs.py, google_files.py, google_links.py, machine/app/docs.py, doc_writes.py, next_actions.py, onboarding.py
site: Sign in with Microsoft
translated: 0ecdab9852476639
---
## Cosa legge

**Microsoft OneDrive** legge i tuoi file Word in OneDrive, su una Machine ospitata e sul tuo computer. Non è necessario collegare Outlook. Per Google Docs, vedi sotto. Raccoglie:

- Commenti e risposte nei tuoi file Word, inclusi i commenti in cui ti menzionano.
- Revisioni tracciate nei tuoi file Word.

La prima sincronizzazione risale a 7 giorni fa. Ogni elemento rimanda alle persone e ai progetti nel tuo [Graph](graph.md). Un commento che richiede il tuo intervento diventa un’attività.

## File condivisi con te da altre persone

A partire da novembre 2026, Microsoft non mostrerà più questi file nell’elenco. Le condivisioni e le menzioni nei file di altre persone arriveranno alla tua Machine solo tramite le email inviate da Microsoft. Collega anche [Outlook](microsoft.md) e lascia attive quelle email. Un’attività generata da un’email apre il messaggio e il relativo pulsante apre il file. Le condivisioni o le menzioni senza un’email non vengono rilevate.

## Cosa può fare

Quando per un’attività serve il testo di un documento, la tua Machine legge quel documento solo mentre lavora all’attività. Può leggere file Word, PDF e di testo.

Cerca anche file di qualsiasi tipo nel tuo OneDrive personale e ti fornisce il link. Non cerca nei siti SharePoint né nei file condivisi con te. Non può leggere il testo di un PDF scansionato.

Può preparare una risposta a un commento. Word non permette di pubblicare risposte dall’esterno, quindi devi copiare la bozza in Word.

Non accetta mai un suggerimento, risolve un commento, condivide un file o modifica un documento senza il tuo OK.

Per usarla solo per svolgere attività, disattiva **Raccoglie segnali** in **Dettagli**. In questo modo, trova e legge solo i file necessari alle tue attività e ne crea di nuovi.

## Crea e modifica documenti

La tua Machine può creare un nuovo documento o modificare un documento a cui si riferisce un’attività:

- Crea subito un nuovo documento quando l’attività o una skill lo richiede. Il documento è privato e si trova nel tuo OneDrive o Google Drive personale. Nell’attività appare **Apri il documento**. Condividerlo o inviarne il link resta in attesa del tuo OK.
- Prepara le modifiche a un documento esistente, senza applicarle. Premi **Rivedi le modifiche** per vedere ogni paragrafo prima e dopo la modifica, poi premi **Salva**. Applica subito le modifiche che chiedi nella chat dell’attività.
- Scrive solo nel documento che hai visto. Se nel frattempo qualcuno lo ha modificato, non scrive nulla e te lo segnala nell’attività. Chiedi una nuova bozza.
- In Talk, legge ad alta voce tutte le modifiche e aspetta un sì esplicito.
- Se Microsoft o Google non consentono di creare un documento, l’attività spiega il motivo e mostra **Rivedi e crea** per riprovare.

Può sostituire e aggiungere testo, paragrafi e titoli. In Google Docs può anche applicare la formattazione: grassetto, corsivo, sottolineato, link, titoli, elenchi puntati e numerati, interruzioni di pagina e spaziatura dopo i paragrafi. Nei nuovi documenti Google Docs, la spaziatura viene aggiunta automaticamente. **Rivedi le modifiche** mostra ogni modifica.

Quando scrive su una pagina di un’altra persona, per esempio aggiungendo una voce a un elenco o a un articolo, prima legge le voci già presenti e ne riprende i titoli, le sezioni, la lunghezza e il tono. Non può creare tabelle. Immagini, revisioni tracciate e campi restano invariati.

Il documento di un’attività di lavoro viene salvato nell’account dell’azienda, mai in un account personale. Sul tuo computer, anche un account Google collegato per Gmail e con accesso a Drive può ricevere nuovi documenti Google Docs. Se nessun account è adatto, l’attività indica cosa collegare per il lavoro: Microsoft OneDrive oppure Google Docs, se la tua Machine può usarlo.

Se il documento non è l’ultimo passaggio, per esempio se devi inviare una risposta con il link, l’attività resta aperta e prepara quel passaggio per il tuo OK.

La possibilità di modificare i documenti viene attivata quando li colleghi. Se una connessione precedente consente solo la lettura, in **Connessioni** appare **Consenti le modifiche**. Premi il pulsante una volta e accetta.

## Cosa richiede

Microsoft ti chiede un solo OK: leggere e modificare i tuoi file, inclusi quelli condivisi con te. Ogni modifica resta comunque in attesa del tuo OK nell’attività. L’accesso alla posta e al calendario non cambia.

Se in seguito revochi quell’OK, in **Connessioni** Microsoft OneDrive mostra **In attesa del tuo OK per leggere i documenti**.

## Collegalo

Su una Machine ospitata o sul tuo computer, associato al tuo account:

- Apri **Connessioni**, poi **Documenti e file**, e scegli **Microsoft OneDrive**.
- Premi **Sign in with Microsoft** e consenti la lettura e la modifica dei tuoi file.

Se Microsoft non consente la lettura, la connessione non viene aggiunta. Se premi **Consenti le modifiche** e Microsoft non le consente, te lo comunica.

## Google Docs

Su una Machine ospitata, apri **Connessioni**, poi **Documenti e file**, e scegli **Google Docs**. Google ti chiede di consentire alla tua Machine di vedere e modificare i documenti che le indichi e di crearne di nuovi. Non è necessario collegare Gmail e l’accesso a Gmail non cambia.

La tua Machine quindi:

- Legge un documento Google Docs collegato nei messaggi di un’attività o incollato nella relativa chat, solo mentre lavora all’attività.
- Prepara le modifiche a quel documento. Ognuna resta in attesa del tuo OK, come spiegato sopra.
- Crea nuovi documenti privati nel tuo Google Drive.

Se nell’area di un’attività sono presenti più connessioni a Google Docs, legge e modifica un file tramite una connessione che può aprirlo e modificarlo.

Non cerca nel tuo Drive. Vede commenti, condivisioni e suggerimenti solo nei documenti che ha creato. Per accedere a più contenuti dovrebbe poter consultare l’intero Drive, ma non lo chiede.

## Google Sheets e Slides

Se in **Connessioni**, accanto a Google Docs, appare **Consenti l’accesso a Sheets e Slides**, premilo e consenti l’accesso a entrambi. Google chiede di consentire alla tua Machine di vedere i tuoi file Sheets e Slides. Non può modificarli.

La tua Machine legge anche un file Google Sheets o Slides collegato nei messaggi di un’attività o incollato nella relativa chat, ma solo mentre lavora all’attività:

- In un foglio, legge prima la scheda o le celle collegate, poi le altre schede, fino a un massimo di 2.000 celle. Una formula viene mostrata come il suo valore. Le schede nascoste vengono lette solo se sono collegate o se viene chiesto di leggerle.
- Nelle presentazioni, legge il testo e le note del relatore, in ordine. Non legge immagini e grafici.

### Modifica Sheets e Slides

Dopo aver consentito alla tua Machine di leggere questi file, Google Docs potrebbe mostrare anche **Consenti modifiche a Sheets e Slides**. Premilo e consenti le modifiche a entrambi. La tua Machine potrà modificare un file Sheets o Slides collegato a un’attività o incollato nella relativa chat, come fa con un documento: prepara le modifiche, **Rivedi le modifiche** le mostra e non scrive nulla finché non premi **Salva**.

- In un foglio: nuovi valori nelle celle di una scheda, righe aggiunte sotto l’ultima riga o una nuova scheda. Per ogni cella mostra il valore precedente e quello successivo. I valori vengono inseriti come testo. Una formula viene inserita come formula solo se l’attività lo specifica.
- Nelle presentazioni: testo sostituito in una diapositiva, con il prima e il dopo, oppure una nuova diapositiva con titolo e testo.
- Scrive solo nel file che hai visto. Se nel frattempo qualcuno ha modificato le celle o le diapositive, non scrive nulla e te lo segnala nell’attività.

La formattazione, i grafici, le immagini e i file Excel o PowerPoint restano invariati.

Per un file di grandi dimensioni, indica nella chat la scheda, le celle o le diapositive a cui ti riferisci. Se il file è privato di un’altra persona, è stato eliminato o è un file Excel o PowerPoint, l’attività te lo segnala. Un link di Google Drive funziona allo stesso modo se rimanda a un file Google Docs, Sheets o Slides.

## Google Docs sul tuo computer

Sul tuo computer, la tua Machine può creare un nuovo documento Google Docs in un account Gmail già collegato e con accesso a Drive. Non legge gli altri tuoi documenti Google Docs né i relativi commenti. In **Documenti e file**, la connessione appare come Google Docs, associata a quell’account. Può anche modificare un documento creato lì per un’attività.

Legge anche un file Google Sheets o Slides collegato a un’attività o incollato nella relativa chat, se quell’account Google ha già accesso a Drive, Sheets o Slides. Non chiede mai a Google altri permessi e non modifica questi file. Se Google rifiuta l’accesso, attiva l’API Google Sheets o Slides nel progetto Google associato a quell’account.

## Lavoro o personale

Come per la posta, la tua Machine segue l’etichetta Lavoro o Personale della connessione. I documenti di lavoro possono raggiungere il Graph del tuo team in base alle tue [regole di condivisione](sharing-rules.md). Quelli personali non lo raggiungono mai.

## Rimuovi la connessione

Apri **Connessioni**, poi Microsoft OneDrive o Google Docs, **Dettagli** e **Disconnetti**. La tua Machine smette di leggere i file. I contenuti già raccolti restano. Su una Machine ospitata, **Disconnetti ↗** apre la pagina di configurazione, dove è salvato l’accesso.
