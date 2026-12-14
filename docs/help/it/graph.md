---
title: Graph
area: graph
summary: Le persone, le organizzazioni e i progetti nei tuoi messaggi, sempre aggiornati automaticamente.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: 00ee684c14d5ed2f
---
La tua Machine crea una mappa delle persone con cui hai a che fare e di quello che succede, a partire dai tuoi messaggi, dalle riunioni e dalle decisioni. Non devi configurare nulla e tutto resta sulla tua Machine.

- [Persone](people.md): tutte le persone con cui sei in contatto, con un riepilogo e una cronologia per ciascuna.
- [Organizzazioni](organizations.md): le aziende per cui lavorano, con le relative persone e i progetti.
- [Progetti](projects.md): quello che succede, organizzato in bacheche con fasi, come le trattative in un CRM.

Le modifiche che fai tu vengono mostrate subito. Le nuove persone, i nuovi messaggi nelle loro cronologie e i dettagli cercati vengono mostrati entro 30 minuti.

## Torna al punto in cui eri

La pagina di una persona ha un link per tornare indietro, sia su computer che su telefono: **‹ Posta in arrivo** se l’hai aperta da una conversazione nella Posta in arrivo, oppure **‹ Persone** per tornare all’elenco delle persone.

**‹ Posta in arrivo** ti riporta allo stesso filtro, alla conversazione aperta e allo stesso punto dell’elenco. Anche il pulsante Indietro del browser fa la stessa cosa. Gli altri record di Graph possono rimandarti alla scheda da cui li hai aperti, per esempio **‹ Attività** o **‹ Calendario**.

## Aggiornamenti di oggi

In cima a ogni elenco, una riga discreta indica cosa ha aggiornato oggi la tua Machine, per esempio **Oggi, 4 persone aggiornate**. Tocca la riga per vedere chi e cosa è cambiato. Toccando un nome si apre la sua pagina con **Modifiche recenti** già aperto. Un piccolo punto contrassegna ogni riga e riquadro della bacheca modificato oggi. Vengono conteggiate solo le modifiche apportate dalla tua Machine, a partire da mezzanotte.

## Filtra e ordina

**Filtra**, accanto alle schede, restringe l’elenco. Ogni elenco ha filtri specifici. Persone: grado di vicinanza, ultimo contatto, organizzazione, proprietario, tag e **Ha un progetto aperto**. Organizzazioni: settore, specializzazione, dimensioni, paese, ultimo contatto, proprietario, tag e **Ha un progetto aperto**. Progetti: proprietario, bacheca, fase, tag, organizzazione, valore, data di chiusura prevista e **Senza risposta da oltre 10 giorni**.

I filtri selezionati vengono mostrati sopra l’elenco, insieme a **Cancella**. In Progetti, elenco e bacheca condividono lo stesso filtro. Sul telefono, i filtri si aprono in un pannello.

Il menu di ordinamento permette di ordinare l’elenco. Persone e Organizzazioni si possono ordinare per grado di vicinanza, contatto più recente o meno recente e nome. Organizzazioni anche per dimensioni. Progetti si possono ordinare per ultima attività, nome, fase, **Valore** e **Data di chiusura**. **Scarica CSV**, sotto il menu di ordinamento, salva la scheda aperta come foglio di calcolo.

## Campi e tag

Nella sezione Campi di una persona, organizzazione o progetto, fai clic su un valore per modificarlo: **Salva** o Invio lo conferma, **Annulla** o Esc lo annulla, **Rimuovi** lo svuota.

**Gestisci campi** (**Aggiungi un campo** quando non ce ne sono) aggiunge o rimuove campi per tutti i record di quel tipo. **Nuovo campo** ne aggiunge uno: testo, numero, data o una scelta da un elenco.

**+ Tag** aggiunge un tag, per esempio VIP o partner; **×** lo rimuove. I tag compaiono negli elenchi. Sul telefono, i tag di una persona sono visibili nella sua pagina. **Filtra** permette di trovarli.

## Compleanno

