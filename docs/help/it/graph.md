---
title: Il Graph
area: graph
summary: Le persone, le organizzazioni e i progetti nei tuoi messaggi, sempre aggiornati automaticamente.
covers: tab:people
code: graph.py, graph_updates.py, crm.py, crm_import.py, crm_fixes.py, crm_fields.py, dashboard.html
order: 1
translated: a77335451c4a0391
---
La tua Machine crea una mappa delle persone con cui hai a che fare e di quello che succede, a partire dai tuoi messaggi, dalle riunioni e dalle decisioni. Non devi configurare nulla e tutto resta sulla tua Machine.

- [Persone](people.md): tutte le persone con cui sei in contatto, con un riepilogo e una cronologia per ciascuna.
- [Organizzazioni](organizations.md): le aziende in cui lavorano, con le relative persone e i progetti.
- [Progetti](projects.md): quello che succede, organizzato in bacheche con fasi, come le trattative in un CRM.

Le modifiche che fai tu compaiono subito. Le nuove persone, i nuovi messaggi nelle loro cronologie e i dettagli trovati compaiono entro 30 minuti.

## Torna a dove eri

La pagina di una persona ha un link per tornare indietro, sia da computer sia da telefono: **‹ Posta in arrivo** se l’hai aperta da una conversazione della Posta in arrivo, oppure **‹ Persone** per tornare all’elenco delle persone.

**‹ Posta in arrivo** ti riporta allo stesso filtro, alla stessa conversazione aperta e allo stesso punto dell’elenco. Anche il pulsante Indietro del browser fa lo stesso. Anche altri record del Graph possono rimandarti alla scheda da cui li hai aperti, per esempio **‹ Attività** o **‹ Calendario**.

## Aggiornato oggi

In cima a ogni elenco trovi una breve indicazione di cosa ha aggiornato oggi la tua Machine, per esempio **Aggiornate 4 persone oggi**. Tocca l’indicazione per vedere chi e cosa è cambiato. Tocca un nome per aprire la relativa pagina con **Modifiche recenti** aperto. Un piccolo punto contrassegna ogni riga e riquadro della bacheca modificato oggi. Vengono conteggiate solo le modifiche fatte dalla tua Machine, a partire dalla mezzanotte.

## Filtri e ordinamento

**Filtra**, accanto alle schede, restringe l’elenco. Ogni elenco ha i propri filtri. Persone: rapporto, ultimo contatto, organizzazione, proprietario, tag e **Ha un progetto aperto**. Organizzazioni: settore, specialità, dimensioni, paese, ultimo contatto, proprietario, tag e **Ha un progetto aperto**. Progetti: proprietario, bacheca, fase, tag, organizzazione, valore, data prevista di chiusura e **Senza risposta da oltre 10 giorni**.

I filtri selezionati compaiono sopra l’elenco, insieme a **Cancella**. Per i progetti, l’elenco e la bacheca condividono lo stesso filtro. Sul telefono i filtri si aprono in un pannello.

Il menu di ordinamento permette di ordinare l’elenco. Persone e Organizzazioni si possono ordinare per rapporto, contatto più recente o meno recente e nome. Organizzazioni anche per dimensioni. Progetti si possono ordinare per ultima attività, nome, fase, **Valore** e **Data di chiusura**. **Scarica CSV**, sotto il menu di ordinamento, salva la scheda aperta come foglio di calcolo.

## Campi e tag

Nella sezione Campi di una persona, organizzazione o progetto, fai clic su un valore per modificarlo: **Salva** o Invio conferma la modifica, **Annulla** o Esc la annulla, **Rimuovi** cancella il valore.

**Gestisci campi** (oppure **Aggiungi un campo** se non ce ne sono) aggiunge o rimuove campi per tutti i record di quel tipo. **Nuovo campo** ne aggiunge uno: testo, numero, data o una scelta da un elenco.

