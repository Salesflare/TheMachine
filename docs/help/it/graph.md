---
title: Il Graph
area: graph
summary: Le persone, le organizzazioni e i progetti nei tuoi messaggi, sempre aggiornati automaticamente.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: 80625f5749ca55d8
---
La tua Machine crea una mappa delle persone con cui hai a che fare e di quello che succede, partendo dai tuoi messaggi, dalle riunioni e dalle decisioni. Non devi configurare nulla e tutto resta sulla tua Machine.

- [Persone](people.md): tutte le persone con cui sei in contatto, con un riepilogo e una cronologia per ciascuna.
- [Organizzazioni](organizations.md): le aziende per cui lavorano, con le relative persone e i progetti.
- [Progetti](projects.md): quello che succede, organizzato in bacheche con varie fasi, come le trattative in un CRM.

Le modifiche che fai tu compaiono subito. Le nuove persone, i nuovi messaggi nelle loro cronologie e i dettagli cercati compaiono entro 30 minuti.

## Torna al punto in cui eri

La pagina di una persona ha un unico link per tornare indietro, sia su computer che su telefono: **‹ Posta in arrivo** se l’hai aperta da una conversazione nella Posta in arrivo, oppure **‹ Persone** per tornare all’elenco delle persone.

**‹ Posta in arrivo** ti riporta allo stesso filtro, alla conversazione aperta e allo stesso punto dell’elenco. Anche il pulsante Indietro del browser fa lo stesso. Un’organizzazione, un progetto o una promessa ti riporta alla scheda da cui l’hai aperta, per esempio **‹ Attività** o **‹ Calendario**, oppure all’elenco.

## Cerca

Il campo di ricerca in Persone, Organizzazioni o Progetti cerca in tutto il tuo Graph. Prima vengono mostrati i risultati della pagina, poi gli altri sotto **Altrove nel tuo Graph**.

## Aggiornato oggi

In cima a ogni elenco, una riga discreta indica cosa ha aggiornato oggi la tua Machine, per esempio **Oggi sono state aggiornate 4 persone**. Toccala per vedere chi e cosa è cambiato; apri un nome per andare alla sua pagina con **Modifiche recenti** aperto. Un puntino indica ogni riga e riquadro della bacheca modificato oggi. Il conteggio include solo le modifiche fatte dalla tua Machine, a partire da mezzanotte.

## Filtra e ordina

**Filtra**, accanto alle schede, restringe l’elenco. Ogni elenco ha i suoi filtri. Persone: vicinanza, ultimo contatto, organizzazione, proprietario, tag e **Ha un progetto aperto**. Organizzazioni: settore, specializzazione, dimensioni, paese, ultimo contatto, proprietario, tag e **Ha un progetto aperto**. Progetti: proprietario, bacheca, fase, tag, organizzazione, valore, data di chiusura prevista e **Senza risposta da oltre 10 giorni**.

I filtri selezionati compaiono sopra l’elenco, insieme a **Cancella**. In Progetti, l’elenco e la bacheca condividono lo stesso filtro. Sul telefono, i filtri si aprono in un pannello.

Il menu di ordinamento cambia l’ordine dell’elenco. Persone e Organizzazioni si possono ordinare per vicinanza, contatto più recente o meno recente e nome. Le Organizzazioni si possono ordinare anche per dimensioni. I Progetti si possono ordinare per ultima attività, nome, fase, **Valore** e **Data di chiusura**. **Scarica CSV**, sotto il menu di ordinamento, salva la scheda aperta come foglio di calcolo.

## Campi e tag

Nella sezione Campi di una persona, organizzazione o progetto, fai clic su un valore per modificarlo: **Salva** o Invio lo conserva, **Annulla** o Esc annulla la modifica, **Rimuovi** lo svuota.

**Gestisci campi** (**Aggiungi un campo** se non ce ne sono) aggiunge o rimuove campi per tutti i record di quel tipo. **Nuovo campo** ne aggiunge uno: testo, numero, data o una scelta da un elenco.

