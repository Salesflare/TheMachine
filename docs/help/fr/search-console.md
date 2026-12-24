---
title: Google Search Console
area: connections
summary: Suivez les performances de vos sites dans Google Search grâce à Google Search Console. L’intégration ne fait que lire les données.
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py
site: Connect, Remove
translated: 3ff6a905d09eff8b
---
## Données consultées

Pour chaque site que vous suivez : les clics, les impressions, le taux de clics et la position moyenne par jour. Les 30 derniers jours au moment de la connexion, puis chaque nouvelle journée. Google met deux ou trois jours à stabiliser les données d’une journée. Les chiffres les plus récents datent donc de quelques jours.

Chaque nouvelle journée actualise aussi un aperçu des 28 derniers jours : leur comparaison avec les 28 jours précédents, vos principales recherches et pages, ainsi que celles qui ont clairement gagné ou perdu des clics. Google exclut les recherches peu fréquentes, le total des recherches est donc inférieur au total des clics.

Posez des questions sur ces chiffres dans le chat ou retrouvez-les dans Recherche. Ils ne créent jamais de tâches.

## Fonctionnalités

Rien dans Search Console. L’intégration ne fait que lire les données et ne modifie jamais vos sites, vos sitemaps ni vos utilisateurs.

## Autorisations demandées

L’autorisation de consulter les données de Search Console sur le compte Google de votre choix. Il s’agit d’une connexion distincte : les services déjà utilisés avec ce compte ici, comme la messagerie et l’agenda, ne changent pas.

L’intégration fonctionne sur une Machine installée sur votre propre ordinateur, si Gmail ou Google Agenda y est connecté avec votre propre application Google. Elle n’est pas encore proposée sur les Machines que nous hébergeons.

## Connecter l’intégration

1. Dans le tableau de bord : **Connexions**, **Statistiques**, Google Search Console. Sur votre ordinateur, `assistant connect search_console` permet de faire la même chose.
2. Gardez **Travail** (ou choisissez **Perso**), puis appuyez sur **Connecter**.
3. Choisissez le compte Google avec lequel vous ouvrez Search Console, puis autorisez l’accès sur la page de Google.
4. Choisissez vos sites. Si Search Console contient un domaine entier, ses adresses distinctes en font partie et ne sont pas répertoriées.

Si un message indique que l’API Search Console est désactivée dans votre projet Google Cloud, appuyez sur **Ouvrir Google Cloud**. Connectez-vous avec le compte qui a créé votre application Google, appuyez sur **Activer**, attendez une minute, puis appuyez sur **Réessayer**. Si Google met fin à la connexion par la suite, Search Console vous demandera de vous reconnecter dans **Connexions**.

Pour suivre d’autres sites, ouvrez Search Console dans **Connexions**, appuyez sur **Détails**, puis sur **Reconnecter**.

## Supprimer l’intégration

Dans le tableau de bord : **Connexions**, ouvrez Search Console, appuyez sur **Détails**, puis sur **Déconnecter**. La connexion est supprimée de votre Machine. Les données déjà importées restent.
