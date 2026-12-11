# Hébergement artcadres.lu — où est quoi

Mis en ligne le 11/12/2026. Ancien site WordPress remplacé par le site statique de ce repo.

## Accès

| Quoi | Où |
|---|---|
| cPanel o2switch | https://pointage.o2switch.net:2083 (compte cPanel `sc7boky8388`, identifiants chez Guillaume) |
| Espace client o2switch (factures, contrat) | https://clients.o2switch.fr : **le contrat est sur le compte de Wilfried / Kathia**, pas sur le compte client de Guillaume (0 service) |
| Serveur | `pointage.o2switch.net`, IP `109.234.162.35` |
| Code source | GitHub `guilllll/artcadres-luxembourg` (privé) |
| Version publiée | GitHub `guilllll/artcadres-preview`, branche **`production`** (ce que le serveur télécharge) |
| Préprod | https://guilllll.github.io/artcadres-preview/ (branche `main`) |

## Organisation sur le serveur (`/home/sc7boky8388/`)

| Dossier | Contenu |
|---|---|
| `artcadres.lu/` | **Le site en ligne** (dossier racine des domaines artcadres.lu **et** artcadres.com) |
| `artcadres.lu/.htaccess` | HTTPS forcé, www et artcadres.com → https://artcadres.lu, redirections 301 des anciennes pages WordPress, cache |
| `artcadres.lu/.well-known/` | Certificat HTTPS (Let's Encrypt, renouvelé automatiquement). **Ne pas supprimer** |
| `mail/` | **Boîtes e-mail @artcadres.lu. Ne jamais toucher** |
| `sauvegarde-wordpress-20261211-1326/` | Sauvegarde de l'ancien WordPress : `base-wordpress.sql` (34 Mo) + `fichiers-wordpress.tar.gz` (763 Mo). Hors web |
| `ancien-site-wordpress-20261211-1326/` | Ancien WordPress tel quel (déplacé, pas supprimé). La base MySQL WordPress est toujours là |
| `artcadres.com/`, `public_html/` | Anciens dossiers, non utilisés par les domaines |
| `mise-en-ligne.sh`, `mel.sh`, `mise-en-ligne.log` | Script de la mise en ligne initiale (ne pas relancer : il s'arrête de lui-même) |

DNS : gérés chez o2switch (`ns1/ns2.o2switch.net`). MX = artcadres.lu (même serveur). **Rien n'a été changé côté DNS.**

## Mettre à jour le site

1. Modifier `build.py` / `styles.css` / `script.js` dans ce repo, puis `python3 build.py` (SITE_URL = https://artcadres.lu).
2. Publier la branche `production` de `artcadres-preview` (fichiers du site uniquement + `htaccess-production.txt` renommé `.htaccess`, sans `.md`, `.py`, `contenu/`, `luxe.html`).
3. cPanel → Terminal, coller :

```bash
cd ~ && rm -rf site-tmp && mkdir site-tmp && curl -fsSL -o site-tmp/s.zip https://github.com/guilllll/artcadres-preview/archive/refs/heads/production.zip && unzip -q site-tmp/s.zip -d site-tmp && cp -a site-tmp/artcadres-preview-production/. artcadres.lu/ && rm -rf site-tmp && echo "Site mis à jour"
```

Le Terminal web n'accepte pas la saisie automatique : la commande doit être collée à la main.

## Revenir à l'ancien WordPress (urgence)

```bash
cd ~ && mkdir -p site-statique-retire && mv artcadres.lu/* site-statique-retire/ ; cp -a ancien-site-wordpress-20261211-1326/. artcadres.lu/
```

(`.well-known` reste en place, la base WordPress n'a jamais bougé.)

## Reste à faire

- [ ] cal.com : compte avec l'adresse de Kathia → `CAL_LINK` dans `build.py` → rebuild → mise à jour
- [ ] Google Search Console : accès (Wilfried) ou nouvelle propriété artcadres.lu, envoyer `sitemap.xml`
- [ ] Google Analytics `G-TKPV3NNK46` : accès admin (Wilfried), vérifier que les visites remontent
- [ ] Résilier les abonnements de l'ancien site (Axeptio, extensions WordPress payantes)
- [ ] Configurateur Nielsen : compte « Art'Cadres Luxembourg » (aujourd'hui compte Maison Neumann)
- [ ] Mentions légales : RCS + forme juridique
- [ ] Dans 3 mois, si tout va bien : supprimer `ancien-site-wordpress-*` (garder la sauvegarde)