**+ Tag** aggiunge un tag, per esempio VIP o partner; **×** lo rimuove. I tag compaiono negli elenchi (sul telefono, quelli di una persona sono visibili nella sua pagina) e **Filtra** li trova.

## Compleanno

Il compleanno di una persona compare in Contatti, insieme alla fonte: il suo contatto Google, un compleanno in Google Calendar (la routine dei compleanni lo salva per i contatti più vicini), un’importazione da Facebook, le tue note oppure tu. **Modifica** permette di inserirlo o correggerlo: mese e giorno, e anche l’anno se lo conosci (in quel caso compare anche l’età).

La data inserita da te ha la precedenza su tutte le altre fonti e rimane salvata. **Rimuovi** la elimina; un contatto o un’importazione non la aggiungono di nuovo.

Se non è presente, **Aggiungi compleanno** nella sezione Campi permette di inserirla. La routine dei compleanni legge la stessa data mostrata nella pagina. Il compleanno è un dato personale: non viene mai condiviso con il tuo team, nemmeno nei record condivisi.

## Importa un foglio di calcolo

**Importa CSV…**, sotto il menu di ordinamento in Persone, Organizzazioni o Progetti, aggiunge un foglio di calcolo salvato in formato CSV.

1. Controlla le colonne. La tua Machine prova a capire a cosa corrisponde ciascuna colonna, in base alle intestazioni e ai contenuti; puoi modificare ogni scelta. Quando il tuo modello può essere eseguito, controlla anche le colonne e indica brevemente i casi di incertezza. Può vedere solo le intestazioni, alcuni valori per colonna e le celle che le regole non sono riuscite a leggere.
2. Controlla le correzioni. **Rivedi** le mostra prima e dopo: spazi in eccesso, nomi in maiuscolo, numeri di telefono in formato internazionale, errori di battitura negli indirizzi email (gmial.com), siti web convertiti nel loro dominio, date e valori in qualsiasi formato ("€12k" diventa 12000), più tag nella stessa cella, una fase scritta in modo diverso e righe duplicate. Deseleziona un tipo di correzione o una riga per lasciarla invariata.
3. Controlla l’anteprima. Per ogni riga, viene indicato se è nuova, se corrisponde a un record già presente nel tuo Graph o se viene ignorata, con il motivo. Una persona corrisponde in base all’indirizzo email (altrimenti al nome e all’organizzazione), un’organizzazione in base al sito web o al nome, un progetto in base al nome.
4. **Importa** aggiunge i nuovi record e aggiorna quelli corrispondenti. Le celle vuote non modificano nulla.

Puoi selezionare **Annulla** subito dopo l’importazione oppure **Annulla l’ultima importazione** sotto il menu di ordinamento per annullare l’ultima importazione, se i record non sono cambiati nel frattempo. Se l’annullamento sovrascrivesse una correzione successiva, la Machine indica il motivo. Il file resta sulla tua Machine.

## Proprietario

In una Fleet di lavoro, ogni persona, organizzazione e progetto ha un proprietario: **Proprietario**, nella sezione Insieme a te della relativa pagina. Sei tu, a meno che tu non scelga una persona della tua Fleet di lavoro. **Proprietario** in Filtra mostra solo i tuoi record. Ogni modifica compare nella relativa cronologia.

## Team

**Team**, accanto a Personali, mostra ciò che i tuoi colleghi condividono, con le stesse schede e lo stesso menu di ordinamento. **Filtra** permette di restringere i risultati in base a chi li ha condivisi, a un’organizzazione (Persone) o allo stato (Progetti). Ciò che aggiungi qui è tuo.

Il lavoro con i clienti viene condiviso con le Machine dei tuoi colleghi, insieme al proprietario, ai campi e ai tag. Le loro informazioni compaiono anche nella tua Machine. Ogni conversazione mostra **Team** o **Solo tu**. Scopri di più in [Graph del team](team-graph.md).

Nella **Cronologia** di un record, **Team** aggiunge i messaggi condivisi ai tuoi. Quando più Machine hanno lo stesso messaggio, la cronologia e i relativi filtri lo contano una sola volta. Passa il cursore o tocca l’elenco abbreviato **via** per vedere chi l’ha condiviso.
