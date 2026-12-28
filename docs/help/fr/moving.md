---
title: Passer à un autre ordinateur
area: getting-started
summary: Exportez tout ce que votre Machine sait dans un seul fichier chiffré, puis importez-le sur une autre Machine, hébergée ou installée sur votre ordinateur.
covers: moving
code: machine/export/moving.py, cli.py, machine/app/export.py
site: Export everything, Download
order: 5
translated: 9881819b47fd63c2
---
Tout ce que votre Machine apprend vous appartient : messages, tâches, brouillons, Graph, mémoires et compétences. Transférez tout sur une autre Machine ou gardez-en une copie.

## Exporter

Sur votre ordinateur :

1. Dans **Paramètres** › **Général** › **Exporter**, appuyez sur **Exporter** à côté de Tout.
2. Vous pouvez choisir une phrase secrète. Sinon, un code d’export vous sera donné en neuf groupes de quatre caractères. Notez-le, vous en aurez besoin pour l’importation.
3. Vous pouvez aussi activer **Inclure les clés et jetons** (une phrase secrète est nécessaire) pour ne pas avoir à reconnecter vos sources.
4. Appuyez sur **Lancer l’export**, puis sur **Télécharger**. Le fichier est supprimé au bout de 24 heures, ou immédiatement si vous appuyez sur **Supprimer**.

Sur une Machine hébergée, procédez de la même façon. Si elle est en pause ou arrêtée, utilisez plutôt **Tout exporter** sur la page de votre compte, puis appuyez sur **Télécharger**.

Le fichier est toujours chiffré. Paramètres indique ensuite ce qu’il contient et ce qu’il ne contient pas. Vous devrez vous reconnecter à vos comptes Google et Microsoft associés via notre service de connexion hébergé.

## Importer

1. Dans **Paramètres** › **Général** › **Exporter**, appuyez sur **Choisir un fichier** à côté de Importer, puis sélectionnez le fichier d’export.
2. Saisissez la phrase secrète ou le code d’export, puis appuyez sur **Ouvrir**. La Machine vérifie d’abord l’intégralité du fichier.
3. Machine hébergée : appuyez sur **Importer maintenant**. Sur votre ordinateur : appuyez sur **Remplacer par cet export**, puis sur **Remplacer**. La Machine redémarre avec ces données dans quelques minutes et Paramètres affiche **Importée**.

Sans les clés ni les jetons, reconnectez-vous à votre IA. L’importation indique quel modèle vous avez utilisé et quels serveurs d’outils vous aviez. Sur une Machine sans OpenClaw, la connexion démarre avec ce même modèle si votre forfait ou votre clé y donne accès.

Les anciens fichiers d’export s’ouvrent toujours avec leur code ou leur phrase secrète d’origine. L’importation remplace le contenu actuel de cette Machine après en avoir conservé une copie. Aucun envoi ne part automatiquement : les envois en attente attendent que vous les lanciez, et les relances automatiques et les séquences LinkedIn restent en pause jusqu’à ce que vous les repreniez.

Si Paramètres ne peut pas redémarrer The Machine sur votre ordinateur, les commandes à exécuter s’affichent à la place.

Sur un nouvel ordinateur, [installez The Machine](self-hosted-setup.md) d’abord. Ensuite, résiliez votre forfait hébergé si vous n’en avez plus besoin : consultez [Résilier ou supprimer](cancel-and-delete.md).
