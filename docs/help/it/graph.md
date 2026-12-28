---
title: Il Graph
area: graph
summary: Le persone, le organizzazioni e i progetti nei tuoi messaggi, sempre aggiornati automaticamente.
covers: tab:people
code: machine/graph/core.py, machine/graph/updates.py, machine/people/crm.py, machine/people/crm_import.py, machine/people/crm_fixes.py, machine/people/crm_fields.py, dashboard.html
order: 1
translated: 20f15968a3d7574b
---
La tua Machine crea una mappa delle persone con cui hai a che fare e di quello che succede, a partire dai tuoi messaggi, dalle riunioni e dalle decisioni. Non devi configurare nulla e tutto resta sulla tua Machine.

- [Persone](people.md): tutte le persone con cui sei in contatto, con un riepilogo e una cronologia per ciascuna.
- [Organizzazioni](organizations.md): le aziende in cui lavorano, con le relative persone e i progetti.
- [Progetti](projects.md): quello che succede, nelle bacheche con le varie fasi, come le trattative in un CRM.

Le modifiche che fai tu compaiono subito. Le nuove persone, i nuovi messaggi nelle loro cronologie e i dettagli cercati compaiono entro 30 minuti.

## Torna alla pagina precedente

La pagina di una persona, un’organizzazione, un progetto o una promessa ha un solo link per tornare indietro, sia su computer che su telefono. Ti riporta alla scheda da cui hai aperto la pagina, come **Posta in arrivo**, **Attività** o **Calendario**, oppure all’elenco, come **‹ Persone**.

**‹ Posta in arrivo** ti riporta allo stesso filtro, alla conversazione aperta e allo stesso punto dell’elenco. Anche il pulsante Indietro del browser fa lo stesso.

## Cerca

Il campo di ricerca nelle sezioni Persone, Organizzazioni o Progetti cerca in tutto il tuo Graph. Prima mostra i risultati della pagina, poi gli altri sotto **Altrove nel tuo Graph**.

Puoi anche descrivere chi o cosa stai cercando, nella tua lingua: *fondatori di aziende software in Belgio con cui non parlo dall’estate*. Se non trova nulla con quel nome, premi Invio o **Filtra le persone per «…»** e la tua Machine imposta i filtri per te. Li vedrai sopra l’elenco, come qualsiasi altro filtro, così puoi controllare cosa ha capito.

Se non può filtrare in base a qualcosa, o se non trova corrispondenze nel tuo Graph, lo indica in una riga e applica il resto. Una nuova descrizione sostituisce i filtri che avevi impostato. In **Team**, senza un modello, il campo serve solo per cercare.

Il tuo modello riceve la frase e i valori disponibili per i filtri, come i tuoi settori, tag e bacheche. Non riceve mai le persone, le organizzazioni o i progetti dell’elenco.

## Aggiornato oggi

In cima a ogni elenco, una riga discreta indica cosa ha aggiornato oggi la tua Machine, per esempio **Aggiornate 4 persone oggi**. Toccala per vedere chi e cosa è cambiato; toccando un nome si apre la sua pagina con **Modifiche recenti** aperto. Un puntino indica ogni riga e riquadro della bacheca modificato oggi. Vengono conteggiate solo le modifiche fatte dalla tua Machine, a partire da mezzanotte.

## Filtra e ordina

**Filtra**, accanto alle schede, restringe l’elenco. Ogni elenco ha i suoi filtri.

- Persone: ruolo, cosa rappresentano per te, organizzazione, settore, paese, città, vicinanza, ultimo contatto, proprietario, tag e **Ha un progetto aperto**.
- Organizzazioni: settore, specializzazione, cosa rappresentano per te, dimensioni, paese, città, ultimo contatto, proprietario, tag e **Ha un progetto aperto**.
- Progetti: proprietario, bacheca, fase, tag, organizzazione, valore, data di chiusura prevista e **Senza risposta da oltre 10 giorni**.

**Ruolo**, **Cosa rappresenta per te** e **Città** accettano più parole separate da virgole, come *fondatore, CEO*. Il settore di una persona è quello della sua organizzazione, così come il paese e la città, se non conosci quelli della persona. **In contatto da** e **Nessun contatto da** richiedono una data.

I filtri che hai scelto compaiono sopra l’elenco. Tocca un filtro per modificarlo, **×** per rimuoverlo oppure **Cancella** per rimuoverli tutti. Nei Progetti, elenco e bacheca condividono lo stesso filtro. Sul telefono, i filtri si aprono in un pannello.

Il menu di ordinamento permette di ordinare l’elenco. Persone e Organizzazioni si possono ordinare per vicinanza, contatto più recente o meno recente e nome; le Organizzazioni anche per dimensioni. I Progetti si possono ordinare per ultima attività, nome, fase, **Valore** e **Data di chiusura**. **Scarica CSV**, sotto il menu di ordinamento, salva la scheda aperta come foglio di calcolo.

