# Retours Kathia du 30 oct. 2026 — plan d'exécution

Source : messages WhatsApp de Kathia (30/10/2026, 18 h 14 à 18 h 45) transmis le 29/11/2026.
Référence externe : https://maisonneumann.com/ (son autre boutique). Tout ce qu'on y reprend est **réécrit dans le style Art'Cadres** (tokens `DESIGN.md`, composants existants), jamais copié tel quel.

Règles projet inchangées : `AGENTS.md`, `DESIGN.md`, `QA-UI.md`. Copy « nous », jamais « on », pas de tiret cadratin. Orange = Contact / rendez-vous.
Tout le HTML est généré par `python3 build.py` : **on n'édite jamais les .html à la main**. Les sources des pages légales sont dans `contenu/`.

## Règle de confidentialité (prioritaire)

Tout est fabriqué à Metz, mais **on ne le dit pas**, et on ne dit plus que l'atelier est à Hollerich.
- Hollerich = l'adresse de la **boutique** (accueil, conseil, échantillons, retrait). Garder l'adresse, les horaires, la carte.
- Interdit : « atelier de Hollerich », « atelier à Hollerich », « réalisé(s) à Hollerich », « fabrication à l'atelier de Hollerich », « l'atelier est à Hollerich ».
- Autorisé : « notre atelier » sans lieu, « à la boutique », « notre boutique de Hollerich », « à Hollerich » pour un rendez-vous / un retrait.
- Ne jamais écrire « Metz » comme lieu de fabrication. Metz reste permis pour l'histoire (1972) et la référence Maison Heler, Metz.

## Liste des retours

| # | Retour (mots de Kathia) | Où | Ce qu'on fait |
|---|---|---|---|
| R1 | « Dans nos techniques signature : visuel des cadres à mettre en entier » | `encadrement-sur-mesure.html`, `tech_cards` + `.tech-card__img` | Image en `object-fit: contain` sur un fond passe-partout : le cadre entier est visible, rien n'est rogné. Hauteurs alignées sur la rangée. |
| R2 | « Enlever atelier à Hollerich (tout est fait à Metz mais je ne le dis pas) » | tout le site (texte, alt, JSON-LD, meta, llms.txt) | Voir règle de confidentialité. Grep final : `grep -ri "atelier.\{0,20\}hollerich\|hollerich.\{0,20\}atelier"` = 0 hors fichiers .md. |
| R3 | « Enlever SODIKART dans les références nommées » | `REF_LOGOS`, `INST_CASES`, texte `#conf`, « Sept références » | Supprimer partout (logo, carte, texte). Recompter (« Six références »). Bande logos : 6 tuiles, grille 3 colonnes desktop, pas de case vide. |
| R4 | « Rubrique galerie avec : nos réalisations (avec photos), expo-vente (avec photos) » | `notre-galerie.html` | Page en deux rubriques ancrées `#realisations` et `#expo-vente`, chacune avec intro + grille photo. Liens depuis l'accueil (Espace d'exposition → `#expo-vente`). |
| R5 | « Rubrique tirage photo (regarde le site Maison Neumann) » | nouvelle page `tirage-photo.html` | Petits formats (10×15 à 20×30, papier glacé), grands formats (15×20 à 90×120, traceur Epson, papier satiné 260 g, Hahnemühle Photo Rag Baryta 315 g sur devis), dépôt clé USB / carte SD / téléphone / envoi en ligne. Photos MN. Pas de grille de prix (prix français de Metz) : « tarifs à la boutique ». |
| R6 | « Nos partenaires : Larson-Juhl, Nielsen, Cinabre Gallery Paris » | `notre-histoire.html#partenaires` | Remplace l'ancien bloc (Nielsen + réseau « Ils nous recommandent », qui est le réseau de Maison Neumann). Trois partenaires, un même composant. |
| R7 | « Prendre rendez-vous : un vrai calendrier avec prise de rendez-vous ? » + consigne : brancher cal.com, au style du site, compte branché après | `contact.html#rdv`, tous les CTA « Prendre rendez-vous » | Embed cal.com inline officiel (`embed.js`), couleur marque `#c15715`, thème clair, Manrope hérité. Une seule constante `CAL_LINK` dans `build.py`. Tant qu'elle est vide : carte d'attente propre (tél/e-mail). Tous les CTA rendez-vous pointent vers `contact.html#rdv`. |
| R8 | « Dire qu'il y a un parking à 50 m » | contact (infos + zone), FAQ accueil (rendez-vous, adresse), aside FAQ, carte rdv | Phrase unique : « Parking à 50 m de la boutique. » |
| R9 | « Dire que je peux me déplacer à domicile pour tout conseil et installation » | contact, FAQ accueil (nouvelle question), carte rdv, page cimaises, grands formats | « Kathia se déplace à domicile pour vous conseiller et pour installer vos œuvres. » |
| R10 | « Il manque une rubrique cimaises (voir Maison Neumann) » | nouvelle page `cimaises.html` | Systèmes d'accrochage STAS : mur ou plafond, quasi invisibles, éclairage intégré possible, pose à domicile, devis. Photos MN. |
| R11 | Captures d'écran de la galerie, légendes à remplacer (18 h 36 à 18 h 43) | `notre-galerie.html` (REAL_ITEMS / EXPO_ITEMS), teaser accueil | gal-15 « Tirage photo et encadrement passe-partout avec verre True Color protection UV » ; gal-10 « Galerie privée : caisse américaine, tous styles, tous budgets » (passe en Réalisations) ; gal-04 « Inspiration aquarelle » ; gal-22 « Sérigraphie limitée » ; gal-19 « Souvenirs de voyage : batik, œuvre sur tissu ». |

