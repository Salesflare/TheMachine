---
title: GBrain
area: connections
summary: Optional. Halte den Speicher deines eigenen GBrain-Agenten mit The Machine synchron und lass Checks darauf zugreifen.
covers: gbrain
code: machine/knowledge/gbrain.py, dashboard.html
order: 90
translated: cd0e9d4ccc1e378b
---
## Einschalten

GBrain ist ein Open-Source-Speicher für Agenten, den manche bereits nutzen. Standardmäßig ist er ausgeschaltet und lässt sich nur auf einer Machine auf deinem eigenen Computer einschalten. Installiere zuerst GBrain und öffne dann **Verbindungen**, **Andere** und **GBrain**.

Deine Machine bestimmt, was hineinkommt: Personen und Projekte aus deinem Graph mit einem Link zurück sowie Erkenntnisse darüber, wie du arbeitest. Nachrichtentexte werden nie übernommen. GBrain kann diese Daten an eigene KI-Anbieter senden. Aktiviere **Ich stimme zu** und wähle dann **GBrain verbinden**.

## Was es macht

Checks können deinen Speicher durchsuchen und Seiten lesen, aber nie bearbeiten, um bessere Aufgaben zu erstellen. Deine Machine schreibt ihren Teil jeder Seite zwischen eindeutige Markierungen. Wenn du diesen Teil bearbeitest oder entfernst, lässt sie ihn so, wie du ihn geändert hast. Notizen, die du in GBrain zu einer Person schreibst, werden an deine Machine zurückgegeben. So sehen Checks und Chats sie zusammen mit dieser Person. Die Notizen bleiben auf deiner Machine.

Personen und Firmen aus der Arbeit werden nur übernommen, wenn du **Personen und Firmen aus der Arbeit einbeziehen** aktivierst. Daten aus dem Team Graph deiner Teammitglieder werden nie übernommen.

## Ausschalten

Öffne erneut **GBrain** und wähle „**Ausschalten**“. Dein Speicher und seine Seiten bleiben erhalten. Deine Machine entfernt nur die Verbindung zu GBrain und die Notizen, die sie zurückgebracht hat.