## Campi e tag

Nella sezione Campi di una persona, organizzazione o progetto, fai clic su un valore per modificarlo: **Salva** o Invio conferma, **Annulla** o Esc annulla, **Rimuovi** svuota il campo.

**Gestisci campi** (**Aggiungi un campo** se non ce ne sono) aggiunge o rimuove campi per tutti i record di quel tipo. **Nuovo campo** ne aggiunge uno: testo, numero, data o una scelta da un elenco.

**+ Tag** aggiunge un tag, come VIP o partner; **×** lo rimuove. I tag compaiono negli elenchi (sul telefono, quelli di una persona compaiono nella sua pagina) e puoi trovarli con **Filtra**.

## Compleanno

Il compleanno di una persona compare in Contatto, insieme alla fonte: il suo contatto Google, un compleanno su Google Calendar (la routine Compleanni lo salva per le persone con cui sei in contatto stretto), un’importazione da Facebook, le tue note o ciò che hai inserito tu. **Modifica** permette di impostarlo o correggerlo: mese e giorno, e anche l’anno se lo conosci (in quel caso compare anche l’età).

Quello che inserisci tu prevale su ogni altra fonte e resta salvato. **Rimuovi** lo elimina; un contatto o un’importazione non lo aggiungerà di nuovo.

Se due fonti indicano giorni diversi, possono comparire entrambi con la rispettiva fonte: premi quello giusto. Se non è indicato nessun compleanno, **Aggiungi compleanno** nella sezione Campi permette di inserirlo. La routine Compleanni legge lo stesso compleanno mostrato nella pagina. Il compleanno è un dato personale: non viene mai condiviso con il tuo team, nemmeno in un record condiviso.

## Importa un foglio di calcolo

**Importa CSV…**, sotto il menu di ordinamento di Persone, Organizzazioni o Progetti, aggiunge un foglio di calcolo salvato in formato CSV.

1. Controlla le colonne. La tua Machine prova a riconoscerle dalle intestazioni e dal loro contenuto; puoi modificare le corrispondenze. Se il tuo modello è disponibile, controlla anche lui le colonne e aggiunge una breve spiegazione quando non è sicuro. Può vedere solo le intestazioni, alcuni valori per colonna e le celle che le regole non sono riuscite a leggere.
2. Controlla le correzioni. **Rivedi** le mostra prima e dopo: spazi in eccesso, nomi scritti in maiuscolo, numeri di telefono nel formato internazionale, errori negli indirizzi email (gmial.com), siti web convertiti nel loro dominio, date e valori in qualsiasi formato («€12k» diventa 12000), più tag in una cella, una fase scritta in modo diverso e righe duplicate. Deseleziona un tipo o una riga per lasciarli invariati.
3. Controlla l’anteprima. Per ogni riga viene indicato se è nuova, se corrisponde a un record già presente nel tuo Graph o se viene ignorata, con il motivo. Una persona corrisponde in base all’email (altrimenti al nome e all’organizzazione), un’organizzazione in base al sito web o al nome e un progetto in base al nome.
4. **Importa** aggiunge i nuovi record e completa quelli corrispondenti. Le celle vuote non modificano nulla.

Usa **Annulla** subito dopo l’importazione, oppure **Annulla l’ultima importazione** sotto il menu di ordinamento, per annullare l’ultima importazione, se i record non sono stati modificati nel frattempo. Se questo annullerebbe una correzione fatta in seguito, ti spiega perché non può farlo. Il file resta sulla tua Machine.

## Proprietario

In una Fleet di lavoro, ogni persona, organizzazione e progetto ha un proprietario: **Proprietario** nella sezione Con te della pagina. Sei tu, a meno che tu non scelga qualcuno della tua Fleet di lavoro. **Proprietario** in Filtra mostra solo i record di cui sei proprietario. Ogni modifica compare nella relativa cronologia.

## Team

**Team**, accanto a Miei, mostra ciò che condividono i tuoi colleghi, con le stesse schede e lo stesso menu di ordinamento. **Filtra** restringe l’elenco in base a chi l’ha condiviso, a un’organizzazione (Persone) o allo stato (Progetti). Quello che aggiungi qui resta tuo.

Il lavoro con i clienti viene condiviso con le Machine dei tuoi colleghi, insieme al proprietario, ai campi e ai tag; quello che condividono loro compare sulla tua. Ogni conversazione indica **Team** o **Solo tu**. Scopri di più in [Graph del team](team-graph.md).

Nella **Cronologia** di un record, **Team** aggiunge i messaggi condivisi ai tuoi. Se più Machine hanno lo stesso messaggio, la cronologia e i relativi filtri lo conteggiano una sola volta. Passa il cursore o tocca l’elenco **via** abbreviato per vedere chi l’ha condiviso.
