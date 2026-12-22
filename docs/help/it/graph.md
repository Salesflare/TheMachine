---
title: Il Graph
area: graph
summary: Le persone, le organizzazioni e i progetti dei tuoi messaggi, sempre aggiornati automaticamente.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: 07c7a3fd396c86a1
---
La tua Machine crea una mappa delle persone con cui hai contatti e di quello che succede, partendo dai tuoi messaggi, dalle riunioni e dalle decisioni. Non devi configurare nulla e tutto resta sulla tua Machine.

- [Persone](people.md): tutte le persone con cui sei in contatto, con un riepilogo e una cronologia per ciascuna.
- [Organizzazioni](organizations.md): le aziende per cui lavorano, con le relative persone e i progetti.
- [Progetti](projects.md): quello che succede, organizzato in bacheche con fasi, come le trattative in un CRM.

Le modifiche che fai tu compaiono subito. Le nuove persone, i nuovi messaggi nelle loro cronologie e i dettagli che la tua Machine recupera compaiono entro 30 minuti.

## Torna a dove eri

La pagina di una persona, di un’organizzazione, di un progetto o di una promessa ha un solo link per tornare indietro, sia su computer che su telefono. Ti riporta alla scheda da cui hai aperto la pagina, per esempio **Posta in arrivo**, **Attività** o **Calendario**, oppure al relativo elenco, per esempio **‹ Persone**.

**‹ Posta in arrivo** ti riporta allo stesso filtro, alla conversazione aperta e allo stesso punto dell’elenco. Anche il pulsante Indietro del browser fa lo stesso.

## Cerca

Il campo di ricerca in Persone, Organizzazioni o Progetti cerca in tutto il tuo Graph. I risultati presenti nell’elenco della pagina compaiono per primi, gli altri sotto **Altrove nel tuo Graph**.

## Aggiornato oggi

In cima a ogni elenco, una breve nota indica cosa ha aggiornato oggi la tua Machine, per esempio **Aggiornate 4 persone oggi**. Tocca la nota per vedere chi e cosa è cambiato. Apri una pagina toccando un nome: la sezione **Modifiche recenti** sarà già aperta. Un puntino segnala ogni riga e riquadro della bacheca modificati oggi. Il conteggio include solo le modifiche fatte dalla tua Machine, a partire dalla mezzanotte.

## Filtra e ordina

**Filtra**, accanto alle schede, restringe l’elenco. Ogni elenco ha i suoi filtri. Persone: vicinanza, ultimo contatto, organizzazione, proprietario, tag e **Ha un progetto aperto**. Organizzazioni: settore, specializzazione, dimensioni, paese, ultimo contatto, proprietario, tag e **Ha un progetto aperto**. Progetti: proprietario, bacheca, fase, tag, organizzazione, valore, data di chiusura prevista e **Senza risposta da oltre 10 giorni**.

I filtri selezionati compaiono sopra l’elenco, insieme a **Cancella**. Nei Progetti, elenco e bacheca condividono un unico filtro. Su telefono, i filtri si aprono in un pannello.

Il menu di ordinamento cambia l’ordine dell’elenco. Persone e Organizzazioni si possono ordinare per vicinanza, contatto più recente o meno recente e nome. Le Organizzazioni si possono ordinare anche per dimensioni. Progetti si possono ordinare per ultima attività, nome, fase, **Valore** e **Data di chiusura**. **Scarica CSV**, sotto il menu di ordinamento, salva la scheda aperta come foglio di calcolo.

## Campi e tag

Nella sezione Campi della pagina di una persona, organizzazione o progetto, fai clic su un valore per modificarlo: **Salva** o Invio conferma la modifica, **Annulla** o Esc la annulla, **Rimuovi** cancella il valore.

**Gestisci campi** (o **Aggiungi un campo** se non ce ne sono) permette di aggiungere o rimuovere campi per tutti i record di quel tipo. **Nuovo campo** ne aggiunge uno: di testo, numerico, con data o con una scelta da un elenco.

**+ Tag** aggiunge un tag, per esempio VIP o partner; **×** lo rimuove. I tag compaiono negli elenchi (su telefono, quelli di una persona compaiono nella sua pagina) e **Filtra** permette di cercarli.