## Navigation

Le menu déroulant « Encadrement » devient « Services » : Encadrement sur mesure, Encadrement standard, Tirage photo, Cimaises. Footer « Nos prestations » : ajouter Tirage photo et Cimaises. `CRUMBS`, `sitemap.xml`, `llms.txt` : ajouter les deux pages. Tuile « Tirage photo » de la mosaïque accueil → `tirage-photo.html`.

## Design system (retour de l'utilisateur)

« Des lignes grises en opacité au milieu de rien, des espacements différents entre sections, des tailles de texte différentes. »
1. **Filets** : supprimer les `border-top` décoratifs qui flottent entre deux blocs d'une même section (`#acc .p-services`, `#acc .metier`, `#acc .p-cta--rich`, `.p-list`, `.p-list-block`, `#partenaires`, `.brandfeat`, etc.). On garde seulement les filets qui structurent un composant (lignes de liste, FAQ, tableau, header).
2. **Espacements** : une section = `--space-section` haut et bas. Entre deux blocs d'une section = `--space-block`. Titre de section → contenu = `--s5`. Pas de valeur en dur (`clamp(48px,6vw,80px)`, `26px`, `22px`…).
3. **Titres** : tous les H2 de section en `--t-h2` (supprimer les surcharges `#conf`, `#gf`, `#avis`, `.p-story h2`, `#acc .p-story h2`). H3 en `--t-h3`. Corps : 16 px, lead 17 px, notes 13–14 px.
4. Mettre `DESIGN.md` à jour si une règle change.

## Vérification (avant toute livraison)

- `python3 build.py` sans erreur, aucun lien interne cassé, aucune image 404, aucune erreur console.
- Captures Playwright 1440×900 et 390×844 de chaque page touchée (pleine page).
- Trois vérificateurs indépendants et hostiles : (a) contenu / retours Kathia, (b) design system et UX desktop, (c) mobile et bugs. On boucle tant qu'un vérificateur bloque.
- Puis commit, `git push origin main` et `git push preview main`.

## Suivi du 30/11/2026
- Techniques signature : photos d'origine non recadrées (mail « Nos techniciens signatures », dossier ArtCadres-refs), cadres entiers.
- Tableau de Paris (gal-20) retiré de l'expo-vente : pas en vente.
- Logos officiels : Larson-Juhl (larsonjuhl.eu) et Cinabre Gallery (cinabre.com). Cinabre = objets d'art et luminaires en bronze, Paris.
- Mentions légales réécrites en droit luxembourgeois (RGPD, CNPD). Reste à fournir : numéro RCS / forme juridique. CGV : droit luxembourgeois.
