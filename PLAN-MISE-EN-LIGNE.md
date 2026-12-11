# Mise en ligne artcadres.lu — plan

État vérifié le 11/12/2026 (dig + curl) :

| Élément | Où | Conséquence |
|---|---|---|
| Nom de domaine (DNS) | o2switch (`ns1/ns2.o2switch.net`) | **Rien à changer côté DNS** |
| Site (WordPress) | o2switch, serveur `109.234.162.35` | On remplace juste les fichiers |
| E-mails `@artcadres.lu` | même serveur (MX = artcadres.lu) | **Non touchés** tant qu'on ne modifie que `public_html` |
| HTTPS | déjà actif (Let's Encrypt / AutoSSL) | Rien à faire, juste vérifier |

Conclusion : pas de migration, pas de DNS. On sauvegarde l'ancien site sur le serveur, on dépose le nouveau dans `public_html`, on vérifie. **~20–30 min.**

Ne PAS utiliser `deploy-o2switch.sh` tel quel : il fait `mirror --delete` (efface tout `public_html`, y compris `.well-known` du certificat).

---

## 1. Sauvegarde de l'ancien site (sur le serveur, ~5 min)

Dans cPanel → **Terminal** :

```bash
cd ~
mkdir -p sauvegarde-wordpress-2026-12
cd public_html
wp db export ~/sauvegarde-wordpress-2026-12/base-wordpress.sql   # base de données
cd ~
tar czf sauvegarde-wordpress-2026-12/fichiers-wordpress.tar.gz public_html   # tous les fichiers
ls -lh sauvegarde-wordpress-2026-12
```

- Le dossier `~/sauvegarde-wordpress-2026-12` est **hors de `public_html`** : il reste sur le serveur mais n'est pas visible sur le web.
- La base MySQL WordPress n'est **pas supprimée** : on n'y touche pas.
- Filet de sécurité en plus : **JetBackup 5** (sauvegardes automatiques o2switch, restauration en un clic).

Si `wp` (WP-CLI) ne répond pas : phpMyAdmin → la base → Exporter → enregistrer le `.sql`, puis le déposer dans le même dossier via le Gestionnaire de fichiers.

## 2. Vider `public_html` en déplaçant (pas en supprimant)

```bash
cd ~
mkdir ancien-site-wordpress
shopt -s dotglob
for f in public_html/*; do [ "$(basename "$f")" = ".well-known" ] || mv "$f" ancien-site-wordpress/; done
ls -la public_html   # ne doit rester que .well-known
```

Retour arrière possible à tout moment : on remet le contenu de `ancien-site-wordpress/` dans `public_html`.

## 3. Préparer le nouveau site (moi, en local)

- Build avec la vraie adresse : `SITE_URL = "https://artcadres.lu"` dans `build.py` → canonical, sitemap, JSON-LD, partage, et **indexation Google réactivée** (le `noindex` saute tout seul hors github.io).
- `.htaccess` = `htaccess-production.txt` : HTTPS forcé, `www` → sans www, **redirections 301 de toutes les anciennes pages WordPress** (services, contact, galerie, blog, articles 2021, boutique…), cache navigateur.
- Archive propre `artcadres-site.zip` : seulement les fichiers du site (html, css, js, assets, sitemap, robots, llms.txt, favicons, .htaccess). Pas de `.md`, `.py`, `contenu/`, `.claude`, `.cursor`, `package.json`, scripts.

## 4. Mettre en ligne (~5 min)

**Option A (recommandée)** : cPanel → **Comptes FTP** → créer `deploy@artcadres.lu` limité à `public_html` → me donner identifiant + mot de passe. Je dépose le site d'une commande, et les futures mises à jour aussi.

**Option B** : cPanel → Gestionnaire de fichiers → `public_html` → Charger `artcadres-site.zip` → clic droit → Extraire → supprimer le zip.

## 5. Vérifications (moi, ~5 min)

- [ ] https://artcadres.lu et les 17 pages en 200, rendu PC + mobile
- [ ] http:// et www. redirigent vers https://artcadres.lu
- [ ] les anciennes URL (ex. `/nos-services/encadrement-sur-mesure/`, `/contact/`, `/blog/`) font une 301 vers la bonne page
- [ ] cadenas HTTPS valide (cPanel → SSL/TLS Status)
- [ ] **e-mails** : envoyer et recevoir un mail de test sur l'adresse de Kathia (rien n'a dû bouger)
- [ ] bannière cookies, Google Analytics après « Accepter », carte, configurateur

## 6. Après la mise en ligne

| À faire | Qui | Temps |
|---|---|---|
| **cal.com** : créer le compte (adresse de Kathia, synchro agenda), me donner le lien → je mets `CAL_LINK`, rebuild, upload | toi / Kathia + moi | 10 min |
| Google **Search Console** : ajouter artcadres.lu (vérif par fichier ou enregistrement TXT dans l'Éditeur de zone), envoyer `sitemap.xml` | moi avec accès | 5 min |
| **Google Analytics** : dans le flux de données GA4 `G-TKPV3NNK46`, vérifier l'URL `https://artcadres.lu` (accès admin à demander à Wilfried) | Wilfried / moi | 5 min |
| **Configurateur Nielsen** : compte actuel = Maison Neumann (NEUMANN57) → demander un compte « Art'Cadres Luxembourg » à Nielsen | Kathia | — |
| **Mentions légales** : RCS + forme juridique | Kathia | — |
| **Abonnements WordPress** à résilier : Axeptio, extensions payantes (Divi, Mega Menu Pro, Brevo…) | Wilfried / Kathia | — |
| Désactiver la préprod GitHub Pages (ou la laisser en noindex) | moi | 1 min |
| Après ~3 mois sans souci : supprimer `ancien-site-wordpress/` et la base WordPress | — | — |

## Ce qui pourrait mal tourner, et la parade

- **Mail coupé** : impossible tant qu'on ne touche ni au DNS ni à la zone MX. On ne change que des fichiers dans `public_html`.
- **Ancienne page qui fait 404** : ajouter une ligne `RedirectMatch` dans `.htaccess`.
- **Besoin de revenir à WordPress** : remettre `ancien-site-wordpress/*` dans `public_html` (2 min), la base n'a jamais bougé.
