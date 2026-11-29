# Design system — Art'Cadres Luxembourg

Source de vérité visuelle. Les tokens vivent dans `:root` de `styles.css`. Ne pas inventer de couleurs, rayons ou paddings hors de cette échelle.

**Lecture :** site artisan + B2B (Hollerich), langue éditoriale atelier, marque crème / enccre / orange. Variance 6, motion 4, densité 4. On préserve la palette. On n'introduit pas Tailwind ni une seconde accent color.

## 1. Atmosphere

Atelier lumineux, papier, bois, feuille d'or. Surfaces calmes, photos réelles, peu de cartes. L'orange n'apparaît que sur Contact, les accents (étoiles, soulignements, icônes), et **une exception** : le CTA « Accéder au configurateur » du bloc devis accueil (et le même CTA sur la page Standard). Le bouton hero « Composer votre cadre en ligne » reste contour.

## 2. Color

| Token | Hex | Role |
|---|---|---|
| `--bg` | `#fbf8f2` | Canvas page |
| `--bg2` | `#f4f0e9` | Bande alternée (`.section--alt`, réassurance, FAQ aside) |
| `--ink` | `#191919` | Texte, logo, header |
| `--muted` | `#585652` | Corps secondaire, notes |
| `--accent` | `#c15715` | Contact, étoiles, icônes, liens actifs |
| `--mat` | `#ffffff` | Carton d'un cadre photo |
| `--line` | `color-mix(in srgb, var(--ink) 12%, transparent)` | Filets 1 px |
| `--shadow` | `0 24px 60px -34px color-mix(in srgb, var(--ink) 40%, transparent)` | Cadres photo |
| `--shade` | `#191919` | Encre fixe pour ombres et voiles (ne s'inverse pas en thème sombre) |

Aucun hex d'encre en dur (`#2c1f17xx`) : filets = `var(--line)`, autres transparences = `color-mix(in srgb, var(--ink) N%, transparent)`, ombres = `color-mix(... var(--shade) ...)`.

Jamais `#000`. Jamais un second accent. Orange = Contact / rendez-vous, plus l'exception configurateur du devis (A4 / C3).

## 3. Type

Manrope uniquement (déjà chargé). Pas d'Inter, pas de serif de secours.

| Token | Size | Use |
|---|---|---|
| `--t-display` | `clamp(36px, 5.2vw, 64px)` | H1 accueil |
| `--t-h1` | `clamp(30px, 4.2vw, 48px)` | H1 pages |
| `--t-h2` | `clamp(26px, 3.2vw, 38px)` | **Tous** les titres de section (interligne `--lh-h2` 1.12, approche `--track-display`) |
| `--t-h3` | `clamp(20px, 2.2vw, 26px)` | Tuiles, lignes de liste, sous-titres de bloc (`.p-listh`, `.p-objh`, `.bio-card h3`), poids 600, `-.015em` |
| `--t-h4` | `18px` | Titres de petites cartes (icônes, cartes image en grille de 3–4), poids 700 |
| `--t-lead` | `17px` | Chapô de hero, `.p-sub`, texte des splits (story) |
| `--t-body` | `16px` | Corps, FAQ, listes, glossaire, `line-height: 1.65`, max `46ch`–`65ch` |
| `--t-card` | `15px` | Texte de carte / secondaire, tableaux |
| `--t-note` | `14px` | Notes (`.p-note`, `.c-note`), légendes d'objets |
| `--t-small` | `13px` | Fil d'Ariane, sur-titres, étiquettes. **Rien de visible sous 13 px.** |

Trois styles de petits textes, pas plus :

- **Sur-titre** (`.p-eyebrow`, `.cfg-eyebrow`, `.logo-block__lab`, `#gf .p-stat`) : 13 px, capitales, `.16em`, accent, filet 30 px devant.
- **Étiquette** (`.inst-card__tag`, `.bio-card__role`, `.partner-card__tag`, `.c-founder__role`, `.c-lab`, `.rdv-card__lab`, FAQ aside `dt`) : 13 px, capitales, `.08em`, 700, accent.
- **Légende** (`.p-cap`, `.p-cap--lg`, `.g-cap`, légendes d'objets) : 14 px, 600, encre.
| `--t-nav` | `15px` | Liens navbar desktop (≥1400px) |
| `--track-display` | `-0.025em` | Display et H2 |

Poids : 500 nav, 600 boutons et titres de tuiles, 700 H1/H2 et titres de petites cartes. `text-wrap: balance` sur les titres.

**Règle H2 :** un seul sélecteur groupé dans `styles.css` (`.p-h2`, `.p-story h2`, `.p-feat h2`, `.metier__h`, `.p-cta--rich h2`, `.p-endcta h2`, `.cfg-seo h2`, `.p-table-title`, `.bio-card--solo h2`). Les `h3` `.p-listh` / `.p-objh` sont en `--t-h3`. Aucune surcharge de taille par section (`#conf`, `#gf`, `#avis`…). Pas de valeurs hors échelle (14.5, 15.5, 16.5…).

## 4. Space

Échelle unique. Pas de `padding: 12px 0` improvisé.

| Token | Value |
|---|---|
| `--s1` | `8px` |
| `--s2` | `12px` |
| `--s3` | `16px` |
| `--s4` | `24px` |
| `--s5` | `32px` |
| `--s6` | `48px` |
| `--s7` | `64px` |
| `--space-section` | `clamp(72px, 8vw, 96px)` |
| `--space-block` | `clamp(48px, 6vw, 72px)` |
| `--space-cta` | `48px` |
| `--btn-h` | `56px` |
| `--maxw` | `1180px` |
| `--gutter` | `24px` (16px sous 480px) |

Rythme interne d'un bloc split (titre + texte + bouton + image) :

1. H2 → `--s3` sous le titre
2. Lead → `--s5` sous le paragraphe
3. Bouton et note sur **la même ligne** (`align-items: center`, gap `--s3`)
4. Image à droite, `align-items: center`, ratio **4/3** (pas 3/4, ça décale tout)

**Règles d'espacement (appliquées globalement) :**

- `.section` = `--space-section` en haut et en bas. Première section d'une page intérieure (sous le fil d'Ariane) : `padding-top: --s6`.
- Entre deux blocs d'une même section : `--space-block` (marge haute du bloc, marge basse 0).
- Premier enfant de `.p-w` : `margin-top: 0` ; dernier : `margin-bottom: 0` (pas de cumul bloc + padding de section).
- Titre → contenu : `--s5` ; titre → `.p-sub` : `--s4`, puis `.p-sub` → contenu : `--s5`. Le bloc qui suit un titre perd sa marge haute (un titre qui suit un titre garde `--space-block`).
- Titre → texte dans un split : `--s4`. Rangée de CTA après un contenu : `--space-cta`.
- Pas de valeur en dur (`clamp(48px,6vw,80px)`, `22px`, `26px`…) : uniquement les tokens.
- `--gutter` passe à 16 px sous 480 px (token unique pour `.p-w`, header, footer, configurateur, hero accueil).

**Grille et bords :** tout le contenu tient dans `--maxw` + `--gutter` (à 1440 px : bords 154 / 1286), footer compris. Aucun bloc ne déborde (`.rest-work` n'élargit plus la grille), les `figure` n'ont pas de marge navigateur.

**Split « titre à gauche / texte à droite »** (`.p-story` sans image, `.p-faq-block`, `.bio-card--solo`, `.cfg-seo`, `#rdv`) : une seule grille dès 900 px, `minmax(0,1fr) 1.3fr`, gap `--s6`, texte en `--t-lead` (FAQ en `--t-body`).

**Images :** jamais affichées au-delà de leur largeur native en 1x (plafonds par `src` dans `styles.css` pour les sources 320 / 500 px). Œuvres de la galerie montrées **en entier** : grille 3 colonnes (2 sous 700 px), passe-partout 4/5, `object-fit: contain`.

## 5. Shape and motion

- Cadres photo : rayon `--r-frame` `4px`, padding `--s2`–`--s3`, fond `--mat`
- Boutons : pill `--r-pill` `999px`, hauteur `--btn-h`
- Hover : `transform` uniquement, courbe `--ease` `cubic-bezier(.32, .72, 0, 1)`
- Polaroids hero : un seul geste `transform` (`is-deal`), pas `left` / `top`
- Pas d'animation de `padding` / `left` / `height`
- `prefers-reduced-motion: reduce` coupe les loops (pile polaroid)

## 6. Components

**Bouton primaire `.btn`** — orange, Contact / rendez-vous seulement.

**Bouton secondaire `.btn2`** — contour encre, configurateur et liens secondaires.

**Filets** — un filet 1 px (`--line`) ne sert qu'à **structurer un composant** : lignes de liste (un `border-bottom` par ligne), FAQ, tableau, lignes contact (`.c-row`), bas du header, bord de carte/cadre, un seul filet dans le footer (au-dessus des liens légaux). **Jamais** de `border-top` décoratif entre deux blocs ou au-dessus d'un bloc (services, mosaïque, devis, listes, partenaires, bande logos, bande réassurance) : l'espace (`--space-block`) sépare. La bande réassurance passe en `--bg` quand la dernière section est déjà `--bg2`.

**Rayons** — `--r-frame` 4 px pour tous les cadres, cartes, vignettes, tableaux mobiles ; `--r-pill` pour boutons et chips. Plus de 6 px / 8 px.

**Liste métier `.p-list`** — titre + texte, 2 colonnes dès 900px, empilés (titre puis texte) en dessous, padding horizontal 0. Pas de puces. Un `border-bottom` par ligne, pas de filet haut. Hover = `translateX(6px)`, pas `padding-left`.

**Mosaïque atelier `.metier`** — 6 tuiles, 3 colonnes égales sur 2 rangées dès 900 px, images 4/3. Sous 900 px : 2 colonnes, les 2 tuiles `--lg` en pleine largeur. Photo réelle + titre + une ligne. Lien vers la page.

**Split devis `.p-cta--rich`** — copie à gauche, photo 4/3 à droite. CTA orange + note Click & Collect sur la même ligne dès 900 px (`align-items: center`). Boutons du hero accueil en ligne, en colonne sous 600 px.

**CTA mobile** — sous 480 px, toute rangée de boutons (`.p-cta`, `.c-book`, `.rdv-card__btns`, `.g-cta`, `.hist-end`, hero, devis) passe en colonne, boutons pleine largeur centrés.

**Navigation** — liens 500 ; le bouton « Services » prend le soulignement accent au survol et quand une sous-page est active ; items du menu en accent au survol.

**Split FAQ** — questions à gauche, atelier (tél, mail, adresse, horaires) à droite dès 900 px. Accordion : `grid-template-rows` 0fr → 1fr, plus qui pivote. Padding `--s5` entre les questions. Mobile : contact sous la liste.

**Hero accueil** — air sous nav **52–64 px** desktop, **36–44 px** mobile. Voir `QA-UI.md`. `align-items: center` dès 960 px. Ne jamais `padding-top: 0`.

## 7. Layout families (une fois par page)

Ne pas enchaîner trois splits image/texte. Sur l'accueil : hero split → grille 4 services → story split → mosaïque → devis split (la mosaïque casse la répétition).

## 8. Copy

« nous », jamais « on ». Pas de tiret cadratin. Orange = Contact.

## 9. Interdit

3 cartes identiques, puces nues sur 6 métiers, image 3/4 collée à un pavé plus court, `padding-top: 0` sur le hero, deuxième couleur d'accent, Inter, emojis, « Elevate / Seamless ».
