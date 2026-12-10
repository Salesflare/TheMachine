---
title: Il Graph
area: graph
summary: Le persone, le organizzazioni e i progetti nei tuoi messaggi, sempre aggiornati automaticamente.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: 07715408eb296907
---
La tua Machine crea una mappa delle persone con cui sei in contatto e di quello che succede, partendo dai tuoi messaggi, dalle riunioni e dalle decisioni. Non devi configurare nulla e tutto resta sulla tua Machine.

- [Persone](people.md): tutte le persone con cui sei in contatto, con un riepilogo e una cronologia per ciascuna.
- [Organizzazioni](organizations.md): le aziende in cui lavorano, con le relative persone e i progetti.
- [Progetti](projects.md): quello che succede, in bacheche con varie fasi, come le trattative in un CRM.

Le modifiche che apporti compaiono subito. Le nuove persone, i nuovi messaggi nelle loro cronologie e i dettagli recuperati compaiono entro 30 minuti.

## Torna a dove eri

Sul computer, una pagina aperta da un’altra sezione, per esempio da un nome in una conversazione della Posta in arrivo, mostra **‹ Posta in arrivo** (o **‹ Attività**, **‹ Calendario**) in alto a sinistra. Ti riporta esattamente al punto in cui eri: allo stesso filtro, con la conversazione ancora aperta e l’elenco nella posizione in cui l’avevi lasciato. Anche il pulsante Indietro del browser e quello del mouse fanno lo stesso.

Una pagina aperta dal Graph mostra invece il percorso del Graph. Sul telefono, usa **‹ Persone** oppure il pulsante Indietro del telefono.

## Aggiornato oggi

Una riga discreta in cima a ogni elenco indica cosa ha aggiornato oggi la tua Machine, per esempio **Oggi sono state aggiornate 4 persone**. Tocca la riga per vedere chi e cosa è cambiato. Apri una pagina toccando un nome: **Modifiche recenti** è già aperto. Un puntino indica ogni riga e riquadro della bacheca modificato oggi. Vengono conteggiate solo le modifiche apportate dalla tua Machine, da mezzanotte.

## Filtra e ordina

**Filtra**, accanto alle schede, restringe l’elenco. Ogni elenco ha i propri filtri. Persone: grado di vicinanza, ultimo contatto, organizzazione, proprietario, tag e **Ha un progetto aperto**. Organizzazioni: settore, specializzazione, dimensione, paese, ultimo contatto, proprietario, tag e **Ha un progetto aperto**. Progetti: proprietario, bacheca, fase, tag, organizzazione, valore, data di chiusura prevista e **Senza risposta da oltre 10 giorni**.

I filtri selezionati compaiono sopra l’elenco, con **Cancella**. Nei Progetti, elenco e bacheca condividono lo stesso filtro. Sul telefono, i filtri si aprono in un pannello.

Il menu di ordinamento permette di ordinare l’elenco. Persone e Organizzazioni si possono ordinare per grado di vicinanza, contatto più recente o meno recente e nome. Le Organizzazioni si possono ordinare anche per dimensione. I Progetti si possono ordinare per ultima attività, nome, fase, **Valore** e **Data di chiusura**. **Scarica CSV**, sotto il menu di ordinamento, salva la scheda aperta come foglio di calcolo.

## Campi e tag

Nella sezione Campi di una persona, organizzazione o progetto, fai clic su un valore per modificarlo: **Salva** o Invio conferma la modifica, **Annulla** o Esc la annulla, **Rimuovi** cancella il valore.

**Gestisci campi** (**Aggiungi un campo** se non ce ne sono) aggiunge o rimuove campi per tutti i record di quel tipo. **Nuovo campo** ne aggiunge uno: testo, numero, data o una scelta da un elenco.

**+ Tag** aggiunge un tag, per esempio VIP o partner; **×** lo rimuove. I tag compaiono negli elenchi (sul telefono, i tag di una persona compaiono nella sua pagina) e puoi trovarli con **Filtra**.

