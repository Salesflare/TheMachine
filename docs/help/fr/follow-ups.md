---
title: Relances
area: graph
summary: Relancez automatiquement les personnes qui ne répondent pas, pour tout un tableau ou un seul projet. Une confirmation est demandée par défaut.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 301c311d3f9dd558
---
Quand une personne sur un tableau cesse de répondre, votre Machine rédige une relance à votre place, dans votre ton et dans la même conversation. La fonctionnalité est désactivée jusqu’à ce que vous l’activiez. Quand l’une de vos compétences correspond au tableau, les brouillons en tiennent compte, y compris pour l’ordre des éléments dans l’e-mail.

## Activer les relances

Sur un tableau, sélectionnez **⋯**, puis **Relances…**, et cochez **Relancer sans réponse**. Cela s’applique à tous les projets du tableau. Vous pouvez aussi sélectionner **Relances désactivées** sous le nom du tableau, ou **Les relancer** dans une étape contenant des projets sans réponse depuis au moins 10 jours.

Pour un seul projet, sélectionnez **Relances…** dans son menu **⋯**, sur le tableau ou sur sa page. **Pour ce projet** permet de choisir **Activé**, **Désactivé** ou le paramètre du tableau. Le paramètre du projet prime sur celui du tableau.

## Paramètres

- Par défaut, attendez 3 à 7 jours sans réponse. Une relance est rédigée après le délai le plus court et envoyée au terme du délai le plus long, même si votre utilisation est limitée.
- **Seulement les jours de travail** : aucun brouillon n’est rédigé et aucun message n’est envoyé pendant vos jours de congé (selon **Paramètres** > **Notifications** > **Heures de travail**). Les relances prévues à ce moment attendent le prochain matin où vous travaillez. Activé pour Travail, désactivé pour Personnel.
- Par défaut, envoyez 1 à 3 relances. La fonctionnalité envoie toujours le nombre minimum et rédige des brouillons pour les autres. Quand votre Machine estime qu’il vaut mieux s’arrêter, le brouillon en explique la raison (« Votre Machine s’arrêterait ici : 9 e-mails sans réponse depuis août ») et n’est pas coché. Vous pouvez l’envoyer, l’ignorer ou sélectionner **Arrêter les relances ici**. Le nombre maximum ne sera jamais dépassé.
- **Étapes** : **Toutes les étapes ouvertes**, à l’exception de la dernière étape du tableau et de l’étape Au point mort ou refusé. **Personnaliser** permet d’activer ou de désactiver des étapes et de définir un délai spécifique pour chacune.
- **Canaux** : les canaux connectés qui permettent d’envoyer des messages. Une relance est envoyée sur le même canal que le dernier message. **Changer de canal sans réponse** permet d’essayer le prochain canal autorisé.
- **Déplacer vers « Au point mort ou refusé » après la dernière** : activé quand le tableau comporte cette étape.

## Demander confirmation ou envoyer automatiquement

**Me demander avant d’envoyer** est le paramètre par défaut : les brouillons attendent dans vos tâches. **Envoyer sans demander** autorise en permanence l’envoi pour ce tableau ou ce projet, dans les conversations en cours avec des personnes qui y participent déjà. Tout cas inhabituel ou échec, ainsi que les messages destinés à une nouvelle personne, attend toujours votre confirmation. Le niveau de prudence demande toujours une confirmation. Une relance n’est jamais envoyée deux fois.

Les relances ne vous envoient jamais de notification, ni par notification push ni par e-mail : les brouillons attendent dans votre liste et dans le récap du matin.

Juste avant l’envoi, la conversation est vérifiée une nouvelle fois. Si quelqu’un a écrit depuis la création du brouillon, celui-ci n’est pas envoyé : « Non envoyé : nouveau message dans la conversation ». La tâche affiche le message, son auteur et sa date, avec **La lire** et **Refaire pour ce message**. Cette dernière option demande un nouveau brouillon qui tient compte du message.

## Vérifier les relances

Les relances d’un tableau sont regroupées dans une seule tâche, jamais dans une tâche par e-mail. Pendant la rédaction des brouillons, le message « Rédaction de 3 relances… » s’affiche, puis « 8 relances prêtes pour les testeurs Alpha ».

**Vérifier** les affiche les unes sous les autres, chacune en entier, pour les lire en faisant défiler la page. **Envoyer**, **Modifier** et **Ignorer** s’affichent pour la relance en cours. Au clavier, les touches j et k (ou les flèches) permettent de passer d’une relance à l’autre. Entrée permet de l’envoyer, e de la modifier, s de l’ignorer (et de l’annuler), x de la cocher ou de la décocher, et c d’apporter des modifications. **Envoyer tous les éléments cochés** envoie ceux qui sont encore cochés.

