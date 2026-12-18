---
title: Naviga tramite l’app desktop
area: troubleshooting
summary: Fai in modo che il browser della tua Machine ospitata usi la connessione del computer su cui è in esecuzione l’app desktop, così i siti vedono la tua connessione Internet.
code: desktop/src/exit.rs, desktop/src/settings.rs
keywords: desktop app, exit node, home internet, office, ip address, linkedin, sign in, proxy
order: 5
translated: d70f93274f6f34f2
---
Alcuni siti, come LinkedIn, rifiutano gli accessi da un browser nel cloud. Se hai effettuato l’accesso nell’[app desktop](desktop-app.md), il browser della tua Machine ospitata potrà usare la connessione di quel computer. I siti vedranno così la connessione di casa o dell’ufficio, non quella di un centro dati.

## Attivarlo

Questa funzione arriverà sulle Machine ospitate, ma non è ancora disponibile. Quando sarà disponibile per la tua Machine, sarà attiva per impostazione predefinita. Nelle Impostazioni dell’app desktop, l’interruttore si chiama **Consenti alla mia Machine di navigare tramite questo computer**. Se lo disattivi, il browser della tua Machine tornerà subito a connettersi direttamente.

Quando il browser della tua Machine usa questa funzione, il riquadro del robot e l’icona dell’app nella barra dei menu o nella barra delle applicazioni mostrano **La tua Machine sta navigando tramite questo computer**.

## Cosa passa attraverso il computer

Solo il browser della tua Machine, verso i siti web: le porte 80 e 443 sugli indirizzi Internet pubblici. L’app non si connette mai direttamente a questo computer, alla tua rete di casa o dell’ufficio o ad altri indirizzi privati. Inoltre, non apre porte sul computer. La velocità è limitata a 4 MB/s in download, 1 MB/s in upload e 2 GB al giorno.

## Quando il computer è spento

Il browser della tua Machine si connette direttamente dalla tua Machine e torna a passare dal computer quando l’app è di nuovo in esecuzione.
