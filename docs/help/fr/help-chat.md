---
title: Poser une question à l’aide
area: getting-started
summary: Découvrez le fonctionnement de The Machine. Les réponses s’appuient sur ces pages d’aide et incluent des liens.
covers: help-chat
code: machine/help/chat.py, dashboard.html
order: 6
translated: 8ba93ec7f185498e
---
Cliquez sur **Aide** en bas de la barre latérale, au-dessus de **Paramètres**, puis posez votre question avec vos propres mots, par exemple : « Comment mettre une tâche en attente ? » Appuyez sur Entrée pour envoyer votre question, ou sur Maj+Entrée pour ajouter une ligne. L’aide répond dans la langue de votre application ou dans celle que vous utilisez pour écrire. Les liens vers les pages d’aide s’ouvrent directement dans le panneau, dans cette langue. **Aide sur cette page**, sous la zone de message, ouvre la page d’aide correspondant à ce qui s’affiche à l’écran.

## D’où viennent les réponses

L’aide consulte les pages qui correspondent à votre question, puis le code de l’application pour ce qu’elles ne couvrent pas. Si les résultats portent sur autre chose, elle relance la recherche avec d’autres mots. Chaque réponse contient des liens vers les pages consultées.

Elle utilise le modèle de votre Machine pour créer un chat court et séparé. Sous la zone de message, vous pouvez choisir un autre modèle ou niveau de réflexion pour ce chat d’aide (voir [Modèle](model.md)). Seuls votre question et les pages correspondantes sont transmis : aucun de vos messages, contacts ou paramètres.

Elle adapte ses réponses à votre niveau : des mots simples pour la plupart des personnes, et plus de détails si vos questions sont techniques. Elle estime votre niveau à partir de votre configuration, de votre rôle et de votre façon de poser vos questions. Seule cette estimation est transmise.

Elle commence par vous indiquer ce que The Machine sait déjà faire et ne suggère une compétence que si aucune fonction intégrée ne convient. Voir [Personnalisez votre Machine](personalize.md).

## Ce que l’équipe voit

Pour améliorer l’aide, votre Machine compte quelques mots qui indiquent le sujet de chaque question, comme « mettre une tâche en attente ». Jamais votre question ni la réponse, et aucun nom, adresse ou numéro : uniquement des mots provenant de ces pages d’aide. Une fois par jour, les comptes sont envoyés à l’équipe The Machine, sans être associés à votre compte.

Pour désactiver cette option, désactivez **Partager ce qu’on demande à l’aide** dans **Paramètres**, **Sécurité**, sous **L’équipe The Machine**, ou choisissez le niveau de sécurité **Prudent** ([niveaux de sécurité](security-levels.md)). Cette option nécessite [The Machine Network](/network). Les données qui n’ont pas encore été envoyées sont supprimées.

## Ce qu’elle ne peut pas faire

L’aide répond à vos questions. Elle ne peut pas consulter vos données et ne modifie rien : elle vous indique où cliquer.

Si votre description évoque un problème plutôt qu’une question sur la marche à suivre, la réponse se termine par **Signaler ce bug**. Ce bouton ouvre **Signaler un bug** avec un bref récapitulatif de ce que vous avez fait, de ce à quoi vous vous attendiez et de ce qui s’est passé. L’option d’envoi d’un rapport au support est déjà cochée. Vous pouvez tout modifier. Rien n’est envoyé avant que vous appuyiez sur **Envoyer**.

**Signaler un bug** est aussi disponible dans son propre onglet du même panneau. Voir [Contacter le support](get-support.md#report-a-bug).