## Compleanno

Il compleanno di una persona compare sotto Contatto, insieme all’indicazione della fonte: il suo contatto Google, un compleanno su Google Calendar (la routine Compleanni lo salva per i contatti con cui hai più confidenza), un’importazione da Facebook, le tue note o tu. **Modifica** permette di inserirlo o correggerlo: scegli il mese e il giorno e, se lo conosci, anche l’anno. In quel caso compare anche l’età.

Il valore inserito da te ha la precedenza su tutte le fonti e non viene cancellato. **Rimuovi** lo elimina; non viene ripristinato da un contatto o da un’importazione.

Se non è indicato, **Aggiungi compleanno** nella sezione Campi permette di inserirlo. La routine Compleanni legge lo stesso compleanno che vedi nella pagina. Il compleanno è un dato personale: non viene mai condiviso con il tuo team, neanche se il record è condiviso.

## Importa un foglio di calcolo

**Importa CSV…**, sotto il menu di ordinamento di Persone, Organizzazioni o Progetti, importa un foglio di calcolo salvato in formato CSV.

1. Controlla le colonne. La tua Machine prova a capire a cosa corrisponde ciascuna colonna, in base alle intestazioni e ai contenuti. Puoi modificare le corrispondenze. Se il tuo modello è disponibile, controlla anche le colonne e spiega brevemente i casi in cui non è sicuro. Il modello vede solo le intestazioni, alcuni valori per colonna e le celle che le regole non sono riuscite a leggere.
2. Controlla le correzioni. **Rivedi** le mostra in coppie, prima e dopo: spazi in eccesso, nomi in maiuscolo, numeri di telefono in formato internazionale, errori negli indirizzi email (gmial.com), siti web convertiti nel relativo dominio, date e valori in qualsiasi formato ("€12k" diventa 12000), più tag nella stessa cella, fasi scritte in modo diverso e righe duplicate. Deseleziona un tipo di correzione o una riga per lasciarla com’è.
3. Controlla l’anteprima. Per ogni riga, viene indicato se è nuova, corrisponde a un record già presente nel tuo Graph o viene ignorata, e perché. Una persona corrisponde in base all’email (altrimenti al nome e all’organizzazione), un’organizzazione in base al sito web o al nome, un progetto in base al nome.
4. **Importa** aggiunge i nuovi record e completa quelli corrispondenti. Le celle vuote non modificano nulla.

Puoi **Annulla** subito dopo l’importazione oppure usare **Annulla l’ultima importazione** sotto il menu di ordinamento, se i record non sono stati modificati da allora. Se annullare sovrascrivesse una correzione successiva, la tua Machine ti spiega perché. Il file resta sulla tua Machine.

## Proprietario

In una Fleet di lavoro, ogni persona, organizzazione e progetto ha un proprietario: trovi **Proprietario** sotto Insieme a te nella relativa pagina. Sei tu, a meno che tu non scelga qualcuno della tua Fleet di lavoro. **Proprietario** nei filtri mostra solo i record di cui sei proprietario. Ogni modifica compare nella relativa cronologia.

## Team

**Team**, accanto a I miei, mostra i contenuti condivisi dai tuoi compagni di team, con le stesse schede e lo stesso menu di ordinamento. **Filtra** permette di restringere l’elenco in base a chi ha condiviso il contenuto, a un’organizzazione (Persone) o allo stato (Progetti). Quello che aggiungi qui resta tuo.

Il lavoro con i clienti viene condiviso con le Machine dei tuoi compagni di team, insieme al proprietario, ai campi e ai tag. I loro contenuti compaiono sulla tua Machine. Ogni conversazione indica **Team** o **Solo tu**. Scopri di più in [Graph del team](team-graph.md).

Nella **Cronologia** di un record, **Team** aggiunge i messaggi condivisi ai tuoi. Se più Machine hanno lo stesso messaggio, la cronologia e i relativi filtri lo conteggiano una sola volta. Passa il puntatore su **via** o toccalo per vedere chi ha condiviso il messaggio.
