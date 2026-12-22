---
title: Relances
area: graph
summary: Relancez automatiquement les personnes qui ne répondent pas, pour tout un tableau ou un seul projet. Une confirmation est demandée avant l’envoi, sauf indication contraire de votre part.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 8c911ae1bf6e18d6
---
Quand une personne sur un tableau ne répond plus, votre Machine rédige la relance à votre place, avec votre ton et dans la même conversation. Les relances sont désactivées jusqu’à ce que vous les activiez. Si une de vos compétences s’applique au tableau, les brouillons la respectent, notamment pour l’ordre des informations dans l’e-mail.

## Activer les relances

Sur un tableau, sélectionnez **⋯**, puis **Relances…**, et cochez **Relancer sans réponse**. Le réglage s’applique à tous les projets du tableau. Vous pouvez aussi sélectionner **Relances désactivées** sous le nom du tableau, ou **Les relancer** dans une étape contenant des projets sans réponse depuis plus de 10 jours.

Pour un seul projet, sélectionnez **Relances…** dans son menu **⋯**, sur le tableau ou sur sa page. **Pour ce projet** vous permet de choisir **Activé**, **Désactivé** ou le réglage du tableau. Le réglage du projet prévaut sur celui du tableau.

## Paramètres

- Par défaut, attendez de 3 à 7 jours sans réponse. Une relance est rédigée après le délai le plus court et envoyée au terme du délai le plus long, même si votre utilisation est limitée.
- **Seulement les jours de travail** : aucun brouillon n’est rédigé et aucun message n’est envoyé pendant vos jours de congé (selon **Paramètres** > **Notifications** > **Heures de travail**). Les relances prévues ces jours-là attendent le prochain matin où vous travaillez. Cette option est activée pour Travail et désactivée pour Personnel.
- Par défaut, envoyez de 1 à 3 relances. Le nombre minimal est toujours envoyé et les autres sont mises en brouillon. Si votre Machine estime qu’il vaut mieux s’arrêter, le brouillon explique pourquoi (« The Machine s’arrêterait ici : 9 e-mails sans réponse depuis août ») et n’est pas coché. Vous pouvez l’envoyer, l’ignorer ou sélectionner **Arrêter les relances ici**. Le nombre maximal ne sera jamais dépassé.
- **Étapes** : **Toutes les étapes ouvertes** exclut la dernière étape du tableau ainsi que « Au point mort ou refusé ». **Personnaliser** vous permet d’activer ou de désactiver des étapes et de définir un délai propre à chacune.
- **Canaux** : les canaux connectés qui permettent d’envoyer des messages. Une relance est envoyée sur le même canal que le dernier message. **Changer de canal sans réponse** essaie le prochain canal autorisé.
- **Déplacer vers « Au point mort ou refusé » après la dernière** : activé si le tableau contient cette ligne.

## Demander confirmation ou envoyer automatiquement

**Me demander avant d’envoyer** est le réglage par défaut : les brouillons attendent dans vos tâches. **Envoyer sans demander** autorise les envois pour ce tableau ou ce projet, à condition que les e-mails soient adressés à des personnes qui participent déjà à la conversation. Tout ce qui est inhabituel ou échoue, ainsi que les messages adressés à une nouvelle personne, attend votre confirmation. Le niveau Prudent demande toujours confirmation. Une relance n’est jamais envoyée deux fois.

Les relances ne vous envoient jamais de notification, ni par notification push ni par e-mail. Leurs brouillons attendent dans votre liste et dans le récap du matin.

Si une tâche de cette conversation attend déjà une réponse, sous **En attente des autres**, la relance est associée à cette tâche. Elle réapparaît au moment prévu pour la relance, avec **Écrivez une courte relance**, au lieu de créer une deuxième tâche.

Juste avant l’envoi, la conversation est vérifiée une nouvelle fois. Si quelqu’un a écrit depuis la rédaction du brouillon, celui-ci n’est pas envoyé : « Non envoyé : nouveau message dans la conversation ». La tâche affiche le message, son auteur et sa date, avec **La lire** et **Refaire pour ce message**. Cette dernière option demande un nouveau brouillon qui tient compte du message.

## Vérifier les relances

Les relances d’un tableau sont regroupées dans une seule tâche, jamais dans une tâche par e-mail. Pendant la rédaction, le message indique « Rédaction de 3 relances… », puis « 8 relances prêtes pour les testeurs Alpha ».

**Vérifier** affiche les relances les unes sous les autres, en entier, pour que vous puissiez toutes les lire en faisant défiler la page. **Envoyer**, **Modifier** et **Ignorer** s’affichent pour la relance sélectionnée. Au clavier, j et k (ou les flèches) permettent de passer d’une relance à l’autre. Entrée envoie la relance, e la modifie, s l’ignore (appuyez de nouveau pour annuler), x la coche ou la décoche, et c permet de demander des modifications. **Envoyer tous les éléments cochés** envoie les relances qui sont encore cochées.

Pendant l’envoi, le bouton indique « Envoi… ». Fermer la fenêtre de vérification n’interrompt pas l’envoi : vous voyez toujours « 1 relance en cours d’envoi » ou la raison pour laquelle elle n’a pas été envoyée.

