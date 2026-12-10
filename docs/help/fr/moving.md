---
title: Transférer vers un autre ordinateur
area: getting-started
summary: Exportez tout ce que votre Machine connaît dans un fichier chiffré, puis importez-le sur une autre Machine, hébergée ou sur votre ordinateur.
covers: moving
code: moving.py, cli.py, machine/app/export.py
site: Export everything, Delete it now, Download
order: 5
translated: a9df0f9bde9829fa
---
Tout ce que votre Machine apprend vous appartient : messages, tâches, brouillons, Graph, souvenirs et compétences. Transférez tout sur une autre Machine ou gardez-en une copie.

## Exporter

Sur votre ordinateur :

1. Dans **Paramètres** › **Général** › **Exporter**, appuyez sur **Exporter** à côté de Tout.
2. Vous pouvez choisir une phrase secrète. Sans phrase secrète, un code d’export composé de neuf groupes de quatre caractères est généré. Notez-le, vous en aurez besoin pour l’importation.
3. Vous pouvez activer **Inclure les clés et jetons** (une phrase secrète est nécessaire) pour éviter de devoir reconnecter vos sources.
4. Appuyez sur **Lancer l’export**, puis sur **Télécharger**. Le fichier est supprimé au bout de 24 heures, ou immédiatement avec **Supprimer**.

Sur une Machine hébergée, **Exporter** à côté de Tout ouvre la page de votre compte. Appuyez sur **Tout exporter**, puis sur **Télécharger**. Votre Machine supprime le fichier au bout de 24 heures, ou immédiatement avec **Supprimer maintenant**.

Le fichier est toujours chiffré. Les Paramètres indiquent ensuite ce qu’il contient et ce qu’il ne contient pas. Vous devrez vous connecter de nouveau à vos comptes Google et Microsoft connectés par notre service de connexion hébergé.

## Importer

1. Dans **Paramètres** › **Général** › **Exporter**, appuyez sur **Choisir un fichier** à côté de Importer, puis sélectionnez l’export.
2. Saisissez la phrase secrète ou le code d’export, puis appuyez sur **Ouvrir**. The Machine vérifie d’abord l’intégralité du fichier.
3. Machine hébergée : appuyez sur **Importer maintenant**. Sur votre ordinateur : appuyez sur **Remplacer par cet export**, puis sur **Remplacer**. The Machine redémarre avec ces données dans quelques minutes, et les Paramètres affichent **Importée**.

Les anciens exports s’ouvrent toujours avec leur code ou leur phrase secrète d’origine. L’importation remplace le contenu actuel de la Machine après en avoir conservé une copie. Rien n’est envoyé automatiquement : les envois en attente attendent votre action.

Si les Paramètres ne peuvent pas redémarrer The Machine sur votre ordinateur, les commandes à exécuter s’affichent.

Sur un nouvel ordinateur, [installez The Machine](self-hosted-setup.md) d’abord. Ensuite, résiliez votre abonnement hébergé si vous n’en avez plus besoin : consultez [Résilier ou supprimer](cancel-and-delete.md).
