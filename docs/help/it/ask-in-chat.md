---
title: Fai domande a The Machine su Slack e Telegram
area: connections
summary: Fai domande sui tuoi messaggi, sulle riunioni e sulle persone che conosci, oppure affida un compito, da una chat su Slack o Telegram.
code: machine/bot/run.py, machine/owner_tools.py, machine/app/telegram_chat.py
translated: 0478c5f8f9055e20
---
## Cosa puoi chiedere

Scrivi come faresti con un’assistente che conosce i tuoi messaggi, le tue riunioni, le tue note e le persone che conosci:

- «Cosa c’è nella mia lista?» ti dice quante attività ci sono in **Per te** e quali sono le cinque più importanti.
- «Cosa mi ha chiesto mia sorella l’ultima volta?» o «Chi è Kim?» riceve una risposta basata sui tuoi messaggi.
- «Crea un’attività con questo», «posticipala a venerdì» o «segna la seconda come fatta» e l’azione viene eseguita subito.
- «Scrivi a Sam che venerdì va bene» diventa un’attività e The Machine se ne occupa. La bozza arriva nella chat.

Ricorda gli ultimi messaggi, così puoi continuare semplicemente con: «e quando sarebbe?». Chiedi «come fai a saperlo?» e ti spiega su cosa si basa la risposta, per esempio un’email di dicembre o qualcosa che avevi raccontato a ChatGPT.

## Dove scrivere

Su Slack, scrivi direttamente a The Machine oppure menzionala in un canale. Finché nel thread scrivete solo tu e The Machine, non devi menzionarla di nuovo. Durante la fase di prova è disponibile per alcuni team: [Slack](slack.md#the-machine-in-slack) spiega come aggiungerla.

Su Telegram, scrivi al [bot di The Machine o a quello della tua Machine](telegram.md#ask-it-anything). Risponde solo usando la tua Machine e solo a te.

## Chi legge la risposta

In un canale Slack, la risposta appare nel punto in cui hai fatto la domanda, si basa su tutto ciò a cui hai accesso e può essere letta da chiunque si trovi nel canale. Aggiungi «dimmi in privato» per riceverla in un messaggio diretto.

Ogni persona riceve risposte solo dalla propria Machine. Gli amministratori Slack della tua azienda potrebbero avere la possibilità di esportare i messaggi diretti.

## Cosa fa senza chiedere

Risponde e modifica le tue attività quando glielo chiedi. Non invia nulla a nessuno senza il tuo OK: prima ti mostra la bozza completa e puoi approvarla.

## Fermarla

Su Slack, premi **Ferma** sotto **Me ne occupo** oppure apri l’attività nell’app e fermala da lì. Su Telegram, invia /new per ricominciare.

Per rimuovere il bot da un workspace Slack, il proprietario o un amministratore della Fleet deve rimuoverlo dalle Impostazioni della Fleet nella pagina del tuo account. Per Telegram, consulta [Rimuoverlo](telegram.md#remove-it).

## Da sapere

- Se una risposta richiede tempo, ti avvisa che sta ancora cercando. Se la tua Machine si riavvia, riceverai la risposta al termine del riavvio.
- Aggiungi al messaggio un’immagine, un PDF, una scansione, un file Office o un file di testo: li legge anche. Se la tabella è lunga, controlla tutte le righe e fa i totali per te. Su Slack funziona solo se il tuo workspace consente al bot di leggere i file. Altrimenti, se hai collegato il tuo Slack, ti propone un’attività con un link al messaggio.
- Se il risultato è lungo, ne mostra la prima parte e include un link all’attività con il resto.