Chaque relance est accompagnée de son brouillon. Si un brouillon ne peut pas être rédigé, le message indique ce qu’il faut d’abord (« Aucun brouillon. Information requise : le destinataire. ») et il n’est pas coché. **Rédiger** permet tout de même de demander le brouillon. Si un brouillon a plusieurs destinataires possibles, le message indique « Destinataire : à choisir lors de l’envoi », et **Envoyer** vous demande de faire un choix.

**Ignorer** décoche un brouillon et le déplace en bas de la liste, où il est marqué comme ignoré avec l’option **Annuler**. Il est définitivement ignoré à la fermeture de la fenêtre de vérification. Vous pouvez rétablir une relance ignorée avec **Récupérer**, dans les relances du projet ou dans la tâche correspondante sous Fait, tant qu’aucune relance plus récente n’a été créée. La relance d’un projet seul est une tâche normale.

**Demander des modifications…** réécrit tous les brouillons cochés, ou uniquement celui sélectionné, selon vos instructions. Rien n’est envoyé et **Annuler la modification** restaure le texte précédent. Tant que le champ de saisie est ouvert ou qu’une réécriture est en cours, aucun envoi n’est possible. Tout brouillon modifié est de nouveau affiché avant l’envoi.

Lorsque plusieurs relances sont envoyées à la suite, y compris avec l’option Envoyer sans demander, chaque boîte mail en envoie une toutes les 30 à 45 secondes. La tâche indique la progression : « Envoi de 3 sur 8… ». **Arrêter l’envoi** interrompt les envois suivants. La relance déjà en cours d’envoi est envoyée, et les autres redeviennent des brouillons à envoyer plus tard (« Envoi interrompu. 1 envoyé, 11 conservés en brouillon. »).

## E-mails envoyés avant que votre Machine ne les lise

Les e-mails envoyés depuis une autre application avant que votre Machine lise cette boîte mail sont également pris en compte. Votre Machine lit la conversation elle-même ou, si ce n’est pas possible, les e-mails précédents cités dans votre dernier message. Ainsi, trois e-mails sans réponse comptent comme trois, et le délai « Sans réponse depuis » commence à partir du premier. Si le nombre maximal est déjà atteint, aucun autre brouillon n’est créé.

## Quand les relances s’arrêtent

Les relances s’arrêtent en cas de réponse, lorsque le projet est gagné, perdu, archivé ou déplacé vers une étape fermée, ainsi que lorsque vous mettez une relance en attente ou l’ignorez. Avant de rédiger une relance, votre Machine vérifie si de nouveaux messages ont été envoyés dans la conversation, afin de ne pas relancer une personne qui a déjà répondu ailleurs.

Une relance est également clôturée si quelqu’un a déjà répondu dans la même conversation. Une relance d’un autre projet n’est jamais prise en compte. Si votre Machine estime qu’une relance est inutile pour une autre raison, la tâche reste ouverte et explique pourquoi. C’est à vous de décider.

**Mettre en pause** dans **Relances…** suspend les relances d’un tableau ou d’un projet sans les désactiver. Aucun brouillon n’est rédigé ni envoyé, aucun cycle ne se termine et les tâches de relance ouvertes restent ouvertes. Choisissez un jour de reprise ou sélectionnez **Reprendre** quand vous êtes prêt. Le délai reprend là où il s’était arrêté et les relances échues sont traitées une par une. Le statut **En pause** s’affiche entre-temps. Vos autres messages continuent d’être envoyés.

Après la dernière relance sans réponse, le projet affiche « Aucune réponse après 3 relances » et passe à « Au point mort ou refusé » si cette option est activée. Si les relances sont arrêtées avant tout envoi, le message « Relances arrêtées » s’affiche et le projet reste dans son étape.

Si l’e-mail a été rejeté et que la personne a une autre adresse, la relance lui est envoyée à cette adresse (« Adresse rejetée, envoi à <address> »). Si l’adresse d’un brouillon est rejetée avant son envoi, celui-ci est mis en attente avec le message « Non envoyé : adresse <address> rejetée », puis déplacé vers l’autre adresse de la personne pour attendre que vous sélectionniez Envoyer.

Un nouvel envoi peut aussi indiquer quelle adresse utiliser. Si, depuis la même boîte mail, vous avez envoyé le même objet et le même texte à une seule autre adresse au cours des sept derniers jours, et que les deux e-mails sont dans la relance, le fil du nouvel envoi est utilisé. Si une relance attendait que vous choisissiez une adresse, le brouillon est préparé à nouveau dès que l’adresse est connue.

Si la personne n’a pas d’autre adresse, les relances passent à LinkedIn ou WhatsApp lorsque cette option est autorisée et que vous y échangez avec elle. Sinon, elles s’arrêtent avec le message « E-mail rejeté ». Si le projet est important, une tâche vous demande de trouver une nouvelle adresse.

## Où voir les relances

L’en-tête du tableau indique « Relances activées, prochaine relance jeu. ». Un projet du tableau affiche sa prochaine relance ou indique qu’une relance est prête. La page du projet répertorie les relances envoyées, y compris celles envoyées automatiquement.

Les relances sont mises en attente lorsque votre Machine est occupée ou proche de sa limite d’utilisation, puis elles reprennent plus tard. Avec l’IA incluse, elles partagent le quota mensuel de rédaction avec les tâches préparées à l’avance. Elles ne l’épuisent donc jamais. Sur un tableau partagé, seule la Machine de la personne propriétaire du projet effectue les relances.
