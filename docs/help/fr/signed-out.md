---
title: Déconnecté d’un site
area: troubleshooting
summary: LinkedIn ou X a déconnecté votre Machine. Reconnectez-la, ponctuellement ou pour de bon.
covers:
code: browser_login.py, machine/setup/login_import.py, dashboard.html, dashboard/connections-signin.js, dashboard/connections-logins.js, dashboard/connections-login-import.js
order: 2
translated: 3b7fe95c562e7017
---
Les sites comme LinkedIn et X sont consultés dans le navigateur de votre Machine. Il arrive qu’un site la déconnecte.

## Se reconnecter

**Connexions** et le haut de vos tâches indiquent que vous êtes déconnecté. Appuyez sur **Connectez-vous ici**, puis connectez-vous dans une petite fenêtre sur le tableau de bord.

Cochez **Enregistrer pour la prochaine fois** pour vous reconnecter en un clic si cela se reproduit. Le mot de passe reste chiffré sur votre Machine, et l’IA n’y a jamais accès. Si vous avez plusieurs comptes sur un même site, **Enregistrer sous** permet de nommer celui-ci (Travail, Personnel). La fenêtre vous demande lequel utiliser si la tâche ne le précise pas.

## Mots de passe et codes

Saisissez vous-même vos mots de passe. Vous devez aussi saisir vous-même les codes de validation en deux étapes.

Vos identifiants enregistrés se trouvent sous **Connexions**, **Connexions aux sites**. **Oublier** en supprime un. **Importer** permet de les importer depuis un gestionnaire de mots de passe, via sa page d’export dans le navigateur de votre Machine ou depuis un fichier d’export.

## Si le site refuse la connexion ou demande une vérification anti-robot

LinkedIn, X et les sites qui utilisent la vérification Cloudflare refusent souvent les connexions depuis un navigateur dans le cloud. Sur une Machine hébergée, l’écran de connexion affiche alors **Se connecter depuis votre connexion à domicile**. Cette option ouvre la page de configuration, où le navigateur de votre Machine peut passer par votre connexion Internet à domicile avec Tailscale, ou par votre propre proxy. Reconnectez-vous ensuite.

Sur votre propre ordinateur, vous n’en avez pas besoin : son navigateur est déjà chez vous.
