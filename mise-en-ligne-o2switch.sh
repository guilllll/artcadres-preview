#!/bin/bash
# Mise en ligne artcadres.lu sur o2switch, à coller dans cPanel > Terminal.
# 1) sauvegarde l'ancien WordPress (base + fichiers) dans ~/sauvegarde-wordpress-DATE (hors web)
# 2) déplace l'ancien site dans ~/ancien-site-wordpress-DATE (rien n'est supprimé, la base reste intacte)
# 3) télécharge le nouveau site depuis GitHub et l'installe dans ~/artcadres.lu (dossier du domaine)
# S'arrête à la moindre erreur AVANT de toucher au site en ligne. Les e-mails ne sont jamais concernés.
set -euo pipefail
cd ~
D=$(date +%Y%m%d-%H%M)
B=~/sauvegarde-wordpress-$D
A=~/ancien-site-wordpress-$D

[ -f artcadres.lu/wp-config.php ] || { echo "STOP : wp-config.php introuvable dans artcadres.lu"; exit 1; }
mkdir -p "$B" "$A"

echo "== 1/4 Sauvegarde de la base WordPress"
( cd artcadres.lu && wp db export "$B/base-wordpress.sql" --quiet )
[ -s "$B/base-wordpress.sql" ] || { echo "STOP : export de la base vide"; exit 1; }

echo "== 2/4 Sauvegarde des fichiers"
tar czf "$B/fichiers-wordpress.tar.gz" artcadres.lu
tar tzf "$B/fichiers-wordpress.tar.gz" >/dev/null

echo "== 3/4 Téléchargement du nouveau site"
rm -rf ~/site-tmp && mkdir ~/site-tmp
curl -fsSL -o ~/site-tmp/site.zip https://github.com/guilllll/artcadres-preview/archive/refs/heads/production.zip
unzip -q ~/site-tmp/site.zip -d ~/site-tmp
SRC=$(find ~/site-tmp -maxdepth 1 -type d -name 'artcadres-preview-*' | head -1)
[ -f "$SRC/index.html" ] && [ -f "$SRC/.htaccess" ] || { echo "STOP : archive du nouveau site incomplète"; exit 1; }

echo "== 4/4 Remplacement du site (l'ancien est déplacé, pas supprimé)"
shopt -s dotglob
for f in artcadres.lu/*; do
  case "$(basename "$f")" in .well-known|cgi-bin) continue;; esac; mv "$f" "$A/"
done
cp -a "$SRC/." artcadres.lu/
rm -rf ~/site-tmp

echo
echo "OK. Sauvegarde : $B"; du -sh "$B"/*
echo "Ancien site déplacé dans : $A"
echo "Nouveau site : $(ls artcadres.lu | wc -l) éléments dans artcadres.lu"
echo "Retour arrière si besoin :  rm -rf ~/artcadres.lu/* && cp -a $A/. ~/artcadres.lu/"