## Compleanno

Il compleanno di una persona compare sotto Contatti, insieme alla fonte: i suoi contatti Google, un compleanno in Google Calendar (la routine Compleanni lo salva per i contatti con cui sei più in confidenza), un’importazione da Facebook, le tue note oppure tu. **Modifica** permette di inserirlo o correggerlo: mese e giorno e, se lo sai, anche l’anno. In tal caso compare anche l’età.

Il compleanno che inserisci tu ha la precedenza su tutte le fonti e resta salvato. **Rimuovi** lo cancella. Non viene ripristinato da un contatto o da un’importazione.

Se il compleanno non è indicato, puoi aggiungerlo con **Aggiungi compleanno** sotto Campi. La routine Compleanni legge lo stesso compleanno mostrato nella pagina. Il compleanno è un dato personale: non viene mai condiviso con il tuo team, neanche nei record condivisi.

## Importa un foglio di calcolo

**Importa CSV…**, sotto il menu di ordinamento in Persone, Organizzazioni o Progetti, aggiunge un foglio di calcolo salvato in formato CSV.

1. Controlla le colonne. La tua Machine prova a capire a cosa corrisponde ciascuna colonna in base alle intestazioni e ai contenuti. Puoi modificare qualsiasi associazione. Quando il tuo modello è disponibile, controlla anche le colonne e indica brevemente i casi in cui non è sicuro. Vede solo le intestazioni, alcuni valori per colonna e le celle che le regole non sono riuscite a leggere.
2. Controlla le correzioni. **Rivedi** le mostra affiancate, prima e dopo: spazi in eccesso, nomi in maiuscolo, numeri di telefono nel formato internazionale, errori negli indirizzi email (gmial.com), siti web indicati con il dominio, date e valori in qualsiasi formato ("€12k" diventa 12000), più tag nella stessa cella, una fase scritta in modo diverso e la stessa riga ripetuta. Deseleziona un tipo di correzione o una riga per lasciarla invariata.
3. Controlla l’anteprima. Ogni riga è nuova, corrisponde a un elemento già presente nel Graph oppure viene ignorata. In ogni caso, viene indicato il motivo. Una persona corrisponde in base all’email (altrimenti al nome e all’organizzazione), un’organizzazione al sito web o al nome, un progetto al nome.
4. **Importa** aggiunge i nuovi elementi e completa quelli corrispondenti. Le celle vuote non apportano modifiche.

Subito dopo l’importazione, puoi usare **Annulla** oppure **Annulla l’ultima importazione**, sotto il menu di ordinamento, per annullarla, purché quei record non siano stati modificati nel frattempo. Se l’annullamento sovrascriverebbe una correzione successiva, ti viene spiegato il motivo. Il file resta sulla tua Machine.

## Proprietario

In una Fleet di lavoro, ogni persona, organizzazione e progetto ha un proprietario. Lo trovi sotto Con te nella pagina dell’elemento. Sei tu, a meno che tu non scelga qualcuno della tua Fleet di lavoro. **Proprietario** in Filtra mostra solo gli elementi che possiedi. Ogni modifica compare nella cronologia.

## Team

**Team**, accanto a Miei, mostra ciò che i tuoi colleghi condividono, con le stesse schede e lo stesso menu di ordinamento. **Filtra** restringe i risultati in base a chi li ha condivisi, a un’organizzazione (Persone) o allo stato (Progetti). Gli elementi che aggiungi qui restano tuoi.

Il lavoro con i clienti viene condiviso con le Machine dei tuoi colleghi, insieme al proprietario, ai campi e ai tag. Anche gli elementi condivisi dai colleghi compaiono nella tua Machine. Ogni conversazione mostra **Team** o **Solo tu**. Consulta [Graph del team](team-graph.md).