Il compleanno di una persona compare sotto Contatti, insieme alla fonte: i suoi contatti Google, un compleanno in Google Calendar (la routine Compleanni lo salva per i contatti con cui hai più confidenza), un’importazione da Facebook, le tue note oppure tu. **Modifica** permette di inserirlo o correggerlo: mese e giorno, e anche l’anno se lo conosci (in questo caso viene mostrata anche l’età).

La data che inserisci tu ha la precedenza su tutte le altre fonti e resta salvata. **Rimuovi** la elimina; non viene ripristinata dai contatti o da un’importazione.

Se non è presente, **Aggiungi compleanno** nella sezione Campi permette di inserirlo. La routine Compleanni legge la stessa data mostrata nella pagina. Il compleanno è un dato personale: non viene mai condiviso con il tuo team, nemmeno in un record condiviso.

## Importa un foglio di calcolo

**Importa CSV…**, sotto il menu di ordinamento in Persone, Organizzazioni o Progetti, aggiunge un foglio di calcolo salvato in formato CSV.

1. Controlla le colonne. La tua Machine prova a capire a cosa corrisponde ciascuna colonna, in base alle intestazioni e ai contenuti. Puoi modificarle. Quando il tuo modello è disponibile, controlla anche le colonne e spiega brevemente i casi di incertezza. Può vedere solo le intestazioni, alcuni valori per colonna e le celle che le regole non sono riuscite a leggere.
2. Controlla le correzioni. **Rivedi** le mostra prima e dopo: spazi superflui, nomi in maiuscolo, numeri di telefono in formato internazionale, errori negli indirizzi email (gmial.com), siti web convertiti nel loro dominio, date e valori in qualsiasi formato («€12k» diventa 12000), più tag nella stessa cella, una fase scritta in modo diverso e righe duplicate. Deseleziona un tipo di correzione o una riga per lasciarla invariata.
3. Controlla l’anteprima. Ogni riga è nuova, corrisponde a un record già presente nel tuo Graph oppure viene ignorata, con una spiegazione. Una persona corrisponde in base all’email (altrimenti al nome e all’organizzazione), un’organizzazione in base al sito web o al nome, un progetto in base al nome.
4. **Importa** aggiunge i nuovi record e completa quelli corrispondenti. Le celle vuote non modificano nulla.

**Annulla** subito dopo l’importazione, oppure **Annulla l’ultima importazione** sotto il menu di ordinamento, per annullare l’importazione più recente, se nel frattempo i record non sono stati modificati. Se un’annullamento sovrascriverebbe una correzione più recente, la tua Machine spiega perché non è possibile. Il file resta sulla tua Machine.

## Proprietario

In una Fleet di lavoro, ogni persona, organizzazione e progetto ha un proprietario: **Proprietario** sotto Insieme a te nella relativa pagina. Sei tu, a meno che tu non scelga una persona della tua Fleet di lavoro. **Proprietario** in Filtra mostra solo i record di cui sei proprietario. Ogni modifica compare nella cronologia del record.

## Team

**Team**, accanto a Miei, mostra i contenuti condivisi dalle persone del tuo team, con le stesse schede e lo stesso menu di ordinamento. **Filtra** permette di restringere l’elenco in base a chi ha condiviso il contenuto, a un’organizzazione (Persone) o allo stato (Progetti). Quello che aggiungi qui resta tuo.

Il lavoro con i clienti viene condiviso con le Machine delle persone del tuo team, insieme al proprietario, ai campi e ai tag. I contenuti condivisi da loro compaiono anche nella tua Machine. Ogni conversazione mostra **Team** o **Solo tu**. Scopri di più in [Graph del team](team-graph.md).

Nella **Cronologia** di un record, **Team** aggiunge i messaggi condivisi ai tuoi. Quando più Machine hanno lo stesso messaggio, la cronologia e i relativi filtri lo conteggiano una sola volta. Passa il cursore o tocca l’elenco abbreviato **tramite** per vedere tutte le persone che l’hanno condiviso.