Chaque relance est accompagnée de son brouillon. Quand il est impossible d’en rédiger un, la raison est indiquée (« Aucun brouillon. Information requise : le destinataire. ») et la relance n’est pas cochée. **Rédiger** permet de demander quand même un brouillon. Si un brouillon a plusieurs destinataires possibles, le message « Destinataire : à choisir lors de l’envoi » s’affiche et **Envoyer** vous demande de choisir.

**Ignorer** décoche un brouillon et le déplace en bas de la liste, avec la mention « Ignoré » et une option **Annuler**. Il est définitivement ignoré quand vous fermez la fenêtre de vérification. Vous pouvez rétablir une relance ignorée avec **Récupérer**, dans les relances du projet ou dans sa tâche, sous Fait, tant qu’aucune relance plus récente n’a été envoyée. La relance d’un projet seul est une tâche ordinaire.

**Demander des modifications…** réécrit tous les brouillons cochés, ou seulement celui en cours, selon vos instructions. Rien n’est envoyé et **Annuler la modification** restaure le texte précédent. Tant que le champ est ouvert ou qu’une réécriture est en cours, aucun message ne peut être envoyé. Un brouillon modifié s’affiche de nouveau avant son envoi.

Quand plusieurs relances sont envoyées à la suite, y compris avec Envoyer sans demander, chaque boîte aux lettres en envoie une toutes les 30 à 45 secondes. La tâche indique où en est l’envoi : « Envoi de la relance 3 sur 8… ». **Arrêter l’envoi** interrompt les suivantes. Celle déjà en cours d’envoi part quand même, et les autres sont remises en brouillon dans la fenêtre de vérification, pour être envoyées plus tard (« Envoi arrêté. 1 envoyé, 11 conservés en brouillon. »).

## E-mails envoyés avant la lecture par votre Machine

Les e-mails que vous avez envoyés depuis une autre application avant que votre Machine ne lise cette boîte aux lettres sont également pris en compte. Elle lit la conversation elle-même ou, si elle ne le peut pas, les e-mails précédents cités dans votre dernier message. Ainsi, trois e-mails sans réponse comptent comme trois, et le délai « Sans réponse depuis » est calculé à partir du premier. Si vous avez déjà atteint le maximum, aucun autre brouillon n’est rédigé.

## Quand les relances s’arrêtent

Les relances s’arrêtent quand la personne répond, quand le projet est gagné, perdu, archivé ou déplacé vers une étape fermée, et quand vous en mettez une en attente ou l’ignorez. Avant de rédiger un brouillon, votre Machine vérifie la conversation pour repérer tout nouveau message. Elle ne relance donc pas quelqu’un qui a déjà répondu ailleurs.

Une relance est aussi clôturée quand quelqu’un a déjà répondu dans cette même conversation. Une relance d’un autre projet n’est jamais prise en compte. Si votre Machine estime qu’une relance n’est pas nécessaire pour une autre raison, la tâche reste ouverte et en indique la raison : c’est à vous de décider.

L’option **Mettre en pause**, dans **Relances…**, suspend les relances pour un tableau ou un projet sans les désactiver. Aucun brouillon n’est rédigé ni envoyé, aucun cycle ne se termine et les tâches de relance ouvertes restent ouvertes. Choisissez une date de reprise ou sélectionnez **Reprendre** quand vous le souhaitez. Le délai reprend là où il en était et les relances arrivées à échéance sont envoyées une à une. Le statut **En pause** s’affiche entre-temps.

Après la dernière relance sans réponse, le projet affiche « Aucune réponse après 3 relances » et passe à l’étape Au point mort ou refusé si cette option est activée. Si les relances sont arrêtées avant tout envoi, le message « Relances arrêtées » s’affiche et le projet reste dans son étape.

Si l’e-mail de la personne n’a pas été distribué et qu’elle a une autre adresse, la relance y est envoyée (« Adresse non valide, nouvel envoi à <address> »). Si l’adresse d’un brouillon n’est plus valide avant l’envoi, celui-ci est suspendu : « Non envoyé : l’adresse <address> n’est pas valide ». La relance passe à son autre adresse et attend que vous l’envoyiez.

Si aucune autre adresse n’est disponible, les relances passent à LinkedIn ou WhatsApp lorsque ces canaux sont autorisés et que vous communiquez avec la personne sur l’un d’eux. Sinon, elles s’arrêtent avec le message « E-mail non distribué ». Si le projet est important, une tâche vous invite à trouver une nouvelle adresse.

## Où les voir

L’en-tête du tableau affiche « Relances activées, prochaine relance jeudi ». Un projet sur le tableau indique la date de sa prochaine relance ou signale qu’une relance est prête. La page du projet répertorie les relances envoyées, y compris celles envoyées automatiquement.

Les relances sont mises en attente quand votre Machine est occupée ou approche de sa limite d’utilisation, puis envoyées plus tard. Sur un tableau partagé, seule la Machine de la personne propriétaire du projet envoie des relances.