**+ Tag** aggiunge un tag, per esempio VIP o partner. **×** lo rimuove. I tag compaiono negli elenchi. Sul telefono, quelli di una persona compaiono nella sua pagina. Con **Filtra** puoi cercarli.

## Compleanno

Il compleanno di una persona compare sotto Contatti, insieme alla fonte: il contatto Google, un compleanno su Google Calendar (la routine Compleanni lo salva per i contatti con cui hai più confidenza), un’importazione da Facebook, le tue note oppure tu. **Modifica** permette di impostare o correggere il compleanno: mese e giorno, e anche l’anno se lo conosci. In quel caso compare anche l’età.

La data che inserisci tu ha la precedenza su tutte le altre fonti e non cambia. **Rimuovi** la cancella. Un contatto o un’importazione non la aggiungeranno di nuovo.

Se il compleanno non è indicato, puoi aggiungerlo da Campi con **Aggiungi compleanno**. La routine Compleanni legge la stessa data mostrata nella pagina. Il compleanno è un dato personale: non viene mai condiviso con il team, nemmeno in un record condiviso.

## Importa un foglio di calcolo

**Importa CSV…**, sotto il menu di ordinamento di Persone, Organizzazioni o Progetti, aggiunge un foglio di calcolo salvato in formato CSV.

1. Controlla le colonne. La tua Machine prova a riconoscerle in base alle intestazioni e ai contenuti. Puoi modificarle. Quando il modello può essere eseguito, controlla anche le colonne e indica brevemente dove non è sicuro. Il modello vede solo le intestazioni, alcuni valori per colonna e le celle che le regole non sono riuscite a leggere.
2. Controlla le correzioni. **Rivedi** mostra il prima e il dopo: spazi in eccesso, nomi in maiuscolo, numeri di telefono nel formato internazionale, errori negli indirizzi email (gmial.com), siti web convertiti nel loro dominio, date e valori in qualsiasi formato ("€12k" diventa 12000), più tag nella stessa cella, una fase scritta in modo diverso e la stessa riga ripetuta. Deseleziona un tipo o una riga per lasciarli invariati.
3. Controlla l’anteprima. Per ogni riga è indicato se è nuova, corrisponde a un record già presente nel tuo Graph o viene ignorata, e il motivo. Una persona corrisponde in base all’email (altrimenti al nome e all’organizzazione), un’organizzazione in base al sito web o al nome, un progetto in base al nome.
4. **Importa** aggiunge i nuovi record e completa quelli corrispondenti. Le celle vuote non modificano nulla.

Subito dopo l’importazione, **Annulla** oppure **Annulla l’ultima importazione**, sotto il menu di ordinamento, annulla l’ultima importazione, se i record non sono stati modificati nel frattempo. Se l’annullamento sovrascrivesse una correzione fatta in seguito, la tua Machine ti spiega il motivo. Il file resta sulla tua Machine.

## Proprietario

In una Fleet di lavoro, ogni persona, organizzazione e progetto ha un proprietario: trovi **Proprietario** sotto Insieme a te nella relativa pagina. Per impostazione predefinita, è assegnato a te, ma puoi scegliere una persona della tua Fleet di lavoro. Con **Proprietario** nei filtri visualizzi solo i record assegnati a te. Ogni modifica compare nella relativa cronologia.

## Team

**Team**, accanto a Miei, mostra ciò che i tuoi compagni di team condividono, con le stesse schede e lo stesso menu di ordinamento. **Filtra** restringe l’elenco in base a chi ha condiviso il record, a un’organizzazione (Persone) o allo stato (Progetti). Ciò che aggiungi qui resta tuo.

Il lavoro con i clienti viene condiviso con le Machine dei tuoi compagni di team, insieme al proprietario, ai campi e ai tag. Quello che condividono compare nella tua Machine. Ogni conversazione indica **Team** o **Solo tu**. Scopri di più in [Graph del team](team-graph.md).
